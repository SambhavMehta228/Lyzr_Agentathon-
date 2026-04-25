"""Confidence helpers blending freshness, sample sufficiency, and score extremity for micro agents."""

from datetime import datetime


def freshness_for(snapshot: dict[str, object], timestamp_fields: tuple[str, ...]) -> float:
    """Return per-dimension freshness in [0, 1] from the relevant *_updated_at fields."""

    if not timestamp_fields:
        return float(snapshot.get("freshness_score", 0.85))
    snapshot_date = snapshot["snapshot_date"]
    staleness_days = []
    for field in timestamp_fields:
        timestamp = datetime.fromisoformat(str(snapshot[field])).date()
        staleness_days.append(max(0, (snapshot_date - timestamp).days))
    average_staleness = sum(staleness_days) / len(staleness_days)
    return max(0.0, min(1.0, 1.0 - (average_staleness * 0.18)))


def sample_sufficiency(volume_components: list[tuple[float, float]]) -> float:
    """Saturating sample sufficiency in [0, 1] across (current, target) volume pairs."""

    if not volume_components:
        return 0.75
    fractions = [max(0.0, min(1.0, current / max(target, 1.0))) for current, target in volume_components]
    return sum(fractions) / len(fractions)


def score_extremity(score: float) -> float:
    """Distance from the neutral score 3.0 normalized to [0, 1]."""

    return min(1.0, abs(score - 3.0) / 2.0)


def confidence_for(
    snapshot: dict[str, object],
    *,
    timestamp_fields: tuple[str, ...],
    volume_components: list[tuple[float, float]],
    score: float,
    weights: tuple[float, float, float] = (0.40, 0.40, 0.20),
) -> float:
    """Blend freshness, sample sufficiency, and score extremity into a final confidence value."""

    freshness_weight, sufficiency_weight, extremity_weight = weights
    return (
        freshness_for(snapshot, timestamp_fields) * freshness_weight
        + sample_sufficiency(volume_components) * sufficiency_weight
        + score_extremity(score) * extremity_weight
    )
