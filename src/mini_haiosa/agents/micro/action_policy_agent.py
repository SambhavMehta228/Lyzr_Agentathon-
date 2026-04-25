"""Action-policy micro agent for mapping current-state conditions into final actions."""

from mini_haiosa.domain.models import EntityStateRecord


class ActionPolicyAgent:
    """Choose decision-grade actions from current-state records."""

    def choose(self, record: EntityStateRecord) -> tuple[str, str, str, tuple[str, ...]] | None:
        """Return action, priority, reason code, and impacted dimensions."""

        labels = record.metric_labels

        if labels["listing_health"] in {"CRITICAL", "AT_RISK"} and labels["demand_health"] in {"STABLE", "STRONG", "LEADING"}:
            return ("FIX_LISTING", "P1", "listing_quality_blocks_conversion", ("listing_health", "demand_health"))

        if (
            labels["inventory_health"] in {"CRITICAL", "AT_RISK"}
            and labels["demand_health"] in {"STRONG", "LEADING"}
            and labels["pricing_margin_health"] != "CRITICAL"
        ):
            return ("RESTOCK", "P1", "inventory_constraint_on_live_demand", ("inventory_health", "demand_health"))

        if labels["ad_efficiency"] == "CRITICAL" and record.spend > 250:
            return ("PAUSE", "P1", "paid_spend_is_destroying_value", ("ad_efficiency", "pricing_margin_health"))

        if labels["pricing_margin_health"] == "CRITICAL" or labels["promotion_health"] == "CRITICAL":
            return ("INVESTIGATE", "P1", "economics_require_operator_review", ("pricing_margin_health", "promotion_health"))

        if (
            labels["ad_efficiency"] in {"AT_RISK", "STABLE"}
            and record.spend > 180
            and (
                labels["pricing_margin_health"] == "AT_RISK"
                or labels["marketplace_position"] == "CRITICAL"
                or labels["demand_health"] == "AT_RISK"
            )
        ):
            return ("REDUCE_SPEND", "P1", "paid_efficiency_below_guardrail", ("ad_efficiency",))

        if (
            labels["promotion_health"] in {"STRONG", "LEADING"}
            and labels["pricing_margin_health"] in {"STRONG", "LEADING"}
            and record.promotion_type != "NONE"
        ):
            return ("PROMOTE", "P2", "promotion_is_scaling_profitably", ("promotion_health", "pricing_margin_health"))

        if (
            labels["marketplace_position"] in {"CRITICAL", "AT_RISK"}
            and labels["pricing_margin_health"] in {"STABLE", "STRONG", "LEADING"}
            and labels["ad_efficiency"] in {"STABLE", "STRONG", "LEADING"}
            and labels["demand_health"] != "CRITICAL"
        ):
            return ("PROTECT", "P2", "marketplace_position_is_slipping", ("marketplace_position", "demand_health"))

        if (
            record.overall_label in {"STRONG", "LEADING"}
            and labels["inventory_health"] not in {"CRITICAL", "AT_RISK"}
            and labels["pricing_margin_health"] not in {"CRITICAL", "AT_RISK"}
            and labels["listing_health"] not in {"CRITICAL", "AT_RISK"}
            and record.contribution_margin_pct >= 5.0
        ):
            return ("SCALE", "P2", "entity_is_ready_for_scaled_investment", ("demand_health", "ad_efficiency"))

        return None
