"""State-analyst macro agent for scoring entity states and generating transition events."""

from collections import defaultdict

from mini_haiosa.agents.micro.ad_efficiency_agent import AdEfficiencyAgent
from mini_haiosa.agents.micro.common import label_for, score_direction
from mini_haiosa.agents.micro.demand_health_agent import DemandHealthAgent
from mini_haiosa.agents.micro.inventory_health_agent import InventoryHealthAgent
from mini_haiosa.agents.micro.listing_health_agent import ListingHealthAgent
from mini_haiosa.agents.micro.marketplace_position_agent import MarketplacePositionAgent
from mini_haiosa.agents.micro.pricing_margin_health_agent import PricingMarginHealthAgent
from mini_haiosa.agents.micro.promotion_health_agent import PromotionHealthAgent
from mini_haiosa.agents.micro.transition_agent import TransitionAgent
from mini_haiosa.domain.models import EntityStateRecord
from mini_haiosa.state.guardrails import apply_overall_guardrail_caps


class StateAnalystAgent:
    """Score snapshots across the seven state metrics and produce transitions."""

    def __init__(self, history_window_days: int, dimension_weights: dict[str, float]) -> None:
        self.history_window_days = history_window_days
        self.dimension_weights = dimension_weights
        self.metric_agents = {
            "demand_health": DemandHealthAgent(),
            "ad_efficiency": AdEfficiencyAgent(),
            "inventory_health": InventoryHealthAgent(),
            "pricing_margin_health": PricingMarginHealthAgent(),
            "listing_health": ListingHealthAgent(),
            "promotion_health": PromotionHealthAgent(),
            "marketplace_position": MarketplacePositionAgent(),
        }
        self.transition_agent = TransitionAgent()

    def run(self, snapshots: list[dict[str, object]]) -> tuple[list[EntityStateRecord], list]:
        """Score entity snapshots and return state history plus transition events."""

        grouped: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
        for snapshot in snapshots:
            grouped[(str(snapshot["entity_type"]), str(snapshot["entity_id"]))].append(snapshot)

        records: list[EntityStateRecord] = []
        for timeline in grouped.values():
            ordered = sorted(timeline, key=lambda row: row["snapshot_date"])
            prior_record: EntityStateRecord | None = None
            for index, snapshot in enumerate(ordered):
                trailing_rows = ordered[max(0, index - self.history_window_days) : index]
                metric_results = {
                    dimension: agent.assess(snapshot, trailing_rows)
                    for dimension, agent in self.metric_agents.items()
                }
                if prior_record:
                    for dimension, result in metric_results.items():
                        result.direction = score_direction(result.score, prior_record.metric_scores[dimension])

                raw_overall_score = self._weighted_score(metric_results)
                overall_score, guardrail_flags = apply_overall_guardrail_caps(snapshot, metric_results, raw_overall_score)
                overall_direction = score_direction(overall_score, prior_record.overall_score if prior_record else None)
                confidence_score = sum(result.confidence for result in metric_results.values()) / len(metric_results)
                record = EntityStateRecord(
                    snapshot_date=snapshot["snapshot_date"].isoformat(),
                    entity_type=str(snapshot["entity_type"]),
                    entity_id=str(snapshot["entity_id"]),
                    entity_name=str(snapshot["entity_name"]),
                    brand=str(snapshot["brand"]),
                    category=str(snapshot["category"]),
                    asin=str(snapshot["asin"]),
                    sku=str(snapshot["sku"]),
                    campaign_id=str(snapshot["campaign_id"]) if snapshot["entity_type"] == "CAMPAIGN" else "",
                    campaign_name=str(snapshot["campaign_name"]) if snapshot["entity_type"] == "CAMPAIGN" else "",
                    scenario_tag=str(snapshot["scenario_tag"]),
                    marketplace_signal=str(snapshot["marketplace_signal"]),
                    total_sales=float(snapshot["total_sales"]),
                    spend=float(snapshot["spend"]),
                    total_units=int(snapshot["total_units"]),
                    available_to_promise_units=int(snapshot["available_to_promise_units"]),
                    contribution_margin_pct=float(snapshot["contribution_margin_pct"]),
                    promotion_type=str(snapshot["promotion_type"]),
                    buy_box_share_pct=float(snapshot["buy_box_share_pct"]),
                    roas=float(snapshot["roas"]),
                    acos_pct=float(snapshot["acos_pct"]),
                    ctr_pct=float(snapshot["ctr_pct"]),
                    conversion_rate_pct=float(snapshot["conversion_rate_pct"]),
                    days_of_cover=float(snapshot["days_of_cover"]),
                    weeks_of_cover=float(snapshot["weeks_of_cover"]),
                    content_score=float(snapshot["content_score"]),
                    competitor_price_index=float(snapshot["competitor_price_index"]),
                    discount_pct=float(snapshot["discount_pct"]),
                    promo_units_share_pct=float(snapshot["promo_units_share_pct"]),
                    traffic_share_pct=float(snapshot["traffic_share_pct"]),
                    organic_rank=int(snapshot["organic_rank"]),
                    share_of_voice_pct=float(snapshot["share_of_voice_pct"]),
                    overall_score=overall_score,
                    overall_label=label_for(overall_score),
                    overall_direction=overall_direction,
                    confidence_score=confidence_score,
                    guardrail_flags=",".join(guardrail_flags),
                    metric_scores={key: value.score for key, value in metric_results.items()},
                    metric_labels={key: value.label for key, value in metric_results.items()},
                    metric_confidences={key: value.confidence for key, value in metric_results.items()},
                    metric_directions={key: value.direction for key, value in metric_results.items()},
                    metric_evidence={key: value.evidence for key, value in metric_results.items()},
                )
                records.append(record)
                prior_record = record

        transitions = self.transition_agent.detect(records)
        return records, transitions

    def _weighted_score(self, metric_results: dict[str, object]) -> float:
        """Compute the weighted overall state score."""

        weighted_total = sum(metric_results[dimension].score * self.dimension_weights[dimension] for dimension in metric_results)
        weight_total = sum(self.dimension_weights[dimension] for dimension in metric_results)
        return weighted_total / max(weight_total, 1.0)
