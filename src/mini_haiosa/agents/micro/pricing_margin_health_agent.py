"""Pricing-margin micro agent for scoring economics, competitiveness, and discount discipline."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


class PricingMarginHealthAgent:
    """Score pricing and margin quality from contribution, competition, and discounting."""

    dimension = "pricing_margin_health"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        margin_value = float(snapshot["contribution_margin_pct"])
        margin_score = score_from_bands(margin_value, (-20.0, 0.0, 10.0, 20.0))
        competitor_score = score_from_bands(
            float(snapshot["competitor_price_index"]),
            (1.10, 1.03, 0.99, 0.96),
            higher_is_better=False,
        )
        discount_score = score_from_bands(
            float(snapshot["discount_pct"]),
            (22.0, 14.0, 8.0, 3.0),
            higher_is_better=False,
        )
        score = (margin_score * 0.7) + (competitor_score * 0.15) + (discount_score * 0.15)
        if margin_value <= -20.0:
            score = min(score, 1.2)
        elif margin_value < 0.0:
            score = min(score, 2.1)
        elif margin_value < 5.0:
            score = min(score, 2.8)
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("pricing_updated_at",),
            volume_components=[
                (float(snapshot["total_units"]), 9.0),
                (float(snapshot["page_views"]), 320.0),
                (float(snapshot["competitor_price"]), 5.0),
            ],
            score=score,
        )
        evidence = (
            f"margin={margin_value:.2f}; competitor_price_index={float(snapshot['competitor_price_index']):.2f}; "
            f"discount_pct={float(snapshot['discount_pct']):.2f}; margin_score={margin_score:.2f}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
