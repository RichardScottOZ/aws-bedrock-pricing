import unittest

from get_bedrock_pricing import _infer_provider, _price_unit_to_per_1k_multiplier, _token_type, build_table, parse_foundation_model_rows, parse_token_prices


class PricingParserTests(unittest.TestCase):
    def test_price_unit_multiplier_supports_common_token_units(self):
        self.assertEqual(_price_unit_to_per_1k_multiplier("1K tokens"), 1.0)
        self.assertEqual(_price_unit_to_per_1k_multiplier("1M tokens"), 0.001)
        self.assertEqual(_price_unit_to_per_1k_multiplier("tokens"), 1000.0)
        self.assertIsNone(_price_unit_to_per_1k_multiplier("1K images"))

    def test_parse_token_prices_converts_1m_token_unit_to_1k(self):
        items = [
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand model invocation",
                        "inferenceType": "Input On-demand",
                        "provider": "Anthropic",
                        "model": "Claude Sonnet 4.5",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "3.0000"},
                                }
                            }
                        }
                    }
                },
            }
        ]

        rows = parse_token_prices(items)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["provider"], "Anthropic")
        self.assertEqual(rows[0]["model"], "Claude Sonnet 4.5")
        self.assertEqual(rows[0]["token_type"], "input")
        self.assertEqual(rows[0]["price_per_1k"], 0.003)

    def test_infer_provider_from_model_name(self):
        self.assertEqual(_infer_provider("Nova Lite"), "Amazon")
        self.assertEqual(_infer_provider("Titan Text G1 Express"), "Amazon")
        self.assertEqual(_infer_provider("Nova Pro Latency Optimized"), "Amazon")
        self.assertEqual(_infer_provider("TitanEmbeddingsV2-Text-input"), "Amazon")
        self.assertEqual(_infer_provider("SomeOtherModel"), "Unknown")

    def test_parse_token_prices_infers_amazon_provider_for_nova_and_titan(self):
        items = [
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand model invocation",
                        "inferenceType": "Input On-demand",
                        "model": "Nova Lite",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "0.06"},
                                }
                            }
                        }
                    }
                },
            },
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand model invocation",
                        "inferenceType": "Input On-demand",
                        "model": "Titan Text G1 Express",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "0.20"},
                                }
                            }
                        }
                    }
                },
            },
        ]

        rows = parse_token_prices(items)
        self.assertEqual(len(rows), 2)
        for row in rows:
            self.assertEqual(row["provider"], "Amazon")

    def test_multi_region_merge_adds_without_overwriting(self):
        """Rows from a second region are added; duplicates are not overwritten."""
        # Simulate rows from region 1
        rows_region1 = [
            {"provider": "Anthropic", "model": "Claude 3 Haiku", "token_type": "input", "price_per_1k": 0.00025},
        ]
        # Simulate rows from region 2: same model (should NOT overwrite) plus a new one
        rows_region2 = [
            {"provider": "Anthropic", "model": "Claude 3 Haiku", "token_type": "input", "price_per_1k": 9999.0},
            {"provider": "Anthropic", "model": "Claude 3.5 Sonnet", "token_type": "input", "price_per_1k": 0.003},
            {"provider": "Anthropic", "model": "Claude 3.5 Sonnet", "token_type": "output", "price_per_1k": 0.015},
        ]

        all_rows: list[dict] = []
        seen: set[tuple[str, str, str]] = set()

        for row in rows_region1 + rows_region2:
            key = (row["provider"], row["model"], row["token_type"])
            if key not in seen:
                seen.add(key)
                all_rows.append(row)

        # Claude 3 Haiku input price should remain from region 1 (not overwritten)
        haiku_input = next(r for r in all_rows if r["model"] == "Claude 3 Haiku")
        self.assertEqual(haiku_input["price_per_1k"], 0.00025)

        # Claude 3.5 Sonnet (from region 2 only) should be included
        sonnet_models = [r for r in all_rows if r["model"] == "Claude 3.5 Sonnet"]
        self.assertEqual(len(sonnet_models), 2)

        # Table should contain both models
        table = build_table(all_rows)
        self.assertIn("Claude 3 Haiku", table)
        self.assertIn("Claude 3.5 Sonnet", table)

    def test_token_type_falls_back_to_usagetype(self):
        """When inferenceType is generic, usagetype determines input/output."""
        self.assertEqual(_token_type("On-demand", "USE1-Bedrock-Claude2-output-tokens"), "output")
        self.assertEqual(_token_type("On-demand", "USE1-Bedrock-Claude2-input-tokens"), "input")
        self.assertEqual(_token_type("On-demand", "USE1-Bedrock-Claude2"), "unknown")

    def test_token_type_falls_back_to_description(self):
        """When both inferenceType and usagetype are generic, description wins."""
        self.assertEqual(
            _token_type("On-demand", "USE1-Bedrock-Claude", "$8.00 per 1M output tokens"),
            "output",
        )
        self.assertEqual(
            _token_type("On-demand", "USE1-Bedrock-Claude", "$8.00 per 1M input tokens"),
            "input",
        )

    def test_token_type_prefers_inference_type(self):
        """inferenceType takes priority when it contains input/output."""
        self.assertEqual(_token_type("Input On-demand"), "input")
        self.assertEqual(_token_type("Output On-demand"), "output")

    def test_parse_anthropic_with_usagetype_token_type(self):
        """Anthropic entries where input/output is only in usagetype are parsed."""
        items = [
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand Inference",
                        "inferenceType": "On-demand",
                        "usagetype": "USE1-Bedrock-Claude2-input-tokens",
                        "provider": "Anthropic",
                        "model": "Claude 2.0",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "8.0000"},
                                }
                            }
                        }
                    }
                },
            },
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand Inference",
                        "inferenceType": "On-demand",
                        "usagetype": "USE1-Bedrock-Claude2-output-tokens",
                        "provider": "Anthropic",
                        "model": "Claude 2.0",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "24.0000"},
                                }
                            }
                        }
                    }
                },
            },
        ]

        rows = parse_token_prices(items)
        self.assertEqual(len(rows), 2)
        input_row = next(r for r in rows if r["token_type"] == "input")
        output_row = next(r for r in rows if r["token_type"] == "output")
        self.assertAlmostEqual(input_row["price_per_1k"] * 1000, 8.0)
        self.assertAlmostEqual(output_row["price_per_1k"] * 1000, 24.0)

    def test_parse_anthropic_with_description_token_type(self):
        """Anthropic entries where input/output is only in the description."""
        items = [
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand Inference",
                        "inferenceType": "On-demand",
                        "usagetype": "USE1-Bedrock-Claude3-Haiku",
                        "provider": "Anthropic",
                        "model": "Claude 3 Haiku",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "0.2500"},
                                    "description": "$0.25 per 1M input tokens",
                                }
                            }
                        }
                    }
                },
            },
            {
                "product": {
                    "attributes": {
                        "feature": "On-demand Inference",
                        "inferenceType": "On-demand",
                        "usagetype": "USE1-Bedrock-Claude3-Haiku",
                        "provider": "Anthropic",
                        "model": "Claude 3 Haiku",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "1.2500"},
                                    "description": "$1.25 per 1M output tokens",
                                }
                            }
                        }
                    }
                },
            },
        ]

        rows = parse_token_prices(items)
        self.assertEqual(len(rows), 2)
        input_row = next(r for r in rows if r["token_type"] == "input")
        output_row = next(r for r in rows if r["token_type"] == "output")
        self.assertAlmostEqual(input_row["price_per_1k"] * 1000, 0.25)
        self.assertAlmostEqual(output_row["price_per_1k"] * 1000, 1.25)

    def test_parse_on_demand_detected_via_usagetype(self):
        """On-demand detection works when only usagetype contains 'on-demand'."""
        items = [
            {
                "product": {
                    "attributes": {
                        "feature": "Inference",
                        "inferenceType": "Input tokens",
                        "usagetype": "USE1-Bedrock-On-demand-Claude-Sonnet4.5-input",
                        "provider": "Anthropic",
                        "model": "Claude Sonnet 4.5",
                    }
                },
                "terms": {
                    "OnDemand": {
                        "sku.term": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "1M tokens",
                                    "pricePerUnit": {"USD": "3.0000"},
                                }
                            }
                        }
                    }
                },
            },
        ]

        rows = parse_token_prices(items)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["model"], "Claude Sonnet 4.5")
        self.assertEqual(rows[0]["token_type"], "input")

    def test_all_anthropic_models_have_input_and_output_pricing(self):
        """Build a realistic set of Anthropic items and verify every model
        has both input AND output prices in the final table."""
        # Simulate the kind of data the AWS endpoint returns for all
        # Anthropic Claude models.
        anthropic_models = {
            "Claude Instant": ("0.8000", "2.4000"),
            "Claude 2.0": ("8.0000", "24.0000"),
            "Claude 2.1": ("8.0000", "24.0000"),
            "Claude 3 Haiku": ("0.2500", "1.2500"),
            "Claude 3 Sonnet": ("3.0000", "15.0000"),
            "Claude 3 Opus": ("15.0000", "75.0000"),
            "Claude 3.5 Haiku": ("1.0000", "5.0000"),
            "Claude 3.5 Sonnet": ("3.0000", "15.0000"),
            "Claude Sonnet 4.5": ("3.0000", "15.0000"),
            "Claude Opus 4.5": ("5.0000", "25.0000"),
        }

        items = []
        for model_name, (inp_price, out_price) in anthropic_models.items():
            for token_type, price in [("input", inp_price), ("output", out_price)]:
                items.append(
                    {
                        "product": {
                            "attributes": {
                                "feature": "On-demand Inference",
                                "inferenceType": "On-demand",
                                "usagetype": f"USE1-Bedrock-{model_name.replace(' ', '-')}-{token_type}-tokens",
                                "provider": "Anthropic",
                                "model": model_name,
                            }
                        },
                        "terms": {
                            "OnDemand": {
                                "sku.term": {
                                    "priceDimensions": {
                                        "dim": {
                                            "unit": "1M tokens",
                                            "pricePerUnit": {"USD": price},
                                        }
                                    }
                                }
                            }
                        },
                    }
                )

        rows = parse_token_prices(items)
        table = build_table(rows)

        for model_name in anthropic_models:
            self.assertIn(model_name, table, f"{model_name} missing from table")

        # Verify no Anthropic model has a missing output column ("—")
        for line in table.splitlines():
            if "Anthropic" in line:
                self.assertNotIn(
                    "—",
                    line,
                    f"Anthropic model line has missing price: {line}",
                )

    def test_parse_foundation_model_rows_extracts_claude_pricing(self):
        """parse_foundation_model_rows returns correct rows from the
        AmazonBedrockFoundationModels JSON structure."""
        # Minimal mock of the bulk JSON returned by the foundation-models endpoint.
        data = {
            "products": {
                "SKU_INPUT": {
                    "sku": "SKU_INPUT",
                    "attributes": {
                        "servicename": "Claude Sonnet 4.6 (Amazon Bedrock Edition)",
                        "usagetype": "USE1-MP:USE1_InputTokenCount-Units",
                        "regionCode": "us-east-1",
                    },
                },
                "SKU_OUTPUT": {
                    "sku": "SKU_OUTPUT",
                    "attributes": {
                        "servicename": "Claude Sonnet 4.6 (Amazon Bedrock Edition)",
                        "usagetype": "USE1-MP:USE1_OutputTokenCount-Units",
                        "regionCode": "us-east-1",
                    },
                },
                # Should be skipped: Long Context modifier
                "SKU_LCTX": {
                    "sku": "SKU_LCTX",
                    "attributes": {
                        "servicename": "Claude Sonnet 4.6 (Amazon Bedrock Edition)",
                        "usagetype": "USE1-MP:USE1_InputTokenCount_LCtx-Units",
                        "regionCode": "us-east-1",
                    },
                },
            },
            "terms": {
                "OnDemand": {
                    "SKU_INPUT": {
                        "SKU_INPUT.TERM": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "Units",
                                    "pricePerUnit": {"USD": "3.3000000000"},
                                    "description": "Million Input Tokens",
                                }
                            }
                        }
                    },
                    "SKU_OUTPUT": {
                        "SKU_OUTPUT.TERM": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "Units",
                                    "pricePerUnit": {"USD": "16.5000000000"},
                                    "description": "Million Output Tokens",
                                }
                            }
                        }
                    },
                    "SKU_LCTX": {
                        "SKU_LCTX.TERM": {
                            "priceDimensions": {
                                "dim": {
                                    "unit": "Units",
                                    "pricePerUnit": {"USD": "6.6000000000"},
                                    "description": "Million Input Tokens Long Context",
                                }
                            }
                        }
                    },
                }
            },
        }

        rows = parse_foundation_model_rows(data)

        # Only input + output standard rows; the LCtx entry must be excluded.
        self.assertEqual(len(rows), 2)

        input_row = next(r for r in rows if r["token_type"] == "input")
        output_row = next(r for r in rows if r["token_type"] == "output")

        self.assertEqual(input_row["provider"], "Anthropic")
        self.assertEqual(input_row["model"], "Claude Sonnet 4.6")
        # Price is per 1M in the source; the function converts to per 1K.
        self.assertAlmostEqual(input_row["price_per_1k"], 0.0033)

        self.assertEqual(output_row["provider"], "Anthropic")
        self.assertAlmostEqual(output_row["price_per_1k"], 0.0165)

    def test_infer_provider_extended_providers(self):
        """_infer_provider handles providers added for the foundation-models endpoint."""
        self.assertEqual(_infer_provider("Claude Sonnet 4.6"), "Anthropic")
        self.assertEqual(_infer_provider("Cohere Command R+"), "Cohere")
        self.assertEqual(_infer_provider("Meta Llama 2 Chat 70B"), "Meta")
        self.assertEqual(_infer_provider("Jamba 1.5 Large"), "AI21 Labs")
        self.assertEqual(_infer_provider("Stable Diffusion 3 Large v1.0"), "Stability AI")
        self.assertEqual(_infer_provider("Palmyra X5"), "Writer")


if __name__ == "__main__":
    unittest.main()
