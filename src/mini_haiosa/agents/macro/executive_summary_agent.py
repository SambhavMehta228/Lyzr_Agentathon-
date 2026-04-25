"""Executive-summary macro agent for producing a concise business-facing run summary."""

from collections import Counter

from mini_haiosa.domain.models import EntityStateRecord, RecommendationRecord, StateTransitionRecord


class ExecutiveSummaryAgent:
    """Build a compact JSON summary of the latest workflow outcome."""

    def run(
        self,
        current_state: list[EntityStateRecord],
        recommendations: list[RecommendationRecord],
        transitions: list[StateTransitionRecord],
    ) -> dict[str, object]:
        """Return a summary payload for dashboards, demos, and operators."""

        state_counts = Counter(record.overall_label for record in current_state)
        action_counts = Counter(record.action for record in recommendations)
        latest_date = max(record.snapshot_date for record in current_state)
        top_risks = sorted(current_state, key=lambda record: (record.overall_score, -record.spend))[:5]
        top_opportunities = [
            record
            for record in recommendations
            if record.action in {"SCALE", "PROMOTE", "PROTECT"}
        ][:5]
        latest_transitions = [transition for transition in transitions if transition.snapshot_date == latest_date]
        latest_transition_preview = latest_transitions[:10]

        return {
            "snapshot_date": latest_date,
            "entity_count": len(current_state),
            "recommendation_count": len(recommendations),
            "transition_count": len(latest_transitions),
            "state_counts": dict(state_counts),
            "action_counts": dict(action_counts),
            "top_risks": [
                {
                    "entity_type": record.entity_type,
                    "entity_id": record.entity_id,
                    "entity_name": record.entity_name,
                    "overall_label": record.overall_label,
                    "overall_score": round(record.overall_score, 2),
                }
                for record in top_risks
            ],
            "top_opportunities": [
                {
                    "entity_type": record.entity_type,
                    "entity_id": record.entity_id,
                    "entity_name": record.entity_name,
                    "action": record.action,
                    "priority": record.priority,
                    "confidence_score": round(record.confidence_score, 2),
                }
                for record in top_opportunities
            ],
            "recent_transitions": [
                {
                    "entity_type": transition.entity_type,
                    "entity_id": transition.entity_id,
                    "dimension": transition.dimension,
                    "direction": transition.direction,
                    "magnitude": transition.magnitude,
                    "current_label": transition.current_label,
                }
                for transition in latest_transition_preview
            ],
        }
