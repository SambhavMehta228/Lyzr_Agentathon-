"""Demand-health micro agent for scoring demand quality, momentum, and traffic conversion."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands, trailing_average
from mini_haiosa.agents.micro.confidence import confidence_for


class DemandHealthAgent:
    """Score entity demand using volume, traffic share, rank, and cart activity."""

    dimension = "demand_health"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        baseline_units = trailing_average(trailing_rows, "total_units", float(snapshot["total_units"]))
        baseline_share = trailing_average(trailing_rows, "traffic_share_pct", float(snapshot["traffic_share_pct"]))
        baseline_rank = trailing_average(trailing_rows, "organic_rank", float(snapshot["organic_rank"]))
        unit_ratio = float(snapshot["total_units"]) / max(baseline_units, 1.0)
        cart_rate = float(snapshot["add_to_cart"]) / max(float(snapshot["sessions"]), 1.0)
        score = (
            score_from_bands(unit_ratio, (0.75, 0.92, 1.08, 1.20))
            + score_from_bands(float(snapshot["traffic_share_pct"]), (6.0, 9.0, 12.0, 15.0))
            + score_from_bands(cart_rate, (0.05, 0.08, 0.11, 0.14))
            + score_from_bands(float(snapshot["organic_rank"]), (35.0, 22.0, 14.0, 7.0), higher_is_better=False)
        ) / 4.0
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("ads_updated_at", "inventory_updated_at"),
            volume_components=[
                (float(snapshot["sessions"]), 220.0),
                (float(snapshot["total_units"]), 9.0),
                (float(snapshot["add_to_cart"]), 24.0),
            ],
            score=score,
        )
        evidence = (
            f"units_ratio={unit_ratio:.2f}; traffic_share={float(snapshot['traffic_share_pct']):.2f}; "
            f"organic_rank={int(snapshot['organic_rank'])}; cart_rate={cart_rate:.3f}; "
            f"baseline_rank={baseline_rank:.1f}; baseline_share={baseline_share:.2f}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
