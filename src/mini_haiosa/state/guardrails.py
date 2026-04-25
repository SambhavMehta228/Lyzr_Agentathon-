"""State guardrails for capping overall health when core business constraints are violated."""

from mini_haiosa.agents.micro.common import bounded_score
from mini_haiosa.domain.models import StateMetricResult


def apply_overall_guardrail_caps(
    snapshot: dict[str, object],
    metric_results: dict[str, StateMetricResult],
    overall_score: float,
) -> tuple[float, list[str]]:
    """Cap overall state when economics, inventory, listing, or promo health are unsafe."""

    capped_score = overall_score
    flags: list[str] = []
    margin_value = float(snapshot["contribution_margin_pct"])

    if margin_value <= -20.0 or metric_results["pricing_margin_health"].label == "CRITICAL":
        capped_score = min(capped_score, 2.1)
        flags.append("margin_critical")
    elif margin_value < 0.0 or metric_results["pricing_margin_health"].label == "AT_RISK":
        capped_score = min(capped_score, 2.8)
        flags.append("margin_watch")

    if metric_results["inventory_health"].label == "CRITICAL":
        capped_score = min(capped_score, 2.2)
        flags.append("inventory_critical")
    elif metric_results["inventory_health"].label == "AT_RISK":
        capped_score = min(capped_score, 3.0)
        flags.append("inventory_watch")

    if int(snapshot["suppression_flag"]) == 1 or metric_results["listing_health"].label == "CRITICAL":
        capped_score = min(capped_score, 2.2)
        flags.append("listing_critical")
    elif metric_results["listing_health"].label == "AT_RISK":
        capped_score = min(capped_score, 3.0)
        flags.append("listing_watch")

    if metric_results["promotion_health"].label == "CRITICAL":
        capped_score = min(capped_score, 2.4)
        flags.append("promotion_critical")
    elif metric_results["promotion_health"].label == "AT_RISK":
        capped_score = min(capped_score, 3.0)
        flags.append("promotion_watch")

    return bounded_score(capped_score), flags
