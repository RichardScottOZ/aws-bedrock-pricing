#!/usr/bin/env python3
"""
Fetch AWS Bedrock on-demand token pricing for all foundation models
(including Amazon Nova / Project Mantle) and write a Markdown table
to README.md between the markers:

  <!-- PRICING_TABLE_START -->
  <!-- PRICING_TABLE_END -->
"""

import boto3
import json
import sys
from datetime import datetime, timezone

# AWS Pricing API is only available in these two regions.
PRICING_REGION = "us-east-1"
BEDROCK_REGION = "us-east-1"

# README markers
TABLE_START = "<!-- PRICING_TABLE_START -->"
TABLE_END = "<!-- PRICING_TABLE_END -->"

README_PATH = "README.md"


def fetch_all_bedrock_pricing(region: str) -> list[dict]:
    """Return all on-demand inference price items for Amazon Bedrock in *region*.

    Note: The AWS Pricing API itself is only available in ``us-east-1``
    (``PRICING_REGION``), but *region* is used as a filter so that the returned
    prices reflect the costs for that specific AWS deployment region.
    """
    client = boto3.client("pricing", region_name=PRICING_REGION)
    kwargs = dict(
        ServiceCode="AmazonBedrock",
        Filters=[
            {"Type": "TERM_MATCH", "Field": "regionCode", "Value": region},
        ],
        MaxResults=100,
    )
    items: list[dict] = []
    while True:
        resp = client.get_products(**kwargs)
        items.extend(json.loads(p) for p in resp.get("PriceList", []))
        next_token = resp.get("NextToken")
        if not next_token:
            break
        kwargs["NextToken"] = next_token
    return items


def _token_type(inference_type: str) -> str:
    """Return 'input', 'output', or 'unknown' for the given inference type string."""
    it = inference_type.lower()
    if "input" in it:
        return "input"
    if "output" in it:
        return "output"
    return "unknown"


def parse_token_prices(items: list[dict]) -> list[dict]:
    """Extract per-model input/output token prices from raw price items."""
    rows: list[dict] = []

    for item in items:
        attrs = item.get("product", {}).get("attributes", {})
        feature = attrs.get("feature", "")

        # Keep only on-demand inference entries
        if "on-demand" not in feature.lower() and "on demand" not in feature.lower():
            continue

        model = attrs.get("model") or attrs.get("titanModel") or "Unknown"
        provider = attrs.get("provider", "Unknown")
        inference_type = attrs.get("inferenceType", "")

        # Skip cache read/write entries – they use a different pricing unit
        if "cache" in inference_type.lower():
            continue

        for term_type in item.get("terms", {}).values():
            for term in term_type.values():
                for dimension in term.get("priceDimensions", {}).values():
                    unit = dimension.get("unit", "")
                    if unit != "1K tokens":
                        continue
                    price_usd = dimension.get("pricePerUnit", {}).get("USD", "")
                    if not price_usd:
                        continue

                    token_type = _token_type(inference_type)

                    rows.append(
                        {
                            "provider": provider,
                            "model": model,
                            "token_type": token_type,
                            "price_per_1k": float(price_usd),
                        }
                    )

    return rows


def build_table(rows: list[dict]) -> str:
    """Convert flat pricing rows into a grouped Markdown table."""
    # Aggregate: {(provider, model): {input: price, output: price}}
    agg: dict[tuple[str, str], dict[str, float]] = {}
    for r in rows:
        key = (r["provider"], r["model"])
        agg.setdefault(key, {})
        if r["token_type"] in ("input", "output"):
            agg[key][r["token_type"]] = r["price_per_1k"]

    if not agg:
        return "_No pricing data found._\n"

    # Sort: Amazon (Project Mantle) first, then alphabetical by provider / model
    def sort_key(provider_model: tuple[str, str]) -> tuple:
        provider, model = provider_model
        return (0 if provider.lower() == "amazon" else 1, provider.lower(), model.lower())

    sorted_keys = sorted(agg.keys(), key=sort_key)

    lines = [
        "| Provider | Model | Input ($/1K tokens) | Output ($/1K tokens) | Input ($/1M tokens) | Output ($/1M tokens) |",
        "|----------|-------|--------------------:|---------------------:|--------------------:|---------------------:|",
    ]
    for provider, model in sorted_keys:
        prices = agg[(provider, model)]
        inp_1k = prices.get("input")
        out_1k = prices.get("output")

        inp_1k_str = f"${inp_1k:.6f}" if inp_1k is not None else "—"
        out_1k_str = f"${out_1k:.6f}" if out_1k is not None else "—"
        inp_1m_str = f"${inp_1k * 1000:.4f}" if inp_1k is not None else "—"
        out_1m_str = f"${out_1k * 1000:.4f}" if out_1k is not None else "—"

        lines.append(f"| {provider} | {model} | {inp_1k_str} | {out_1k_str} | {inp_1m_str} | {out_1m_str} |")

    return "\n".join(lines) + "\n"


def update_readme(table_md: str, region: str) -> None:
    """Replace the section between TABLE_START and TABLE_END in README.md."""
    with open(README_PATH, "r", encoding="utf-8") as fh:
        content = fh.read()

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    new_section = (
        f"{TABLE_START}\n"
        f"<!-- Last updated: {timestamp} | Region: {region} -->\n\n"
        f"## AWS Bedrock On-Demand Token Pricing\n\n"
        f"> **Note:** Amazon Nova models are Amazon's own foundation models, "
        f"developed under the codename **Project Mantle**.\n\n"
        f"{table_md}\n"
        f"{TABLE_END}"
    )

    if TABLE_START in content and TABLE_END in content:
        start_idx = content.index(TABLE_START)
        end_idx = content.index(TABLE_END) + len(TABLE_END)
        content = content[:start_idx] + new_section + content[end_idx:]
    else:
        # Append if markers are not present
        content = content.rstrip("\n") + "\n\n" + new_section + "\n"

    with open(README_PATH, "w", encoding="utf-8") as fh:
        fh.write(content)

    print(f"README.md updated with pricing table ({timestamp}).")


def main():
    region = BEDROCK_REGION
    if len(sys.argv) > 1:
        region = sys.argv[1]

    print(f"Fetching AWS Bedrock pricing for region: {region} …")
    items = fetch_all_bedrock_pricing(region)
    print(f"  Retrieved {len(items)} raw price items.")

    rows = parse_token_prices(items)
    print(f"  Parsed {len(rows)} token-pricing rows.")

    table_md = build_table(rows)
    update_readme(table_md, region)


if __name__ == "__main__":
    main()
