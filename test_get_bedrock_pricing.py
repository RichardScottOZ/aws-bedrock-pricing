import unittest

from get_bedrock_pricing import _infer_provider, _price_unit_to_per_1k_multiplier, build_table, parse_token_prices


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


if __name__ == "__main__":
    unittest.main()
