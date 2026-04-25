"""Dataclasses for metric assessments, state records, transitions, recommendations, and run summaries."""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class StateMetricResult:
    """Single metric assessment produced by a micro agent."""

    dimension: str
    score: float
    label: str
    confidence: float
    evidence: str
    direction: str = "stable"


@dataclass(slots=True)
class EntityStateRecord:
    """Flat entity-day state record for history and current-state outputs."""

    snapshot_date: str
    entity_type: str
    entity_id: str
    entity_name: str
    brand: str
    category: str
    asin: str
    sku: str
    campaign_id: str
    campaign_name: str
    scenario_tag: str
    marketplace_signal: str
    total_sales: float
    spend: float
    total_units: int
    available_to_promise_units: int
    contribution_margin_pct: float
    promotion_type: str
    buy_box_share_pct: float
    roas: float
    acos_pct: float
    ctr_pct: float
    conversion_rate_pct: float
    days_of_cover: float
    weeks_of_cover: float
    content_score: float
    competitor_price_index: float
    discount_pct: float
    promo_units_share_pct: float
    traffic_share_pct: float
    organic_rank: int
    share_of_voice_pct: float
    overall_score: float
    overall_label: str
    overall_direction: str
    confidence_score: float
    guardrail_flags: str = ""
    metric_scores: dict[str, float] = field(default_factory=dict)
    metric_labels: dict[str, str] = field(default_factory=dict)
    metric_confidences: dict[str, float] = field(default_factory=dict)
    metric_directions: dict[str, str] = field(default_factory=dict)
    metric_evidence: dict[str, str] = field(default_factory=dict)

    def to_row(self) -> dict[str, object]:
        """Flatten nested metric dictionaries into a CSV-friendly row."""

        row = {
            "snapshot_date": self.snapshot_date,
            "entity_type": self.entity_type,
            "entity_id": self.entity_id,
            "entity_name": self.entity_name,
            "brand": self.brand,
            "category": self.category,
            "asin": self.asin,
            "sku": self.sku,
            "campaign_id": self.campaign_id,
            "campaign_name": self.campaign_name,
            "scenario_tag": self.scenario_tag,
            "marketplace_signal": self.marketplace_signal,
            "total_sales": round(self.total_sales, 2),
            "spend": round(self.spend, 2),
            "total_units": self.total_units,
            "available_to_promise_units": self.available_to_promise_units,
            "contribution_margin_pct": round(self.contribution_margin_pct, 2),
            "promotion_type": self.promotion_type,
            "buy_box_share_pct": round(self.buy_box_share_pct, 2),
            "roas": round(self.roas, 2),
            "acos_pct": round(self.acos_pct, 2),
            "ctr_pct": round(self.ctr_pct, 2),
            "conversion_rate_pct": round(self.conversion_rate_pct, 2),
            "days_of_cover": round(self.days_of_cover, 2),
            "weeks_of_cover": round(self.weeks_of_cover, 2),
            "content_score": round(self.content_score, 2),
            "competitor_price_index": round(self.competitor_price_index, 2),
            "discount_pct": round(self.discount_pct, 2),
            "promo_units_share_pct": round(self.promo_units_share_pct, 2),
            "traffic_share_pct": round(self.traffic_share_pct, 2),
            "organic_rank": self.organic_rank,
            "share_of_voice_pct": round(self.share_of_voice_pct, 2),
            "overall_score": round(self.overall_score, 2),
            "overall_label": self.overall_label,
            "overall_direction": self.overall_direction,
            "confidence_score": round(self.confidence_score, 2),
            "guardrail_flags": self.guardrail_flags,
        }
        for dimension, score in self.metric_scores.items():
            row[f"{dimension}_score"] = round(score, 2)
            row[f"{dimension}_label"] = self.metric_labels[dimension]
            row[f"{dimension}_confidence"] = round(self.metric_confidences[dimension], 2)
            row[f"{dimension}_direction"] = self.metric_directions[dimension]
            row[f"{dimension}_evidence"] = self.metric_evidence[dimension]
        return row


@dataclass(slots=True)
class StateTransitionRecord:
    """Transition event generated when an entity-day state meaningfully changes."""

    snapshot_date: str
    entity_type: str
    entity_id: str
    entity_name: str
    dimension: str
    prior_label: str
    current_label: str
    prior_score: float
    current_score: float
    score_delta: float
    direction: str
    magnitude: str
    evidence: str

    def to_row(self) -> dict[str, object]:
        """Convert the transition record into a flat CSV row."""

        return {
            "snapshot_date": self.snapshot_date,
            "entity_type": self.entity_type,
            "entity_id": self.entity_id,
            "entity_name": self.entity_name,
            "dimension": self.dimension,
            "prior_label": self.prior_label,
            "current_label": self.current_label,
            "prior_score": round(self.prior_score, 2),
            "current_score": round(self.current_score, 2),
            "score_delta": round(self.score_delta, 2),
            "direction": self.direction,
            "magnitude": self.magnitude,
            "evidence": self.evidence,
        }


@dataclass(slots=True)
class RecommendationRecord:
    """Recommendation payload produced from the latest current state."""

    snapshot_date: str
    entity_type: str
    entity_id: str
    entity_name: str
    action: str
    priority: str
    confidence_score: float
    reason_code: str
    rationale: str
    impacted_dimensions: str
    evidence: str
    overall_label: str

    def to_row(self) -> dict[str, object]:
        """Convert the recommendation into a flat CSV row."""

        return {
            "snapshot_date": self.snapshot_date,
            "entity_type": self.entity_type,
            "entity_id": self.entity_id,
            "entity_name": self.entity_name,
            "action": self.action,
            "priority": self.priority,
            "confidence_score": round(self.confidence_score, 2),
            "reason_code": self.reason_code,
            "rationale": self.rationale,
            "impacted_dimensions": self.impacted_dimensions,
            "evidence": self.evidence,
            "overall_label": self.overall_label,
        }


@dataclass(slots=True)
class ControlTowerRunSummary:
    """Run summary returned by the control-tower orchestrator."""

    input_path: Path
    output_dir: Path
    raw_row_count: int
    snapshot_count: int
    state_record_count: int
    current_state_count: int
    transition_count: int
    recommendation_count: int
