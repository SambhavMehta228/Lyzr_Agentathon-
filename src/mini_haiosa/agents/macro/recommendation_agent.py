"""Recommendation macro agent for selecting final actions from the latest current state."""

from mini_haiosa.agents.micro.action_policy_agent import ActionPolicyAgent
from mini_haiosa.agents.micro.narrative_agent import NarrativeAgent
from mini_haiosa.domain.models import EntityStateRecord, RecommendationRecord


class RecommendationAgent:
    """Build prioritized recommendations from the latest current-state slice."""

    def __init__(self) -> None:
        self.action_policy_agent = ActionPolicyAgent()
        self.narrative_agent = NarrativeAgent()

    def run(self, records: list[EntityStateRecord]) -> list[RecommendationRecord]:
        """Return current recommendations for the latest snapshot date."""

        latest_date = max(record.snapshot_date for record in records)
        current_records = [
            record
            for record in records
            if record.snapshot_date == latest_date and record.entity_type in {"ASIN", "CAMPAIGN"}
        ]
        recommendations: list[RecommendationRecord] = []
        for record in current_records:
            action_tuple = self.action_policy_agent.choose(record)
            if action_tuple is None:
                continue
            action, priority, reason_code, impacted_dimensions = action_tuple
            rationale, evidence = self.narrative_agent.build_rationale(record, action, impacted_dimensions)
            recommendations.append(
                RecommendationRecord(
                    snapshot_date=record.snapshot_date,
                    entity_type=record.entity_type,
                    entity_id=record.entity_id,
                    entity_name=record.entity_name,
                    action=action,
                    priority=priority,
                    confidence_score=record.confidence_score,
                    reason_code=reason_code,
                    rationale=rationale,
                    impacted_dimensions=",".join(impacted_dimensions),
                    evidence=evidence,
                    overall_label=record.overall_label,
                )
            )
        return sorted(recommendations, key=lambda row: (row.priority, -row.confidence_score, row.entity_type, row.entity_id))
