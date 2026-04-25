"""Transition micro agent for detecting state changes between consecutive entity-day records."""

from mini_haiosa.domain.models import EntityStateRecord, StateTransitionRecord


class TransitionAgent:
    """Generate dimension-level transition events from ordered state history."""

    def detect(self, records: list[EntityStateRecord]) -> list[StateTransitionRecord]:
        """Create transition events for changed or sharply shifted dimensions."""

        grouped: dict[tuple[str, str], list[EntityStateRecord]] = {}
        for record in records:
            grouped.setdefault((record.entity_type, record.entity_id), []).append(record)

        transitions: list[StateTransitionRecord] = []
        for timeline in grouped.values():
            ordered = sorted(timeline, key=lambda record: record.snapshot_date)
            for prior, current in zip(ordered, ordered[1:]):
                for dimension, current_score in current.metric_scores.items():
                    prior_score = prior.metric_scores[dimension]
                    score_delta = current_score - prior_score
                    if (
                        current.metric_labels[dimension] == prior.metric_labels[dimension]
                        and abs(score_delta) < 0.5
                    ):
                        continue
                    direction = "favorable" if score_delta > 0 else "unfavorable"
                    magnitude = "major" if abs(score_delta) >= 1.2 else "moderate" if abs(score_delta) >= 0.7 else "minor"
                    transitions.append(
                        StateTransitionRecord(
                            snapshot_date=current.snapshot_date,
                            entity_type=current.entity_type,
                            entity_id=current.entity_id,
                            entity_name=current.entity_name,
                            dimension=dimension,
                            prior_label=prior.metric_labels[dimension],
                            current_label=current.metric_labels[dimension],
                            prior_score=prior_score,
                            current_score=current_score,
                            score_delta=score_delta,
                            direction=direction,
                            magnitude=magnitude,
                            evidence=current.metric_evidence[dimension],
                        )
                    )
        return transitions
