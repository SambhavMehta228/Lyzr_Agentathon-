"""Ad-efficiency micro agent for scoring paid-media productivity and budget quality."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


class AdEfficiencyAgent:
    """Score ad efficiency using return, conversion, click quality, and pacing."""

    dimension = "ad_efficiency"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        score = (
            score_from_bands(float(snapshot["roas"]), (0.8, 1.6, 2.4, 3.4))
            + score_from_bands(float(snapshot["acos_pct"]), (140.0, 85.0, 50.0, 28.0), higher_is_better=False)
            + score_from_bands(float(snapshot["conversion_rate_pct"]), (1.5, 4.0, 7.0, 10.0))
            + score_from_bands(float(snapshot["budget_utilization_pct"]), (115.0, 100.0, 88.0, 70.0), higher_is_better=False)
        ) / 4.0
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("ads_updated_at",),
            volume_components=[
                (float(snapshot["impressions"]), 1800.0),
                (float(snapshot["clicks"]), 60.0),
                (float(snapshot["spend"]), 120.0),
                (float(snapshot["attributed_orders"]), 4.0),
            ],
            score=score,
        )
        evidence = (
            f"roas={float(snapshot['roas']):.2f}; acos={float(snapshot['acos_pct']):.2f}; "
            f"conversion={float(snapshot['conversion_rate_pct']):.2f}; budget_utilization={float(snapshot['budget_utilization_pct']):.2f}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
