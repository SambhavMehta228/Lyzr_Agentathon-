"""Aggregation utilities for converting raw slice-level signals into entity-day snapshots."""

from collections import defaultdict
from datetime import date, datetime


ADDITIVE_FIELDS = (
    "impressions",
    "clicks",
    "spend",
    "attributed_orders",
    "attributed_units",
    "attributed_sales",
    "organic_units",
    "organic_sales",
    "total_units",
    "total_sales",
    "page_views",
    "sessions",
    "add_to_cart",
)


CONTEXT_FIELDS = (
    "brand",
    "category",
    "subcategory",
    "asin",
    "sku",
    "product_name",
    "lifecycle_stage",
    "channel_model",
    "campaign_id",
    "campaign_name",
    "campaign_type",
    "selling_price",
    "competitor_price",
    "promo_price",
    "promotion_type",
    "discount_pct",
    "coupon_flag",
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
    "aplus_flag",
    "image_count",
    "rating",
    "review_count",
    "suppression_flag",
    "content_freshness_days",
    "buy_box_share_pct",
    "organic_rank",
    "category_rank",
    "traffic_share_pct",
    "share_of_voice_pct",
    "competitor_count",
    "ads_updated_at",
    "inventory_updated_at",
    "pricing_updated_at",
    "listing_updated_at",
    "marketplace_signal",
    "scenario_tag",
    "available_to_promise_units",
    "inbound_units",
    "forecast_daily_units",
    "lead_time_days",
)


def aggregate_entity_snapshots(rows: list[dict[str, object]], entity_type: str) -> list[dict[str, object]]:
    """Aggregate the input source into entity-day snapshots."""

    grouped: dict[tuple[object, ...], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[_group_key(row, entity_type)].append(row)

    snapshots: list[dict[str, object]] = []
    for group_rows in grouped.values():
        snapshots.append(_build_snapshot(group_rows, entity_type))

    return sorted(snapshots, key=lambda row: (row["snapshot_date"], row["entity_type"], row["entity_id"]))


def _group_key(row: dict[str, object], entity_type: str) -> tuple[object, ...]:
    """Return the grouping key for the requested entity type."""

    if entity_type == "ASIN":
        return (row["snapshot_date"], entity_type, row["asin"])
    if entity_type == "SKU":
        return (row["snapshot_date"], entity_type, row["sku"])
    return (row["snapshot_date"], entity_type, row["campaign_id"])


def _build_snapshot(rows: list[dict[str, object]], entity_type: str) -> dict[str, object]:
    """Aggregate a single entity-day group and compute derived metrics."""

    first = rows[0]
    budget_map: dict[str, tuple[float, float]] = {}
    for row in rows:
        budget_map[row["campaign_id"]] = (float(row["budget_daily"]), float(row["budget_spent_to_date"]))

    snapshot = {field: first[field] for field in CONTEXT_FIELDS}
    snapshot["snapshot_date"] = first["snapshot_date"]
    snapshot["entity_type"] = entity_type
    snapshot["entity_id"] = _entity_id(first, entity_type)
    snapshot["entity_name"] = _entity_name(first, entity_type)
    snapshot["budget_daily"] = round(sum(value[0] for value in budget_map.values()), 2)
    snapshot["budget_spent_to_date"] = round(sum(value[1] for value in budget_map.values()), 2)

    for field in ADDITIVE_FIELDS:
        snapshot[field] = _sum_field(rows, field)

    snapshot["content_score"] = round(_content_score(snapshot), 2)
    snapshot["days_of_cover"] = round(
        float(snapshot["available_to_promise_units"]) / max(float(snapshot["forecast_daily_units"]), 1.0),
        2,
    )
    snapshot["weeks_of_cover"] = round(float(snapshot["days_of_cover"]) / 7.0, 2)
    snapshot["stockout_risk_score"] = round(max(0.0, min(1.0, 1.0 - (float(snapshot["days_of_cover"]) / 14.0))), 2)
    snapshot["budget_utilization_pct"] = round(
        (float(snapshot["budget_spent_to_date"]) / max(float(snapshot["budget_daily"]), 1.0)) * 100,
        2,
    )
    snapshot["ctr_pct"] = round(
        (float(snapshot["clicks"]) / max(float(snapshot["impressions"]), 1.0)) * 100,
        2,
    )
    snapshot["conversion_rate_pct"] = round(
        (float(snapshot["attributed_orders"]) / max(float(snapshot["clicks"]), 1.0)) * 100,
        2,
    )
    snapshot["cpc"] = round(float(snapshot["spend"]) / max(float(snapshot["clicks"]), 1.0), 2)
    snapshot["roas"] = round(float(snapshot["attributed_sales"]) / max(float(snapshot["spend"]), 0.01), 2)
    snapshot["acos_pct"] = round(
        (float(snapshot["spend"]) / max(float(snapshot["attributed_sales"]), 0.01)) * 100,
        2,
    )
    snapshot["competitor_price_index"] = round(
        float(snapshot["selling_price"]) / max(float(snapshot["competitor_price"]), 0.01),
        2,
    )
    snapshot["contribution_margin_pct"] = round(_contribution_margin(snapshot), 2)
    snapshot["freshness_score"] = round(_freshness_score(snapshot), 2)
    return snapshot


def _entity_id(row: dict[str, object], entity_type: str) -> str:
    """Return the entity identifier for the snapshot grain."""

    if entity_type == "ASIN":
        return str(row["asin"])
    if entity_type == "SKU":
        return str(row["sku"])
    return str(row["campaign_id"])


def _entity_name(row: dict[str, object], entity_type: str) -> str:
    """Return a human-readable entity name."""

    if entity_type == "CAMPAIGN":
        return str(row["campaign_name"])
    return str(row["product_name"])


def _sum_field(rows: list[dict[str, object]], field: str) -> float | int:
    """Sum an additive field across the grouped raw rows."""

    value = sum(float(row[field]) for row in rows)
    if field in {"spend", "attributed_sales", "organic_sales", "total_sales"}:
        return round(value, 2)
    return int(round(value))


def _content_score(snapshot: dict[str, object]) -> float:
    """Calculate a composite listing quality score."""

    base = (float(snapshot["title_score"]) + float(snapshot["bullet_score"]) + float(snapshot["image_score"])) / 3
    bonus = 0.02 if int(snapshot["aplus_flag"]) else 0.0
    image_bonus = min(max(int(snapshot["image_count"]) - 5, 0) * 0.01, 0.04)
    penalty = 0.15 if int(snapshot["suppression_flag"]) else 0.0
    return max(0.0, min(100.0, (base + bonus + image_bonus - penalty) * 100))


def _contribution_margin(snapshot: dict[str, object]) -> float:
    """Calculate contribution margin percent from pricing, cost, and ad-spend inputs."""

    promo_price = float(snapshot["promo_price"])
    allowance_value = promo_price * (float(snapshot["allowance_pct"]) / 100)
    return_value = promo_price * (float(snapshot["return_rate_pct"]) / 100)
    ad_cost_per_unit = float(snapshot["spend"]) / max(float(snapshot["total_units"]), 1.0)
    numerator = (
        promo_price
        - float(snapshot["landed_cost"])
        - float(snapshot["referral_fee"])
        - float(snapshot["fulfillment_fee"])
        - float(snapshot["storage_fee"])
        - allowance_value
        - return_value
        - ad_cost_per_unit
    )
    return (numerator / max(promo_price, 1.0)) * 100


def _freshness_score(snapshot: dict[str, object]) -> float:
    """Compute a simple freshness confidence from domain timestamps."""

    snapshot_date = snapshot["snapshot_date"]
    updated_fields = (
        "ads_updated_at",
        "inventory_updated_at",
        "pricing_updated_at",
        "listing_updated_at",
    )
    stale_days = [
        max(0, (snapshot_date - datetime.fromisoformat(str(snapshot[field])).date()).days)
        for field in updated_fields
    ]
    average_staleness = sum(stale_days) / max(len(stale_days), 1)
    return max(0.55, min(1.0, 1.0 - (average_staleness * 0.15)))
