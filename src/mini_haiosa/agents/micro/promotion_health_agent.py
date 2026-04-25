"""Promotion-health micro agent for scoring promo posture and promo-driven economics."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


class PromotionHealthAgent:
    """Score whether the current promotion strategy is healthy for growth and margin."""

    dimension = "promotion_health"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        promotion_active = 1.0 if str(snapshot["promotion_type"]) != "NONE" else 0.0
        if promotion_active == 0.0:
            base_score = 3.2 if float(snapshot["contribution_margin_pct"]) >= 10.0 else 2.7
            confidence = confidence_for(
                snapshot,
                timestamp_fields=("pricing_updated_at",),
                volume_components=[
                    (float(snapshot["total_units"]), 9.0),
                    (float(snapshot["page_views"]), 320.0),
                ],
                score=base_score,
                weights=(0.40, 0.30, 0.10),
            )
            evidence = "promotion_type=NONE; promotion posture treated as neutral without active discounting"
            return metric_result(self.dimension, base_score, confidence, evidence)

        margin_value = float(snapshot["contribution_margin_pct"])
        discount_value = float(snapshot["discount_pct"])
        redemption_value = float(snapshot["promo_redemption_rate_pct"])
        promo_units_value = float(snapshot["promo_units_share_pct"])
        margin_score = score_from_bands(margin_value, (-20.0, 0.0, 10.0, 20.0))
        discount_score = score_from_bands(discount_value, (24.0, 18.0, 10.0, 5.0), higher_is_better=False)
        redemption_score = score_from_bands(redemption_value, (8.0, 14.0, 20.0, 28.0))
        promo_units_score = score_from_bands(promo_units_value, (10.0, 18.0, 28.0, 40.0))
        score = (
            (margin_score * 0.45)
            + (discount_score * 0.20)
            + (redemption_score * 0.20)
            + (promo_units_score * 0.15)
        )
        if margin_value < -10.0:
            score = min(score, 1.6)
        elif margin_value < 0.0:
            score = min(score, 2.1)
        if discount_value >= 18.0 and margin_value < 5.0:
            score = min(score, 2.0)
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("pricing_updated_at",),
            volume_components=[
                (redemption_value, 22.0),
                (promo_units_value, 30.0),
                (float(snapshot["total_units"]), 9.0),
            ],
            score=score,
        )
        evidence = (
            f"promotion_type={snapshot['promotion_type']}; redemption={redemption_value:.2f}; "
            f"promo_units_share={promo_units_value:.2f}; margin={margin_value:.2f}; discount_pct={discount_value:.2f}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
