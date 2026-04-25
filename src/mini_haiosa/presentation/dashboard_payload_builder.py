"""Builder for converting pipeline outputs into a frontend-ready control-tower payload."""

from collections import Counter, defaultdict
from datetime import datetime, timezone
from statistics import mean

from mini_haiosa.domain.models import (
    ControlTowerRunSummary,
    EntityStateRecord,
    RecommendationRecord,
    StateTransitionRecord,
)


DIMENSIONS = (
    "demand_health",
    "ad_efficiency",
    "inventory_health",
    "pricing_margin_health",
    "listing_health",
    "promotion_health",
    "marketplace_position",
)

STATE_DIMENSION_CATALOG = (
    {
        "dimension": "demand_health",
        "label": "Demand Health",
        "description": "Measures demand quality using sales velocity, traffic share, and conversion signals.",
    },
    {
        "dimension": "ad_efficiency",
        "label": "Ad Efficiency",
        "description": "Measures whether paid spend is creating efficient incremental revenue.",
    },
    {
        "dimension": "inventory_health",
        "label": "Inventory Health",
        "description": "Measures stock cover, stockout risk, and inventory readiness against live demand.",
    },
    {
        "dimension": "pricing_margin_health",
        "label": "Pricing and Margin Health",
        "description": "Measures contribution economics after price, cost, and fee pressure.",
    },
    {
        "dimension": "listing_health",
        "label": "Listing Health",
        "description": "Measures listing quality, content readiness, and suppression risk.",
    },
    {
        "dimension": "promotion_health",
        "label": "Promotion Health",
        "description": "Measures whether promotions are scaling demand profitably.",
    },
    {
        "dimension": "marketplace_position",
        "label": "Marketplace Position",
        "description": "Measures buy box strength, rank, and competitive visibility.",
    },
)

ACTION_CATALOG = (
    {
        "action": "SCALE",
        "label": "Scale",
        "intent": "Increase investment behind entities with aligned demand, efficiency, and economics.",
    },
    {
        "action": "HOLD",
        "label": "Hold",
        "intent": "Maintain current posture while monitoring for change.",
    },
    {
        "action": "REDUCE_SPEND",
        "label": "Reduce Spend",
        "intent": "Pull back budget where paid efficiency is slipping below guardrail.",
    },
    {
        "action": "PAUSE",
        "label": "Pause",
        "intent": "Stop paid activity where spend is clearly destroying value.",
    },
    {
        "action": "FIX_LISTING",
        "label": "Fix Listing",
        "intent": "Resolve listing quality or suppression issues that are blocking conversion.",
    },
    {
        "action": "RESTOCK",
        "label": "Restock",
        "intent": "Recover supply where demand is live and inventory is constraining growth.",
    },
    {
        "action": "PROMOTE",
        "label": "Promote",
        "intent": "Lean into promotions that are converting efficiently without breaking margin.",
    },
    {
        "action": "PROTECT",
        "label": "Protect",
        "intent": "Defend marketplace position where traction is slipping but economics remain viable.",
    },
    {
        "action": "INVESTIGATE",
        "label": "Investigate",
        "intent": "Escalate to operator review when economics or state signals conflict.",
    },
)


class DashboardPayloadBuilder:
    """Shape processed outputs into a realistic frontend integration contract."""

    def build(
        self,
        run_summary: ControlTowerRunSummary,
        current_state: list[EntityStateRecord],
        state_history: list[EntityStateRecord],
        recommendations: list[RecommendationRecord],
        transitions: list[StateTransitionRecord],
        executive_summary: dict[str, object],
    ) -> dict[str, object]:
        """Return the complete dashboard payload for the web layer."""

        latest_date = max(record.snapshot_date for record in current_state)
        asin_current = [record for record in current_state if record.entity_type == "ASIN"]
        asin_history = [record for record in state_history if record.entity_type == "ASIN"]
        latest_recommendation_map = {
            (record.entity_type, record.entity_id): record
            for record in recommendations
        }

        payload = {
            "metadata": self._metadata(run_summary, latest_date),
            "overview": self._overview(asin_current, current_state, recommendations, transitions, executive_summary),
            "charts": self._charts(asin_history, current_state, recommendations, transitions),
            "tables": {
                "current_entities": self._entity_cards(current_state, latest_recommendation_map, transitions),
                "recommendations": [self._recommendation_card(record, current_state) for record in recommendations],
                "recent_transitions": self._transition_cards(transitions, limit=80),
            },
            "agent_execution": self._agent_execution(run_summary),
            "contracts": self._contracts(current_state),
        }
        return payload

    def _metadata(self, run_summary: ControlTowerRunSummary, latest_date: str) -> dict[str, object]:
        """Build payload metadata."""

        return {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "latest_snapshot_date": latest_date,
            "input_path": str(run_summary.input_path),
            "output_dir": str(run_summary.output_dir),
            "execution_mode": "deterministic_core_hybrid_ready",
            "filter_scope": "tables_only",
            "applied_filters": {
                "entity_type": "all",
                "scenario_tag": "all",
                "action": "all",
                "overall_label": "all",
                "limit": None,
            },
            "run_counts": {
                "raw_rows": run_summary.raw_row_count,
                "snapshots": run_summary.snapshot_count,
                "state_records": run_summary.state_record_count,
                "current_state": run_summary.current_state_count,
                "transitions": run_summary.transition_count,
                "recommendations": run_summary.recommendation_count,
            },
        }

    def _overview(
        self,
        asin_current: list[EntityStateRecord],
        current_state: list[EntityStateRecord],
        recommendations: list[RecommendationRecord],
        transitions: list[StateTransitionRecord],
        executive_summary: dict[str, object],
    ) -> dict[str, object]:
        """Build top-level KPI cards."""

        latest_date = max(record.snapshot_date for record in current_state)
        latest_transitions = [record for record in transitions if record.snapshot_date == latest_date]
        return {
            "kpis": {
                "total_revenue": round(sum(record.total_sales for record in asin_current), 2),
                "total_spend": round(sum(record.spend for record in asin_current), 2),
                "total_units": sum(record.total_units for record in asin_current),
                "average_overall_score": round(mean(record.overall_score for record in current_state), 2),
                "at_risk_entities": sum(1 for record in current_state if record.overall_label == "AT_RISK"),
                "strong_entities": sum(1 for record in current_state if record.overall_label == "STRONG"),
                "recommendation_count": len(recommendations),
                "transition_count": len(latest_transitions),
            },
            "state_counts": executive_summary["state_counts"],
            "action_counts": executive_summary["action_counts"],
            "top_risks": executive_summary["top_risks"],
            "top_opportunities": executive_summary["top_opportunities"],
        }

    def _charts(
        self,
        asin_history: list[EntityStateRecord],
        current_state: list[EntityStateRecord],
        recommendations: list[RecommendationRecord],
        transitions: list[StateTransitionRecord],
    ) -> dict[str, object]:
        """Build chart-friendly series for the frontend."""

        return {
            "daily_business_trend": self._daily_business_trend(asin_history),
            "daily_state_mix": self._daily_state_mix(asin_history),
            "current_state_distribution": self._current_state_distribution(current_state),
            "dimension_distribution": self._dimension_distribution(current_state),
            "action_distribution": self._action_distribution(recommendations),
            "scenario_action_distribution": self._scenario_action_distribution(current_state, recommendations),
            "scenario_performance": self._scenario_performance(current_state),
            "transition_trend": self._transition_trend(transitions),
        }

    def _daily_business_trend(self, asin_history: list[EntityStateRecord]) -> list[dict[str, object]]:
        """Aggregate daily revenue, spend, units, and overall score on ASIN grain."""

        grouped: dict[str, list[EntityStateRecord]] = defaultdict(list)
        for record in asin_history:
            grouped[record.snapshot_date].append(record)

        rows: list[dict[str, object]] = []
        for snapshot_date in sorted(grouped):
            day_rows = grouped[snapshot_date]
            rows.append(
                {
                    "snapshot_date": snapshot_date,
                    "revenue": round(sum(record.total_sales for record in day_rows), 2),
                    "spend": round(sum(record.spend for record in day_rows), 2),
                    "units": sum(record.total_units for record in day_rows),
                    "average_overall_score": round(mean(record.overall_score for record in day_rows), 2),
                    "at_risk_entities": sum(1 for record in day_rows if record.overall_label == "AT_RISK"),
                }
            )
        return rows

    def _daily_state_mix(self, asin_history: list[EntityStateRecord]) -> list[dict[str, object]]:
        """Build a daily state-mix series on ASIN grain."""

        grouped: dict[str, Counter] = defaultdict(Counter)
        for record in asin_history:
            grouped[record.snapshot_date][record.overall_label] += 1

        rows: list[dict[str, object]] = []
        for snapshot_date in sorted(grouped):
            counts = grouped[snapshot_date]
            rows.append(
                {
                    "snapshot_date": snapshot_date,
                    "at_risk": counts.get("AT_RISK", 0),
                    "stable": counts.get("STABLE", 0),
                    "strong": counts.get("STRONG", 0),
                    "leading": counts.get("LEADING", 0),
                    "critical": counts.get("CRITICAL", 0),
                }
            )
        return rows

    def _current_state_distribution(self, current_state: list[EntityStateRecord]) -> dict[str, object]:
        """Build latest current-state distribution cards."""

        overall = Counter(record.overall_label for record in current_state)
        by_entity_type: dict[str, dict[str, int]] = {}
        for entity_type in sorted({record.entity_type for record in current_state}):
            rows = [record for record in current_state if record.entity_type == entity_type]
            by_entity_type[entity_type] = dict(Counter(record.overall_label for record in rows))
        return {
            "overall": dict(overall),
            "by_entity_type": by_entity_type,
        }

    def _dimension_distribution(self, current_state: list[EntityStateRecord]) -> list[dict[str, object]]:
        """Build label counts per dimension for the latest current state."""

        rows: list[dict[str, object]] = []
        for dimension in DIMENSIONS:
            counts = Counter(record.metric_labels[dimension] for record in current_state)
            rows.append(
                {
                    "dimension": dimension,
                    "labels": dict(counts),
                }
            )
        return rows

    def _action_distribution(self, recommendations: list[RecommendationRecord]) -> list[dict[str, object]]:
        """Build action-count distribution for the latest recommendation set."""

        counts = Counter(record.action for record in recommendations)
        return [
            {"action": action, "count": count}
            for action, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        ]

    def _scenario_action_distribution(
        self,
        current_state: list[EntityStateRecord],
        recommendations: list[RecommendationRecord],
    ) -> list[dict[str, object]]:
        """Build action counts by scenario for grouped charts."""

        current_index = {(record.entity_type, record.entity_id): record for record in current_state}
        grouped: dict[str, Counter] = defaultdict(Counter)
        for recommendation in recommendations:
            record = current_index[(recommendation.entity_type, recommendation.entity_id)]
            grouped[record.scenario_tag][recommendation.action] += 1
        return [
            {
                "scenario_tag": scenario_tag,
                "actions": dict(counter),
            }
            for scenario_tag, counter in sorted(grouped.items())
        ]

    def _scenario_performance(self, current_state: list[EntityStateRecord]) -> list[dict[str, object]]:
        """Build scenario-level KPI rollups on latest ASIN grain."""

        asin_rows = [record for record in current_state if record.entity_type == "ASIN"]
        grouped: dict[str, list[EntityStateRecord]] = defaultdict(list)
        for record in asin_rows:
            grouped[record.scenario_tag].append(record)

        rows: list[dict[str, object]] = []
        for scenario_tag in sorted(grouped):
            scenario_rows = grouped[scenario_tag]
            rows.append(
                {
                    "scenario_tag": scenario_tag,
                    "entity_count": len(scenario_rows),
                    "revenue": round(sum(record.total_sales for record in scenario_rows), 2),
                    "spend": round(sum(record.spend for record in scenario_rows), 2),
                    "units": sum(record.total_units for record in scenario_rows),
                    "average_overall_score": round(mean(record.overall_score for record in scenario_rows), 2),
                    "average_margin_pct": round(mean(record.contribution_margin_pct for record in scenario_rows), 2),
                }
            )
        return rows

    def _transition_trend(self, transitions: list[StateTransitionRecord]) -> list[dict[str, object]]:
        """Build a daily transition count series."""

        grouped: dict[str, Counter] = defaultdict(Counter)
        for record in transitions:
            grouped[record.snapshot_date][record.direction] += 1
            grouped[record.snapshot_date]["total"] += 1

        rows: list[dict[str, object]] = []
        for snapshot_date in sorted(grouped):
            counts = grouped[snapshot_date]
            rows.append(
                {
                    "snapshot_date": snapshot_date,
                    "total": counts.get("total", 0),
                    "favorable": counts.get("favorable", 0),
                    "unfavorable": counts.get("unfavorable", 0),
                    "mixed": counts.get("mixed", 0),
                }
            )
        return rows

    def _entity_cards(
        self,
        current_state: list[EntityStateRecord],
        recommendation_map: dict[tuple[str, str], RecommendationRecord],
        transitions: list[StateTransitionRecord],
    ) -> dict[str, list[dict[str, object]]]:
        """Build entity lists grouped by entity type."""

        transition_index: dict[tuple[str, str], list[StateTransitionRecord]] = defaultdict(list)
        for transition in transitions:
            transition_index[(transition.entity_type, transition.entity_id)].append(transition)

        grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
        for record in current_state:
            grouped[record.entity_type].append(
                {
                    "entity_type": record.entity_type,
                    "entity_id": record.entity_id,
                    "entity_name": record.entity_name,
                    "scenario_tag": record.scenario_tag,
                    "overall": {
                        "score": round(record.overall_score, 2),
                        "label": record.overall_label,
                        "direction": record.overall_direction,
                        "confidence_score": round(record.confidence_score, 2),
                    },
                    "guardrail_flags": [flag for flag in record.guardrail_flags.split(",") if flag],
                    "metrics": [
                        {
                            "dimension": dimension,
                            "score": round(record.metric_scores[dimension], 2),
                            "label": record.metric_labels[dimension],
                            "confidence_score": round(record.metric_confidences[dimension], 2),
                            "direction": record.metric_directions[dimension],
                            "evidence": record.metric_evidence[dimension],
                        }
                        for dimension in DIMENSIONS
                    ],
                    "business_metrics": {
                        "total_sales": round(record.total_sales, 2),
                        "spend": round(record.spend, 2),
                        "total_units": record.total_units,
                        "roas": round(record.roas, 2),
                        "acos_pct": round(record.acos_pct, 2),
                        "days_of_cover": round(record.days_of_cover, 2),
                        "contribution_margin_pct": round(record.contribution_margin_pct, 2),
                        "buy_box_share_pct": round(record.buy_box_share_pct, 2),
                        "traffic_share_pct": round(record.traffic_share_pct, 2),
                        "organic_rank": record.organic_rank,
                    },
                    "latest_recommendation": self._linked_recommendation(
                        recommendation_map.get((record.entity_type, record.entity_id))
                    ),
                    "recent_transition_count": len(transition_index.get((record.entity_type, record.entity_id), [])),
                }
            )

        return {
            entity_type.lower(): sorted(
                grouped[entity_type],
                key=lambda row: (-row["overall"]["score"], row["entity_id"]),
                reverse=False,
            )
            for entity_type in grouped
        }

    def _recommendation_card(
        self,
        record: RecommendationRecord,
        current_state: list[EntityStateRecord],
    ) -> dict[str, object]:
        """Build a frontend-ready recommendation card."""

        state_index = {(row.entity_type, row.entity_id): row for row in current_state}
        state_record = state_index[(record.entity_type, record.entity_id)]
        return {
            "snapshot_date": record.snapshot_date,
            "entity_type": record.entity_type,
            "entity_id": record.entity_id,
            "entity_name": record.entity_name,
            "scenario_tag": state_record.scenario_tag,
            "action": record.action,
            "priority": record.priority,
            "confidence_score": round(record.confidence_score, 2),
            "reason_code": record.reason_code,
            "rationale": record.rationale,
            "impacted_dimensions": record.impacted_dimensions.split(","),
            "evidence": record.evidence,
            "overall_label": record.overall_label,
            "guardrail_flags": [flag for flag in state_record.guardrail_flags.split(",") if flag],
        }

    def _transition_cards(self, transitions: list[StateTransitionRecord], limit: int) -> list[dict[str, object]]:
        """Build recent transition cards sorted newest-first."""

        ordered = sorted(
            transitions,
            key=lambda row: (row.snapshot_date, row.magnitude, row.direction),
            reverse=True,
        )
        return [
            {
                "snapshot_date": record.snapshot_date,
                "entity_type": record.entity_type,
                "entity_id": record.entity_id,
                "entity_name": record.entity_name,
                "dimension": record.dimension,
                "prior_label": record.prior_label,
                "current_label": record.current_label,
                "score_delta": round(record.score_delta, 2),
                "direction": record.direction,
                "magnitude": record.magnitude,
                "evidence": record.evidence,
            }
            for record in ordered[:limit]
        ]

    def _agent_execution(self, run_summary: ControlTowerRunSummary) -> dict[str, object]:
        """Build a deterministic-but-agentic execution trace."""

        return {
            "execution_mode": "deterministic_core_with_llm_ready_routing",
            "current_model_usage": "no_live_model_calls",
            "stage_trace": [
                {
                    "stage": "signal_ingestion",
                    "agent": "Signal Ingestion Agent",
                    "status": "completed",
                    "input_units": run_summary.raw_row_count,
                    "output_units": run_summary.raw_row_count,
                    "recommended_model": "gpt-5.4-mini",
                },
                {
                    "stage": "state_builder",
                    "agent": "State Builder Agent",
                    "status": "completed",
                    "input_units": run_summary.raw_row_count,
                    "output_units": run_summary.snapshot_count,
                    "recommended_model": "deterministic",
                },
                {
                    "stage": "state_analysis",
                    "agent": "State Analyst Agent",
                    "status": "completed",
                    "input_units": run_summary.snapshot_count,
                    "output_units": run_summary.state_record_count,
                    "recommended_model": "gpt-5.4-mini",
                },
                {
                    "stage": "recommendationing",
                    "agent": "Recommendation Agent",
                    "status": "completed",
                    "input_units": run_summary.current_state_count,
                    "output_units": run_summary.recommendation_count,
                    "recommended_model": "gpt-5.4",
                },
                {
                    "stage": "summary",
                    "agent": "Executive Summary Agent",
                    "status": "completed",
                    "input_units": run_summary.recommendation_count,
                    "output_units": 1,
                    "recommended_model": "gpt-5.4-mini",
                },
            ],
        }

    def _linked_recommendation(self, recommendation: RecommendationRecord | None) -> dict[str, object] | None:
        """Convert a linked recommendation into a compact nested object."""

        if recommendation is None:
            return None
        return {
            "action": recommendation.action,
            "priority": recommendation.priority,
            "confidence_score": round(recommendation.confidence_score, 2),
            "reason_code": recommendation.reason_code,
            "impacted_dimensions": recommendation.impacted_dimensions.split(","),
            "rationale": recommendation.rationale,
        }

    def _contracts(self, current_state: list[EntityStateRecord]) -> dict[str, object]:
        """Build backend contracts and frontend integration metadata."""

        return {
            "input_endpoint": {
                "method": "POST",
                "path": "/api/input/run",
            },
            "output_endpoint": {
                "method": "GET",
                "path": "/api/output/dashboard",
            },
            "filter_catalog": {
                "entity_types": sorted({record.entity_type.lower() for record in current_state}),
                "scenario_tags": sorted({record.scenario_tag for record in current_state}),
                "actions": [row["action"] for row in ACTION_CATALOG],
                "overall_labels": ["CRITICAL", "AT_RISK", "STABLE", "STRONG", "LEADING"],
                "dimensions": [row["dimension"] for row in STATE_DIMENSION_CATALOG],
            },
            "state_dimension_catalog": list(STATE_DIMENSION_CATALOG),
            "action_catalog": list(ACTION_CATALOG),
            "chart_catalog": [
                {
                    "chart_key": "daily_business_trend",
                    "recommended_visual": "dual_axis_line_bar",
                    "primary_grain": "snapshot_date",
                    "measures": ["revenue", "spend", "units", "average_overall_score", "at_risk_entities"],
                },
                {
                    "chart_key": "daily_state_mix",
                    "recommended_visual": "stacked_area",
                    "primary_grain": "snapshot_date",
                    "measures": ["critical", "at_risk", "stable", "strong", "leading"],
                },
                {
                    "chart_key": "current_state_distribution",
                    "recommended_visual": "donut_and_grouped_bar",
                    "primary_grain": "overall_label",
                    "measures": ["overall", "by_entity_type"],
                },
                {
                    "chart_key": "dimension_distribution",
                    "recommended_visual": "heatmap_or_grouped_bar",
                    "primary_grain": "dimension",
                    "measures": ["labels"],
                },
                {
                    "chart_key": "action_distribution",
                    "recommended_visual": "ranked_bar",
                    "primary_grain": "action",
                    "measures": ["count"],
                },
                {
                    "chart_key": "scenario_action_distribution",
                    "recommended_visual": "grouped_bar",
                    "primary_grain": "scenario_tag",
                    "measures": ["actions"],
                },
                {
                    "chart_key": "scenario_performance",
                    "recommended_visual": "comparative_cards_or_scatter",
                    "primary_grain": "scenario_tag",
                    "measures": ["entity_count", "revenue", "spend", "units", "average_overall_score", "average_margin_pct"],
                },
                {
                    "chart_key": "transition_trend",
                    "recommended_visual": "multi_series_line",
                    "primary_grain": "snapshot_date",
                    "measures": ["total", "favorable", "unfavorable", "mixed"],
                },
            ],
        }
