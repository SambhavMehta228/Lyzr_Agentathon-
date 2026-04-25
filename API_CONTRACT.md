# Mini HAIOSA API Contract

## Purpose

This document defines the two integration endpoints for Mini HAIOSA and the complete output payload your frontend teammate can consume directly.

The API is intentionally simple:

1. one endpoint to run the workflow from input
2. one endpoint to fetch the frontend-ready output payload

## Server Entry Point

Run the API server with:

```bash
PYTHONPATH=/Users/cashify/Desktop/Lyzr\ Agent/src python3 -m mini_haiosa.api.server
```

Default address:

`http://127.0.0.1:8090`

## Endpoint 1: Run Workflow

### Request

`POST /api/input/run`

Optional JSON body:

```json
{
  "input_path": "/Users/cashify/Desktop/Lyzr Agent/data/raw/amazon_input_source_28d_15120.csv",
  "output_dir": "/Users/cashify/Desktop/Lyzr Agent/data/processed"
}
```

If the body is omitted, the server uses the default configured paths.

### Response

```json
{
  "status": "completed",
  "message": "Mini HAIOSA workflow completed successfully.",
  "run_summary": {
    "input_path": "...",
    "output_dir": "...",
    "raw_row_count": 15120,
    "snapshot_count": 4200,
    "state_record_count": 4200,
    "current_state_count": 150,
    "transition_count": 1344,
    "recommendation_count": 106
  },
  "artifacts": {
    "state_history": ".../state_history.csv",
    "current_state": ".../current_state.csv",
    "transitions": ".../state_transitions.csv",
    "recommendations": ".../recommendations.csv",
    "executive_summary": ".../executive_summary.json",
    "dashboard_payload": ".../dashboard_payload.json",
    "run_manifest": ".../run_manifest.json"
  },
  "latest_snapshot_date": "2026-04-25"
}
```

## Endpoint 2: Fetch Frontend Output

### Request

`GET /api/output/dashboard`

Optional query params:

- `output_dir`
- `entity_type`
- `scenario_tag`
- `action`
- `overall_label`
- `limit`

Examples:

- `/api/output/dashboard`
- `/api/output/dashboard?entity_type=asin`
- `/api/output/dashboard?scenario_tag=scale_ready`
- `/api/output/dashboard?action=PROMOTE`
- `/api/output/dashboard?overall_label=AT_RISK`
- `/api/output/dashboard?entity_type=campaign&limit=20`

### Response Shape

The response is the full dashboard payload.

Top-level structure:

```json
{
  "metadata": {},
  "overview": {},
  "charts": {},
  "tables": {},
  "agent_execution": {},
  "contracts": {}
}
```

## Complete Output Structure

### 1. `metadata`

Purpose:

- run-level info
- source/output lineage
- top-level row counts

Shape:

```json
{
  "generated_at": "2026-04-25T06:13:00+00:00",
  "latest_snapshot_date": "2026-04-25",
  "input_path": "...",
  "output_dir": "...",
  "execution_mode": "deterministic_core_hybrid_ready",
  "filter_scope": "tables_only",
  "applied_filters": {
    "entity_type": "all",
    "scenario_tag": "all",
    "action": "all",
    "overall_label": "all",
    "limit": null
  },
  "run_counts": {
    "raw_rows": 15120,
    "snapshots": 4200,
    "state_records": 4200,
    "current_state": 150,
    "transitions": 1344,
    "recommendations": 106
  }
}
```

### 2. `overview`

Purpose:

- hero KPIs
- top risks
- top opportunities
- headline action and state counts

Shape:

```json
{
  "kpis": {
    "total_revenue": 123456.78,
    "total_spend": 23456.78,
    "total_units": 1987,
    "average_overall_score": 3.12,
    "at_risk_entities": 59,
    "strong_entities": 33,
    "recommendation_count": 106,
    "transition_count": 26
  },
  "state_counts": {
    "STRONG": 33,
    "STABLE": 58,
    "AT_RISK": 59
  },
  "action_counts": {
    "RESTOCK": 20,
    "PAUSE": 20,
    "FIX_LISTING": 20,
    "INVESTIGATE": 22,
    "REDUCE_SPEND": 3,
    "SCALE": 12,
    "PROMOTE": 8,
    "PROTECT": 1
  },
  "top_risks": [],
  "top_opportunities": []
}
```

Frontend use:

- hero metric strip
- summary cards
- risk and opportunity panels

### 3. `charts`

Purpose:

- all chart-ready series in one place

Subsections:

#### `daily_business_trend`

ASIN-level daily totals for the 28-day window.

```json
[
  {
    "snapshot_date": "2026-03-29",
    "revenue": 12345.67,
    "spend": 2345.67,
    "units": 321,
    "average_overall_score": 3.21,
    "at_risk_entities": 8
  }
]
```

Best for:

- line charts
- combo revenue/spend chart
- overall-score trend chart

#### `daily_state_mix`

Daily ASIN-level label distribution.

```json
[
  {
    "snapshot_date": "2026-03-29",
    "at_risk": 6,
    "stable": 12,
    "strong": 10,
    "leading": 2,
    "critical": 0
  }
]
```

Best for:

- stacked area chart
- stacked bar chart

#### `current_state_distribution`

Latest state distribution overall and by entity type.

```json
{
  "overall": {
    "AT_RISK": 59,
    "STABLE": 58,
    "STRONG": 33
  },
  "by_entity_type": {
    "ASIN": {},
    "SKU": {},
    "CAMPAIGN": {}
  }
}
```

Best for:

- donut chart
- grouped bars by entity type

#### `dimension_distribution`

Latest per-dimension label counts.

```json
[
  {
    "dimension": "pricing_margin_health",
    "labels": {
      "CRITICAL": 40,
      "AT_RISK": 50,
      "STABLE": 20,
      "STRONG": 10
    }
  }
]
```

Best for:

- heatmap
- grouped dimension bars

#### `action_distribution`

Latest recommendation mix.

```json
[
  {
    "action": "INVESTIGATE",
    "count": 22
  }
]
```

Best for:

- action donut
- ranked bar chart

#### `scenario_action_distribution`

Action counts grouped by synthetic scenario.

```json
[
  {
    "scenario_tag": "listing_recovery",
    "actions": {
      "FIX_LISTING": 20
    }
  }
]
```

Best for:

- grouped bar
- matrix
- story slide

#### `scenario_performance`

Latest ASIN-level KPI rollups by scenario.

```json
[
  {
    "scenario_tag": "scale_ready",
    "entity_count": 5,
    "revenue": 12345.67,
    "spend": 2345.67,
    "units": 321,
    "average_overall_score": 4.12,
    "average_margin_pct": 12.34
  }
]
```

Best for:

- grouped bars
- scatter plot
- comparative cards

#### `transition_trend`

Daily transition volume by direction.

```json
[
  {
    "snapshot_date": "2026-04-25",
    "total": 26,
    "favorable": 10,
    "unfavorable": 16,
    "mixed": 0
  }
]
```

Best for:

- line chart
- transition pulse chart

### 4. `tables`

Purpose:

- detail views
- drill-down drawers
- recommendation center

Subsections:

#### `current_entities`

Grouped as:

```json
{
  "asin": [],
  "sku": [],
  "campaign": []
}
```

Each entity card looks like:

```json
{
  "entity_type": "ASIN",
  "entity_id": "B0HAI0024",
  "entity_name": "Lush Valance Kora",
  "scenario_tag": "promo_ready",
  "overall": {
    "score": 3.98,
    "label": "STRONG",
    "direction": "stable",
    "confidence_score": 0.99
  },
  "guardrail_flags": [],
  "metrics": [
    {
      "dimension": "demand_health",
      "score": 4.5,
      "label": "LEADING",
      "confidence_score": 0.99,
      "direction": "improving",
      "evidence": "..."
    }
  ],
  "business_metrics": {
    "total_sales": 1234.56,
    "spend": 234.56,
    "total_units": 34,
    "roas": 4.56,
    "acos_pct": 21.9,
    "days_of_cover": 11.2,
    "contribution_margin_pct": 17.84,
    "buy_box_share_pct": 95.4,
    "traffic_share_pct": 13.8,
    "organic_rank": 8
  },
  "latest_recommendation": {
    "action": "PROMOTE",
    "priority": "P2",
    "confidence_score": 0.99,
    "reason_code": "promotion_is_scaling_profitably",
    "impacted_dimensions": ["promotion_health", "pricing_margin_health"],
    "rationale": "Promote because the active offer is converting without breaking contribution economics."
  },
  "recent_transition_count": 4
}
```

Frontend use:

- entity grid
- entity table
- detail drawer

#### `recommendations`

Each row is already card-ready:

```json
{
  "snapshot_date": "2026-04-25",
  "entity_type": "ASIN",
  "entity_id": "B0HAI0024",
  "entity_name": "Lush Valance Kora",
  "scenario_tag": "promo_ready",
  "action": "PROMOTE",
  "priority": "P2",
  "confidence_score": 0.99,
  "reason_code": "promotion_is_scaling_profitably",
  "rationale": "...",
  "impacted_dimensions": ["promotion_health", "pricing_margin_health"],
  "evidence": "...",
  "overall_label": "STRONG",
  "guardrail_flags": []
}
```

Frontend use:

- action center
- ranked recommendation cards

#### `recent_transitions`

Each row:

```json
{
  "snapshot_date": "2026-04-25",
  "entity_type": "ASIN",
  "entity_id": "B0HAI0017",
  "entity_name": "Lush Sheet Set Reyna",
  "dimension": "listing_health",
  "prior_label": "STABLE",
  "current_label": "AT_RISK",
  "score_delta": -0.75,
  "direction": "unfavorable",
  "magnitude": "moderate",
  "evidence": "..."
}
```

Frontend use:

- timeline list
- alerts stream

### 5. `agent_execution`

Purpose:

- power the orchestration view in the frontend

Shape:

```json
{
  "execution_mode": "deterministic_core_with_llm_ready_routing",
  "current_model_usage": "no_live_model_calls",
  "stage_trace": [
    {
      "stage": "signal_ingestion",
      "agent": "Signal Ingestion Agent",
      "status": "completed",
      "input_units": 15120,
      "output_units": 15120,
      "recommended_model": "gpt-5.4-mini"
    }
  ]
}
```

Frontend use:

- orchestration panel
- control tower stage view

### 6. `contracts`

Purpose:

- light self-description of the available API contract

Shape:

```json
{
  "input_endpoint": {
    "method": "POST",
    "path": "/api/input/run"
  },
  "output_endpoint": {
    "method": "GET",
    "path": "/api/output/dashboard"
  },
  "filter_catalog": {
    "entity_types": ["asin", "campaign", "sku"],
    "scenario_tags": ["competitive_decline", "inventory_constrained", "listing_recovery", "promo_ready", "scale_ready", "wasteful_ads"],
    "actions": ["SCALE", "HOLD", "REDUCE_SPEND", "PAUSE", "FIX_LISTING", "RESTOCK", "PROMOTE", "PROTECT", "INVESTIGATE"],
    "overall_labels": ["CRITICAL", "AT_RISK", "STABLE", "STRONG", "LEADING"],
    "dimensions": ["demand_health", "ad_efficiency", "inventory_health", "pricing_margin_health", "listing_health", "promotion_health", "marketplace_position"]
  },
  "state_dimension_catalog": [],
  "action_catalog": [],
  "chart_catalog": []
}
```

Frontend use:

- populate filter dropdowns directly from `contracts.filter_catalog`
- map dimension cards from `contracts.state_dimension_catalog`
- map action badges and descriptions from `contracts.action_catalog`
- decide chart component types from `contracts.chart_catalog`

## Recommended Frontend Mapping

Use these payload sections directly:

- hero KPIs: `overview.kpis`
- state donut: `charts.current_state_distribution.overall`
- action donut: `charts.action_distribution`
- business trend line: `charts.daily_business_trend`
- state trend area: `charts.daily_state_mix`
- dimension heatmap: `charts.dimension_distribution`
- scenario comparison cards: `charts.scenario_performance`
- transition chart: `charts.transition_trend`
- entity grid: `tables.current_entities`
- recommendation center: `tables.recommendations`
- alerts timeline: `tables.recent_transitions`
- agent graph: `agent_execution.stage_trace`
- filter dropdowns: `contracts.filter_catalog`
- chart registry: `contracts.chart_catalog`
- action glossary: `contracts.action_catalog`

## Current Realism

This output contract is designed to be realistic for a frontend team because:

- it separates KPI cards, charts, tables, and orchestration
- it gives chart-ready arrays instead of forcing frontend-side reshaping
- it preserves detail for drill-down views
- it keeps enough metadata for debugging and demo control
