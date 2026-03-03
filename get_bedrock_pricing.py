#!/usr/bin/env python3
"""
Fetch AWS Bedrock on-demand token pricing for all foundation models
(including Project Mantle / OpenAI-compatible models) and write a
Markdown table to README.md between the markers:

  <!-- PRICING_TABLE_START -->
  <!-- PRICING_TABLE_END -->

Pricing data is fetched from the AWS public bulk pricing endpoint –
no AWS credentials are required.
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

# Public AWS bulk pricing endpoint – no authentication required.
# See: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/
#      using-the-aws-price-list-bulk-api-fetching-price-list-files-manually.html
PRICING_URL = (
    "https://pricing.us-east-1.amazonaws.com"
    "/offers/v1.0/aws/AmazonBedrock/current/{region}/index.json"
)

# Global foundation-models endpoint – covers all Anthropic Claude models
# (including newer 4.x versions) and other providers with complete
# input + output per-1M-token pricing.
FOUNDATION_MODELS_URL = (
    "https://pricing.us-east-1.amazonaws.com"
    "/offers/v1.0/aws/AmazonBedrockFoundationModels/current/index.json"
)

DEFAULT_REGION = "us-east-1"

# Regions to fetch pricing from when no specific region is provided.
# Using multiple regions ensures models that are only priced in certain
# regions (e.g. newer Claude versions) are all included in the table.
DEFAULT_REGIONS = [
    "us-east-1",
    "us-west-2",
    "eu-west-1",
    "ap-northeast-1",
    "ap-southeast-2",
]

DATA_DIR = "data"
PRICING_DATA_PATH = os.path.join(DATA_DIR, "pricing.json")

# README markers
TABLE_START = "<!-- PRICING_TABLE_START -->"
TABLE_END = "<!-- PRICING_TABLE_END -->"

README_PATH = "README.md"

# Canonical regions to check when a model is missing from us-east-1 in the
# foundation-models endpoint (some newer models appear only in us-east-2).
FOUNDATION_MODEL_REGIONS = ["us-east-1", "us-east-2", "us-west-2"]


def fetch_all_bedrock_pricing(region: str) -> list[dict]:
    """Return all price items for Amazon Bedrock in *region*.

    Downloads the public AWS bulk pricing JSON for the given region and
    reshapes each SKU into a ``{product: ..., terms: ...}`` dict that
    matches the structure returned by the AWS ``get_products`` API, so
    that :func:`parse_token_prices` can work with both.

    No AWS credentials are required.
    """
    url = PRICING_URL.format(region=region)
    print(f"  Downloading: {url}")
    with urllib.request.urlopen(url) as resp:  # noqa: S310 - HTTPS public endpoint
        data = json.load(resp)

    products = data.get("products", {})
    on_demand_terms = data.get("terms", {}).get("OnDemand", {})

    items: list[dict] = []
    for sku, product in products.items():
        item = {
            "product": product,
            "terms": {"OnDemand": on_demand_terms.get(sku, {})},
        }
        items.append(item)

    return items


def fetch_foundation_model_pricing() -> dict:
    """Download the AmazonBedrockFoundationModels bulk pricing JSON.

    This global endpoint provides complete input *and* output per-token
    pricing for Anthropic Claude models (including the 4.x family) and
    several other providers that are missing or incomplete in the
    per-region AmazonBedrock endpoint.

    No AWS credentials are required.
    """
    url = FOUNDATION_MODELS_URL
    print(f"  Downloading: {url}")
    with urllib.request.urlopen(url) as resp:  # noqa: S310 - HTTPS public endpoint
        return json.load(resp)


def parse_foundation_model_rows(data: dict) -> list[dict]:
    """Extract per-model input/output token prices from foundation-model data.

    Prices in the ``AmazonBedrockFoundationModels`` endpoint are expressed in
    USD per **1 million** tokens, so they are divided by 1 000 to yield the
    per-1K-token value that the rest of the pipeline uses.

    Only *standard* on-demand pricing entries are returned – entries with
    modifiers such as *Global* (cross-region), *LCtx* (long context), *Batch*,
    *LatencyOptimized*, *Cache*, and *Reserved* are skipped.  This keeps the
    table focused on the baseline per-token cost.

    Because the same model often appears across multiple regions, the function
    iterates over FOUNDATION_MODEL_REGIONS in order and takes the first price
    found for each (provider, model, token_type) triple.
    """
    products = data.get("products", {})
    on_demand_terms = data.get("terms", {}).get("OnDemand", {})

    rows: list[dict] = []
    seen: set[tuple[str, str, str]] = set()

    # Build a quick lookup: region → list of (sku, attrs)
    by_region: dict[str, list[tuple[str, dict]]] = {}
    for sku, product in products.items():
        attrs = product.get("attributes", {})
        region = attrs.get("regionCode", "")
        by_region.setdefault(region, []).append((sku, attrs))

    for region in FOUNDATION_MODEL_REGIONS:
        for sku, attrs in by_region.get(region, []):
            servicename = attrs.get("servicename", "")
            usagetype = attrs.get("usagetype", "")

            # usagetype format: "USE1-MP:USE1_InputTokenCount-Units"
            # Extract the part after ":" to check for standard patterns.
            suffix = usagetype.split(":")[-1] if ":" in usagetype else ""
            if not re.match(r"^[A-Z0-9]+_(Input|Output)TokenCount-Units$", suffix):
                continue

            tok_type = "input" if "_Input" in suffix else "output"

            # Strip the "(Amazon Bedrock Edition)" tag from the service name
            # to get a clean model name.
            model_name = re.sub(
                r"\s*\(Amazon Bedrock Edition\)\s*", "", servicename
            ).strip()
            if not model_name:
                continue

            provider = _infer_provider(model_name)

            key = (provider, model_name, tok_type)
            if key in seen:
                continue

            term = on_demand_terms.get(sku, {})
            for term_values in term.values():
                for dim in term_values.get("priceDimensions", {}).values():
                    price_str = dim.get("pricePerUnit", {}).get("USD", "")
                    if not price_str:
                        continue
                    # Prices here are per 1M tokens; convert to per 1K.
                    price_per_1k = float(price_str) / 1_000.0
                    seen.add(key)
                    rows.append(
                        {
                            "provider": provider,
                            "model": model_name,
                            "token_type": tok_type,
                            "price_per_1k": price_per_1k,
                        }
                    )

    return rows


def _token_type(*hints: str) -> str:
    """Return 'input', 'output', or 'unknown' from one or more hint strings.

    Checks each hint (e.g. ``inferenceType``, ``usagetype``, price-dimension
    ``description``) in order.  The first hint that unambiguously contains
    'input' or 'output' wins.
    """
    for hint in hints:
        h = hint.lower()
        if "input" in h:
            return "input"
        if "output" in h:
            return "output"
    return "unknown"


def _price_unit_to_per_1k_multiplier(unit: str) -> float | None:
    """Return multiplier to convert *unit* prices into price-per-1K-tokens."""
    unit_l = unit.lower().strip()
    if "token" not in unit_l:
        return None

    if unit_l in {"token", "tokens"}:
        return 1000.0

    match = re.match(r"^([\d,]*\.?\d+)\s*([kmb]?)\s*tokens?$", unit_l)
    if not match:
        return None

    amount = float(match.group(1).replace(",", ""))
    suffix = match.group(2)
    if suffix == "k":
        amount *= 1_000
    elif suffix == "m":
        amount *= 1_000_000
    elif suffix == "b":
        amount *= 1_000_000_000

    if amount <= 0:
        return None

    return 1_000 / amount


def _infer_provider(model_name: str) -> str:
    """Return a provider name inferred from the model name when not listed explicitly."""
    name = model_name.lower()
    if "nova" in name or "titan" in name:
        return "Amazon"
    if "claude" in name:
        return "Anthropic"
    if "cohere" in name or "command" in name:
        return "Cohere"
    if "llama" in name:
        return "Meta"
    if "jamba" in name or "jurassic" in name:
        return "AI21 Labs"
    if "stable" in name or "sdxl" in name:
        return "Stability AI"
    if "twelvelabs" in name or "marengo" in name or "pegasus" in name:
        return "TwelveLabs"
    if "palmyra" in name:
        return "Writer"
    return "Unknown"


def parse_token_prices(items: list[dict]) -> list[dict]:
    """Extract per-model input/output token prices from raw price items."""
    rows: list[dict] = []

    for item in items:
        attrs = item.get("product", {}).get("attributes", {})
        feature = attrs.get("feature", "")

        # Keep only on-demand inference entries
        inference_type = attrs.get("inferenceType", "")
        usagetype = attrs.get("usagetype", "")
        is_on_demand = (
            "on-demand" in feature.lower()
            or "on demand" in feature.lower()
            or "on-demand" in inference_type.lower()
            or "on demand" in inference_type.lower()
            or "on-demand" in usagetype.lower()
            or "on demand" in usagetype.lower()
        )
        if not is_on_demand:
            continue

        model = (
            attrs.get("model")
            or attrs.get("modelId")
            or attrs.get("modelName")
            or attrs.get("titanModel")
            or "Unknown"
        )
        provider = attrs.get("provider") or _infer_provider(model)

        # Skip cache read/write entries – they use a different pricing unit
        if "cache" in inference_type.lower():
            continue

        for term_type in item.get("terms", {}).values():
            for term in term_type.values():
                for dimension in term.get("priceDimensions", {}).values():
                    unit = dimension.get("unit", "")
                    unit_multiplier = _price_unit_to_per_1k_multiplier(unit)
                    if unit_multiplier is None:
                        continue
                    price_usd = dimension.get("pricePerUnit", {}).get("USD", "")
                    if not price_usd:
                        continue

                    description = dimension.get("description", "")
                    token_type = _token_type(
                        inference_type, usagetype, description
                    )

                    rows.append(
                        {
                            "provider": provider,
                            "model": model,
                            "token_type": token_type,
                            "price_per_1k": float(price_usd) * unit_multiplier,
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
        "| Provider | Model | Input ($/1M tokens) | Output ($/1M tokens) |",
        "|----------|-------|--------------------:|---------------------:|",
    ]
    for provider, model in sorted_keys:
        prices = agg[(provider, model)]
        inp_1k = prices.get("input")
        out_1k = prices.get("output")

        inp_1m_str = f"${inp_1k * 1000:.4f}" if inp_1k is not None else "—"
        out_1m_str = f"${out_1k * 1000:.4f}" if out_1k is not None else "—"

        lines.append(f"| {provider} | {model} | {inp_1m_str} | {out_1m_str} |")

    return "\n".join(lines) + "\n"


def update_readme(table_md: str, regions: "str | list[str]") -> None:
    """Replace the section between TABLE_START and TABLE_END in README.md."""
    with open(README_PATH, "r", encoding="utf-8") as fh:
        content = fh.read()

    if isinstance(regions, list):
        regions_label = ", ".join(regions)
    else:
        regions_label = regions

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    new_section = (
        f"{TABLE_START}\n"
        f"<!-- Last updated: {timestamp} | Regions: {regions_label} -->\n\n"
        f"## AWS Bedrock On-Demand Token Pricing\n\n"
        f"> **Project Mantle** is Amazon Bedrock's OpenAI-compatible endpoint, "
        f"enabling the Chat Completions and Responses APIs with models such as "
        f"`openai.gpt-oss-20b` and `openai.gpt-oss-120b`. "
        f"See the [bedrock-mantle docs](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html) "
        f"for details.\n\n"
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


def save_pricing_data(rows: list[dict], regions: list[str]) -> None:
    """Persist the final pricing rows as a JSON file for auditing."""
    os.makedirs(DATA_DIR, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Round price_per_1k to 10 significant decimal places to avoid
    # floating-point representation artefacts (e.g. 0.00011999999999… → 0.00012).
    def _clean(row: dict) -> dict:
        return {**row, "price_per_1k": round(row["price_per_1k"], 10)}

    payload = {
        "last_updated": timestamp,
        "regions": regions,
        "model_count": len({(r["provider"], r["model"]) for r in rows}),
        "rows": sorted(
            [_clean(r) for r in rows],
            key=lambda r: (r["provider"].lower(), r["model"].lower(), r["token_type"]),
        ),
    }
    with open(PRICING_DATA_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(f"Pricing data saved to {PRICING_DATA_PATH} ({len(rows)} rows).")


def main():
    if len(sys.argv) > 1:
        arg = sys.argv[1].strip()
        if not arg:
            print("Warning: empty region argument, using all default regions.")
            regions = DEFAULT_REGIONS
        else:
            regions = [r.strip() for r in arg.split(",") if r.strip()]
    else:
        regions = DEFAULT_REGIONS

    # Collect rows from every source.  Duplicate (provider, model, token_type)
    # keys are skipped so that prices found in an earlier source are preserved
    # and not replaced by a later source's value.
    all_rows: list[dict] = []
    seen: set[tuple[str, str, str]] = set()  # (provider, model, token_type)

    # ── Step 1: Foundation-models endpoint (Anthropic 4.x and other providers) ──
    # This global endpoint has complete input+output pricing for all Claude
    # generations (including 4.5, 4.6) and several other providers that are
    # absent or incomplete in the per-region AmazonBedrock endpoint.
    print("Fetching AWS Bedrock Foundation Models pricing (global) …")
    try:
        fm_data = fetch_foundation_model_pricing()
        fm_rows = parse_foundation_model_rows(fm_data)
        print(f"  Parsed {len(fm_rows)} foundation-model token-pricing rows.")
        added = 0
        for row in fm_rows:
            key = (row["provider"], row["model"], row["token_type"])
            if key not in seen:
                seen.add(key)
                all_rows.append(row)
                added += 1
        print(f"  Added {added} new rows (total so far: {len(all_rows)}).")
    except Exception as exc:
        print(
            f"  Warning: failed to fetch foundation-model pricing: {exc}; "
            "continuing with regional endpoints.",
            file=sys.stderr,
        )

    # ── Step 2: Regional AmazonBedrock endpoints (Amazon Nova, Titan, and ──
    # newer third-party models not in the foundation-models endpoint)
    for region in regions:
        print(f"Fetching AWS Bedrock pricing for region: {region} …")
        try:
            items = fetch_all_bedrock_pricing(region)
            print(f"  Retrieved {len(items)} raw price items.")
            rows = parse_token_prices(items)
            print(f"  Parsed {len(rows)} token-pricing rows.")
            added = 0
            for row in rows:
                key = (row["provider"], row["model"], row["token_type"])
                if key not in seen:
                    # Skip Anthropic models from regional endpoints; they are
                    # covered more completely by the foundation-models endpoint.
                    if row["provider"] == "Anthropic":
                        continue
                    seen.add(key)
                    all_rows.append(row)
                    added += 1
            print(f"  Added {added} new rows (total so far: {len(all_rows)}).")
        except Exception as exc:
            print(f"  Warning: failed to fetch pricing for {region}: {exc}; continuing with remaining regions.", file=sys.stderr)

    print(f"Total: {len(all_rows)} unique token-pricing rows across {len(regions)} regions.")

    table_md = build_table(all_rows)
    update_readme(table_md, regions)
    save_pricing_data(all_rows, regions)


if __name__ == "__main__":
    main()
