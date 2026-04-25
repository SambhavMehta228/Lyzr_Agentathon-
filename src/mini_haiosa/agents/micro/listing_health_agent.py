"""Listing-health micro agent for scoring content quality, suppression, freshness, and social proof."""

from mini_haiosa.agents.micro.common import metric_result, score_from_bands
from mini_haiosa.agents.micro.confidence import confidence_for


class ListingHealthAgent:
    """Score listing readiness using content quality, freshness, suppression, and ratings."""

    dimension = "listing_health"

    def assess(self, snapshot: dict[str, object], trailing_rows: list[dict[str, object]]):
        content_value = float(snapshot["content_score"])
        freshness_value = float(snapshot["content_freshness_days"])
        rating_value = float(snapshot["rating"])
        suppression_flag = int(snapshot["suppression_flag"])
        content_score = score_from_bands(content_value, (60.0, 72.0, 84.0, 92.0))
        suppression_score = 1.0 if suppression_flag else 5.0
        freshness_score = score_from_bands(freshness_value, (18.0, 12.0, 7.0, 3.0), higher_is_better=False)
        rating_score = score_from_bands(rating_value, (3.8, 4.1, 4.3, 4.6))
        score = (
            (content_score * 0.55)
            + (suppression_score * 0.20)
            + (freshness_score * 0.15)
            + (rating_score * 0.10)
        )
        if suppression_flag == 1:
            score = min(score, 1.4)
        elif content_value < 60.0:
            score = min(score, 1.9)
        elif content_value < 72.0:
            score = min(score, 2.4)
        elif freshness_value > 12.0:
            score = min(score, 2.9)
        confidence = confidence_for(
            snapshot,
            timestamp_fields=("listing_updated_at",),
            volume_components=[
                (float(snapshot["review_count"]), 90.0),
                (float(snapshot["image_count"]), 6.0),
                (float(snapshot["page_views"]), 320.0),
            ],
            score=score,
        )
        evidence = (
            f"content_score={content_value:.2f}; suppression_flag={suppression_flag}; "
            f"rating={rating_value:.1f}; freshness_days={int(snapshot['content_freshness_days'])}"
        )
        return metric_result(self.dimension, score, confidence, evidence)
