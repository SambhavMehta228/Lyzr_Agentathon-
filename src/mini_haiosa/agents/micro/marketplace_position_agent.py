"""Marketplace-position micro agent for scoring competitive posture and visibility."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


SIGNAL_MODIFIER = {
    "gaining_share": 0.35,
    "supply_risk": -0.20,
    "ad_waste": -0.15,
    "listing_recovery": 0.10,
    "promo_lift": 0.15,
    "competitive_loss": -0.45,
}


class MarketplacePositionAgent:
    """Score marketplace position from buy-box control, rank, visibility, and competition."""

    dimension = "marketplace_position"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        score = (
            score_from_bands(float(snapshot["buy_box_share_pct"]), (72.0, 84.0, 91.0, 96.0))
            + score_from_bands(float(snapshot["organic_rank"]), (38.0, 24.0, 14.0, 6.0), higher_is_better=False)
            + score_from_bands(float(snapshot["share_of_voice_pct"]), (5.0, 8.5, 12.0, 16.0))
            + score_from_bands(float(snapshot["competitor_price_index"]), (1.10, 1.03, 0.99, 0.96), higher_is_better=False)
        ) / 4.0
        score += SIGNAL_MODIFIER.get(str(snapshot["marketplace_signal"]), 0.0)
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("ads_updated_at", "listing_updated_at"),
            volume_components=[
                (float(snapshot["impressions"]), 1800.0),
                (float(snapshot["sessions"]), 220.0),
                (float(snapshot["share_of_voice_pct"]), 14.0),
            ],
            score=score,
        )
        evidence = (
            f"buy_box_share={float(snapshot['buy_box_share_pct']):.2f}; organic_rank={int(snapshot['organic_rank'])}; "
            f"share_of_voice={float(snapshot['share_of_voice_pct']):.2f}; marketplace_signal={snapshot['marketplace_signal']}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
