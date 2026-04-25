"""Common scoring helpers used by the Mini HAIOSA micro agents."""

from statistics import mean

from mini_haiosa.domain.models import StateMetricResult


LABELS = (
    (1.5, "CRITICAL"),
    (2.5, "AT_RISK"),
    (3.5, "STABLE"),
    (4.5, "STRONG"),
    (5.1, "LEADING"),
)


def label_for(score: float) -> str:
    """Map a numeric score into the shared five-band label scale."""

    for threshold, label in LABELS:
        if score < threshold:
            return label
    return "LEADING"


def bounded_score(value: float) -> float:
    """Clamp a score into the shared one-to-five range."""

    return max(1.0, min(5.0, value))


def score_from_bands(value: float, bands: tuple[float, float, float, float], higher_is_better: bool = True) -> float:
    """Convert a value into the one-to-five score range using four thresholds."""

    if higher_is_better:
        if value < bands[0]:
            return 1.0
        if value < bands[1]:
            return 2.0
        if value < bands[2]:
            return 3.0
        if value < bands[3]:
            return 4.0
        return 5.0

    if value > bands[0]:
        return 1.0
    if value > bands[1]:
        return 2.0
    if value > bands[2]:
        return 3.0
    if value > bands[3]:
        return 4.0
    return 5.0


def trailing_average(rows: list[dict[str, object]], field: str, default: float) -> float:
    """Return a trailing average for a field or a default when history is absent."""

    if not rows:
        return default
    return mean(float(row[field]) for row in rows)


def score_direction(current_score: float, prior_score: float | None) -> str:
    """Classify score movement into improving, deteriorating, or stable."""

    if prior_score is None:
        return "stable"
    delta = current_score - prior_score
    if delta >= 0.25:
        return "improving"
    if delta <= -0.25:
        return "deteriorating"
    return "stable"


def metric_result(
    dimension: str,
    score: float,
    confidence: float,
    evidence: str,
) -> StateMetricResult:
    """Build a metric result using the shared label mapping."""

    clean_score = bounded_score(score)
    return StateMetricResult(
        dimension=dimension,
        score=clean_score,
        label=label_for(clean_score),
        confidence=max(0.55, min(0.99, confidence)),
        evidence=evidence,
    )
