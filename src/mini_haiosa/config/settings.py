"""Configuration models for Mini HAIOSA pipeline paths, dimensions, and scoring weights."""

from dataclasses import dataclass, field
from pathlib import Path


DEFAULT_DIMENSIONS = (
    "demand_health",
    "ad_efficiency",
    "inventory_health",
    "pricing_margin_health",
    "listing_health",
    "promotion_health",
    "marketplace_position",
)


@dataclass(frozen=True)
class PipelineSettings:
    """Runtime configuration for the local Mini HAIOSA workflow."""

    input_path: Path = Path("/Users/cashify/Desktop/Lyzr Agent/data/raw/amazon_input_source_28d_15120.csv")
    output_dir: Path = Path("/Users/cashify/Desktop/Lyzr Agent/data/processed")
    history_window_days: int = 7
    entity_types: tuple[str, ...] = ("ASIN", "SKU", "CAMPAIGN")
    dimensions: tuple[str, ...] = DEFAULT_DIMENSIONS
    dimension_weights: dict[str, float] = field(
        default_factory=lambda: {
            "demand_health": 1.15,
            "ad_efficiency": 1.10,
            "inventory_health": 1.20,
            "pricing_margin_health": 1.15,
            "listing_health": 1.00,
            "promotion_health": 0.90,
            "marketplace_position": 1.10,
        }
    )
