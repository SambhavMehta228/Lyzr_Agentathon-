# Mini HAIOSA Input Source Schema

## Canonical Input Files

Primary file:

[amazon_input_source_28d_15120.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/raw/amazon_input_source_28d_15120.csv:1)

Compatibility copies:

- [amazon_raw_signals_28d.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/raw/amazon_raw_signals_28d.csv:1)
- [amazon_input_source_full_28d_15120.csv](/Users/cashify/Desktop/Lyzr%20Agent/data/raw/amazon_input_source_full_28d_15120.csv:1)

## Current Contract

The input data was trimmed down to only the fields required by the implemented workflow.

Current size:

- `15,120` data rows
- `28` daily snapshots
- `30` ASINs
- `68` required columns

## Row Grain

Each row represents:

`snapshot_date x asin x campaign x target`

This is the minimum useful operational grain for the current workflow because it lets us:

- compute slice-level paid media performance
- aggregate up to `ASIN`, `SKU`, and `CAMPAIGN`
- preserve 28 days of memory for transitions
- generate decision-grade outputs without carrying unused source baggage

## Required Columns

### Identity And Hierarchy

- `snapshot_date`
- `channel_model`
- `brand`
- `category`
- `subcategory`
- `asin`
- `sku`
- `product_name`
- `lifecycle_stage`
- `campaign_id`
- `campaign_name`
- `campaign_type`
- `target_id`

### Paid Media And Budget

- `budget_daily`
- `budget_spent_to_date`
- `impressions`
- `clicks`
- `spend`
- `attributed_orders`
- `attributed_units`
- `attributed_sales`

### Demand And Traffic

- `organic_units`
- `organic_sales`
- `total_units`
- `total_sales`
- `page_views`
- `sessions`
- `add_to_cart`

### Inventory And Supply

- `available_to_promise_units`
- `inbound_units`
- `forecast_daily_units`
- `lead_time_days`

### Pricing, Cost, And Promo Inputs

- `selling_price`
- `competitor_price`
- `promo_price`
- `promotion_type`
- `discount_pct`
- `coupon_flag`
- `promo_redemption_rate_pct`
- `promo_units_share_pct`
- `unit_cogs`
- `landed_cost`
- `referral_fee`
- `fulfillment_fee`
- `storage_fee`
- `allowance_pct`
- `return_rate_pct`

### Listing Inputs

- `title_score`
- `bullet_score`
- `image_score`
- `aplus_flag`
- `image_count`
- `rating`
- `review_count`
- `suppression_flag`
- `content_freshness_days`

### Marketplace Position Inputs

- `buy_box_share_pct`
- `organic_rank`
- `category_rank`
- `traffic_share_pct`
- `share_of_voice_pct`
- `competitor_count`
- `marketplace_signal`

### Freshness And Demo Control

- `ads_updated_at`
- `inventory_updated_at`
- `pricing_updated_at`
- `listing_updated_at`
- `scenario_tag`

## Derived Inside The Pipeline

These are no longer stored as input columns because the workflow computes them directly:

- `budget_utilization_pct`
- `ctr_pct`
- `conversion_rate_pct`
- `cpc`
- `roas`
- `acos_pct`
- `days_of_cover`
- `weeks_of_cover`
- `stockout_risk_score`
- `competitor_price_index`
- `content_score`
- `contribution_margin_pct`
- `freshness_score`

## Mapping To The 7 State Metrics

### 1. `demand_health`

Primary fields:

- `total_units`
- `total_sales`
- `organic_units`
- `organic_sales`
- `page_views`
- `sessions`
- `add_to_cart`
- `traffic_share_pct`
- `organic_rank`

### 2. `ad_efficiency`

Primary fields:

- `budget_daily`
- `budget_spent_to_date`
- `impressions`
- `clicks`
- `spend`
- `attributed_orders`
- `attributed_units`
- `attributed_sales`

### 3. `inventory_health`

Primary fields:

- `available_to_promise_units`
- `inbound_units`
- `forecast_daily_units`
- `lead_time_days`

### 4. `pricing_margin_health`

Primary fields:

- `selling_price`
- `competitor_price`
- `promo_price`
- `unit_cogs`
- `landed_cost`
- `referral_fee`
- `fulfillment_fee`
- `storage_fee`
- `allowance_pct`
- `return_rate_pct`
- `discount_pct`

### 5. `listing_health`

Primary fields:

- `title_score`
- `bullet_score`
- `image_score`
- `aplus_flag`
- `image_count`
- `rating`
- `review_count`
- `suppression_flag`
- `content_freshness_days`

### 6. `promotion_health`

Primary fields:

- `promotion_type`
- `discount_pct`
- `coupon_flag`
- `promo_redemption_rate_pct`
- `promo_units_share_pct`

### 7. `marketplace_position`

Primary fields:

- `buy_box_share_pct`
- `organic_rank`
- `category_rank`
- `traffic_share_pct`
- `share_of_voice_pct`
- `competitor_count`
- `marketplace_signal`

## Important Modeling Note

The file is still intentionally denormalized for hackathon speed.

That means product-day context such as pricing, listing, and inventory is repeated across multiple target rows.

The implemented workflow handles that by:

- summing additive fields
- deduplicating campaign budgets
- carrying forward representative product-day context fields

That keeps the input lean while still supporting an industry-grade pipeline structure.
