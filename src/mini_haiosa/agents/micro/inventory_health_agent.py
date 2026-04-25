"""Inventory-health micro agent for scoring cover, restock posture, and stockout risk."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


class InventoryHealthAgent:
    """Score inventory readiness using cover, risk, inbound support, and lead time."""

    dimension = "inventory_health"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        inbound_support = float(snapshot["inbound_units"]) / max(float(snapshot["forecast_daily_units"]), 1.0)
        score = (
            score_from_bands(float(snapshot["days_of_cover"]), (2.0, 5.0, 10.0, 18.0))
            + score_from_bands(float(snapshot["stockout_risk_score"]), (0.78, 0.56, 0.32, 0.16), higher_is_better=False)
            + score_from_bands(float(snapshot["lead_time_days"]), (28.0, 20.0, 14.0, 10.0), higher_is_better=False)
            + score_from_bands(inbound_support, (0.0, 0.2, 0.6, 1.2))
        ) / 4.0
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("inventory_updated_at",),
            volume_components=[
                (float(snapshot["available_to_promise_units"]), 80.0),
                (float(snapshot["forecast_daily_units"]), 6.0),
                (float(snapshot["inbound_units"]) + 1.0, 60.0),
            ],
            score=score,
        )
        evidence = (
            f"days_of_cover={float(snapshot['days_of_cover']):.2f}; stockout_risk={float(snapshot['stockout_risk_score']):.2f}; "
            f"inbound_units={int(snapshot['inbound_units'])}; lead_time={int(snapshot['lead_time_days'])}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
