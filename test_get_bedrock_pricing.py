import unittest

from get_bedrock_pricing import _price_unit_to_per_1k_multiplier, parse_token_prices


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


if __name__ == "__main__":
    unittest.main()
