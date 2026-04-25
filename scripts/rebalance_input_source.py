"""Rebalance the canonical input source so demo scenarios cleanly map to intended final actions."""

import csv
from datetime import date
from pathlib import Path


CANONICAL_FILES = (
    Path("/Users/cashify/Desktop/Lyzr Agent/data/raw/amazon_input_source_28d_15120.csv"),
    Path("/Users/cashify/Desktop/Lyzr Agent/data/raw/amazon_raw_signals_28d.csv"),
    Path("/Users/cashify/Desktop/Lyzr Agent/data/raw/amazon_input_source_full_28d_15120.csv"),
)

PROMO_READY_ASINS = {"B0HAI0024", "B0HAI0025"}
PROMO_START_DATE = date(2026, 4, 10)

INTEGER_FIELDS = {
    "coupon_flag",
    "attributed_orders",
    "attributed_units",
    "organic_units",
    "total_units",
    "page_views",
    "sessions",
    "add_to_cart",
}


def main() -> None:
    """Apply scenario-specific corrections to the canonical input files."""

    rows = list(csv.DictReader(CANONICAL_FILES[0].open()))
    adjusted = [_adjust_row(row) for row in rows]

    for target in CANONICAL_FILES:
        with target.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(adjusted[0].keys()))
            writer.writeheader()
            writer.writerows(adjusted)

    print(f"rebalanced_rows={len(adjusted)} targets={len(CANONICAL_FILES)}")


def _adjust_row(row: dict[str, str]) -> dict[str, str]:
    """Update rows to better reflect intended demo scenarios."""

    updated = dict(row)
    snapshot_date = date.fromisoformat(updated["snapshot_date"])
    scenario_tag = updated["scenario_tag"]

    if scenario_tag == "inventory_constrained":
        _improve_inventory_economics(updated)

    if updated["asin"] in PROMO_READY_ASINS:
        _build_promo_ready_scenario(updated, snapshot_date)

    return updated


def _improve_inventory_economics(row: dict[str, str]) -> None:
    """Remove weak-margin noise from the restock scenario so inventory issues are primary."""

    selling_price = float(row["selling_price"]) * 1.03
    competitor_price = float(row["competitor_price"]) * 1.02
    unit_cogs = float(row["unit_cogs"]) * 0.83
    landed_cost = unit_cogs * 1.07
    referral_fee = selling_price * 0.15
    fulfillment_fee = float(row["fulfillment_fee"]) * 0.92
    storage_fee = float(row["storage_fee"]) * 0.90
    allowance_pct = max(1.5, float(row["allowance_pct"]) * 0.80)
    return_rate_pct = max(2.0, float(row["return_rate_pct"]) * 0.84)

    row["selling_price"] = _fmt(selling_price)
    row["competitor_price"] = _fmt(competitor_price)
    row["promo_price"] = _fmt(selling_price)
    row["unit_cogs"] = _fmt(unit_cogs)
    row["landed_cost"] = _fmt(landed_cost)
    row["referral_fee"] = _fmt(referral_fee)
    row["fulfillment_fee"] = _fmt(fulfillment_fee)
    row["storage_fee"] = _fmt(storage_fee)
    row["allowance_pct"] = _fmt(allowance_pct)
    row["return_rate_pct"] = _fmt(return_rate_pct)

    if row["campaign_type"] == "SB_VIDEO":
        _soften_inventory_video_spend(row)


def _build_promo_ready_scenario(row: dict[str, str], snapshot_date: date) -> None:
    """Create a healthy active-promotion cohort that can legitimately trigger PROMOTE."""

    row["scenario_tag"] = "promo_ready"
    row["marketplace_signal"] = "promo_lift"

    selling_price = float(row["selling_price"]) * 1.04
    unit_cogs = float(row["unit_cogs"]) * 0.68
    landed_cost = unit_cogs * 1.07
    fulfillment_fee = float(row["fulfillment_fee"]) * 0.90
    storage_fee = float(row["storage_fee"]) * 0.88
    allowance_pct = min(2.4, float(row["allowance_pct"]) * 0.72)
    return_rate_pct = min(3.8, float(row["return_rate_pct"]) * 0.76)

    if snapshot_date >= PROMO_START_DATE:
        discount_pct = 8.0
        promo_price = selling_price * (1 - (discount_pct / 100))
        row["promotion_type"] = "LIGHTNING_DEAL" if snapshot_date >= date(2026, 4, 18) else "COUPON"
        row["coupon_flag"] = "1"
        row["promo_redemption_rate_pct"] = _fmt(24.0)
        row["promo_units_share_pct"] = _fmt(32.0)
        _scale_volume_fields(row, attributed_multiplier=1.18, organic_multiplier=1.10, traffic_multiplier=1.12)
    else:
        discount_pct = 0.0
        promo_price = selling_price
        row["promotion_type"] = "NONE"
        row["coupon_flag"] = "0"
        row["promo_redemption_rate_pct"] = _fmt(0.0)
        row["promo_units_share_pct"] = _fmt(0.0)

    referral_fee = promo_price * 0.15

    row["selling_price"] = _fmt(selling_price)
    row["promo_price"] = _fmt(promo_price)
    row["discount_pct"] = _fmt(discount_pct)
    row["unit_cogs"] = _fmt(unit_cogs)
    row["landed_cost"] = _fmt(landed_cost)
    row["referral_fee"] = _fmt(referral_fee)
    row["fulfillment_fee"] = _fmt(fulfillment_fee)
    row["storage_fee"] = _fmt(storage_fee)
    row["allowance_pct"] = _fmt(allowance_pct)
    row["return_rate_pct"] = _fmt(return_rate_pct)


def _soften_inventory_video_spend(row: dict[str, str]) -> None:
    """Keep inventory-constrained video campaigns from looking economically broken."""

    spend = float(row["spend"]) * 0.72
    budget_spent_to_date = float(row["budget_spent_to_date"]) * 0.72
    budget_daily = float(row["budget_daily"]) * 0.72
    attributed_orders = _scaled_int(row["attributed_orders"], 1.08)
    attributed_units = max(attributed_orders, _scaled_int(row["attributed_units"], 1.10))
    organic_units = int(float(row["organic_units"]))
    promo_price = float(row["promo_price"])

    row["spend"] = _fmt(spend)
    row["budget_spent_to_date"] = _fmt(budget_spent_to_date)
    row["budget_daily"] = _fmt(budget_daily)
    row["attributed_orders"] = str(attributed_orders)
    row["attributed_units"] = str(attributed_units)
    row["attributed_sales"] = _fmt(attributed_units * promo_price)
    row["organic_sales"] = _fmt(organic_units * promo_price)
    row["total_units"] = str(attributed_units + organic_units)
    row["total_sales"] = _fmt((attributed_units + organic_units) * promo_price)


def _scale_volume_fields(
    row: dict[str, str],
    attributed_multiplier: float,
    organic_multiplier: float,
    traffic_multiplier: float,
) -> None:
    """Boost demand signals for the healthy-promo cohort while keeping row-level consistency."""

    attributed_orders = _scaled_int(row["attributed_orders"], attributed_multiplier)
    attributed_units = max(attributed_orders, _scaled_int(row["attributed_units"], attributed_multiplier))
    organic_units = _scaled_int(row["organic_units"], organic_multiplier)
    total_units = attributed_units + organic_units
    page_views = _scaled_int(row["page_views"], traffic_multiplier)
    sessions = _scaled_int(row["sessions"], traffic_multiplier)
    add_to_cart = _scaled_int(row["add_to_cart"], traffic_multiplier)
    promo_price = float(row["selling_price"]) * 0.92

    row["attributed_orders"] = str(attributed_orders)
    row["attributed_units"] = str(attributed_units)
    row["organic_units"] = str(organic_units)
    row["total_units"] = str(total_units)
    row["page_views"] = str(page_views)
    row["sessions"] = str(sessions)
    row["add_to_cart"] = str(add_to_cart)
    row["attributed_sales"] = _fmt(attributed_units * promo_price)
    row["organic_sales"] = _fmt(organic_units * promo_price)
    row["total_sales"] = _fmt((attributed_units + organic_units) * promo_price)


def _scaled_int(value: str, multiplier: float) -> int:
    """Scale an integer-like string value and return an integer."""

    return max(1, int(round(int(float(value)) * multiplier)))


def _fmt(value: float) -> str:
    """Format numeric values consistently for CSV output."""

    return f"{value:.2f}"


if __name__ == "__main__":
    main()
