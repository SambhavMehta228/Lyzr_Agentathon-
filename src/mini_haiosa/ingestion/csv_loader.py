"""CSV ingestion utilities for loading the canonical Mini HAIOSA input source."""

import csv
from datetime import date
from pathlib import Path


INT_FIELDS = {
    "impressions",
    "clicks",
    "attributed_orders",
    "attributed_units",
    "organic_units",
    "total_units",
    "page_views",
    "sessions",
    "add_to_cart",
    "available_to_promise_units",
    "inbound_units",
    "forecast_daily_units",
    "lead_time_days",
    "coupon_flag",
    "aplus_flag",
    "image_count",
    "review_count",
    "suppression_flag",
    "content_freshness_days",
    "organic_rank",
    "category_rank",
    "competitor_count",
}

FLOAT_FIELDS = {
    "budget_daily",
    "budget_spent_to_date",
    "spend",
    "attributed_sales",
    "organic_sales",
    "total_sales",
    "selling_price",
    "competitor_price",
    "promo_price",
    "discount_pct",
    "promo_redemption_rate_pct",
    "promo_units_share_pct",
    "unit_cogs",
    "landed_cost",
    "referral_fee",
    "fulfillment_fee",
    "storage_fee",
    "allowance_pct",
    "return_rate_pct",
    "title_score",
    "bullet_score",
    "image_score",
    "rating",
    "buy_box_share_pct",
    "traffic_share_pct",
    "share_of_voice_pct",
}


def load_signal_rows(input_path: Path) -> list[dict[str, object]]:
    """Load typed input rows from the canonical CSV source."""

    with input_path.open() as handle:
        reader = csv.DictReader(handle)
        rows = [_parse_row(row) for row in reader]
    return sorted(rows, key=lambda row: (row["snapshot_date"], row["asin"], row["campaign_id"], row["target_id"]))


def _parse_row(row: dict[str, str]) -> dict[str, object]:
    """Cast CSV string values into typed Python values."""

    typed: dict[str, object] = {}
    for key, value in row.items():
        if key == "snapshot_date":
            typed[key] = date.fromisoformat(value)
        elif key in INT_FIELDS:
            typed[key] = int(value)
        elif key in FLOAT_FIELDS:
            typed[key] = float(value)
        else:
            typed[key] = value
    return typed
