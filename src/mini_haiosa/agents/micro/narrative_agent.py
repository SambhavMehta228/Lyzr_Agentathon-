"""Narrative micro agent for converting structured action signals into concise operator language."""

from mini_haiosa.domain.models import EntityStateRecord


class NarrativeAgent:
    """Generate concise rationale strings for final recommendations."""

    def build_rationale(self, record: EntityStateRecord, action: str, impacted_dimensions: tuple[str, ...]) -> tuple[str, str]:
        """Return rationale and evidence strings for the selected action."""

        evidence = " | ".join(record.metric_evidence[dimension] for dimension in impacted_dimensions)
        rationale = self._action_rationale(record, action)
        return rationale, evidence

    def _action_rationale(self, record: EntityStateRecord, action: str) -> str:
        """Build an action-specific rationale using structured business evidence."""

        if action == "FIX_LISTING":
            return (
                "Fix listing because demand is still live, but listing readiness is degrading conversion and blocking "
                f"efficient capture. listing_health={record.metric_labels['listing_health']}, "
                f"demand_health={record.metric_labels['demand_health']}."
            )

        if action == "RESTOCK":
            return (
                "Restock because live demand is outrunning available supply and near-term stockout risk is elevated. "
                f"days_of_cover={record.days_of_cover:.2f}, demand_health={record.metric_labels['demand_health']}."
            )

        if action == "PAUSE":
            return (
                "Pause paid investment because ad efficiency is materially destructive at the current spend level. "
                f"spend={record.spend:.2f}, ad_efficiency={record.metric_labels['ad_efficiency']}, "
                f"margin_health={record.metric_labels['pricing_margin_health']}."
            )

        if action == "REDUCE_SPEND":
            return (
                "Reduce spend because paid traffic quality is below guardrail and the business is no longer earning the "
                f"same return from incremental budget. roas={record.roas:.2f}, acos_pct={record.acos_pct:.2f}."
            )

        if action == "INVESTIGATE":
            return (
                "Investigate because the economics are unstable and require operator review before further automation. "
                f"margin_health={record.metric_labels['pricing_margin_health']}, "
                f"promotion_health={record.metric_labels['promotion_health']}."
            )

        if action == "PROMOTE":
            return (
                "Promote because the active offer is converting without breaking contribution economics. "
                f"promotion_type={record.promotion_type}, margin_pct={record.contribution_margin_pct:.2f}, "
                f"promotion_health={record.metric_labels['promotion_health']}."
            )

        if action == "PROTECT":
            return (
                "Protect position because marketplace traction is slipping even though the unit economics still support "
                f"defensive action. buy_box_share_pct={record.buy_box_share_pct:.2f}, "
                f"marketplace_position={record.metric_labels['marketplace_position']}."
            )

        if action == "SCALE":
            return (
                "Scale because demand, efficiency, and unit economics are aligned with no blocking operational "
                f"guardrails. roas={record.roas:.2f}, margin_pct={record.contribution_margin_pct:.2f}, "
                f"overall_state={record.overall_label}."
            )

        return (
            f"{action} because the entity is signaling a meaningful state change that requires operator attention. "
            f"overall_state={record.overall_label}."
        )
