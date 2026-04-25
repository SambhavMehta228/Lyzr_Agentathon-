"""File-based output repository for writing processed Mini HAIOSA artifacts."""

import csv
import json
from pathlib import Path

from mini_haiosa.domain.models import (
    EntityStateRecord,
    RecommendationRecord,
    StateTransitionRecord,
)


class OutputRepository:
    """Persist processed artifacts to local CSV and JSON files."""

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write_state_history(self, records: list[EntityStateRecord]) -> Path:
        """Write the full entity-day state history."""

        path = self.output_dir / "state_history.csv"
        self._write_rows(path, [record.to_row() for record in records])
        return path

    def write_current_state(self, records: list[EntityStateRecord]) -> Path:
        """Write the latest current-state slice."""

        path = self.output_dir / "current_state.csv"
        self._write_rows(path, [record.to_row() for record in records])
        return path

    def write_transitions(self, records: list[StateTransitionRecord]) -> Path:
        """Write transition events."""

        path = self.output_dir / "state_transitions.csv"
        self._write_rows(path, [record.to_row() for record in records])
        return path

    def write_recommendations(self, records: list[RecommendationRecord]) -> Path:
        """Write final current recommendations."""

        path = self.output_dir / "recommendations.csv"
        self._write_rows(path, [record.to_row() for record in records])
        return path

    def write_summary(self, summary: dict[str, object]) -> Path:
        """Write the executive summary JSON artifact."""

        path = self.output_dir / "executive_summary.json"
        path.write_text(json.dumps(summary, indent=2))
        return path

    def write_manifest(self, manifest: dict[str, object]) -> Path:
        """Write the final run manifest."""

        path = self.output_dir / "run_manifest.json"
        path.write_text(json.dumps(manifest, indent=2))
        return path

    def write_dashboard_payload(self, payload: dict[str, object]) -> Path:
        """Write the frontend-ready dashboard payload."""

        path = self.output_dir / "dashboard_payload.json"
        path.write_text(json.dumps(payload, indent=2))
        return path

    def _write_rows(self, path: Path, rows: list[dict[str, object]]) -> None:
        """Write a list of flat rows to CSV."""

        if not rows:
            path.write_text("")
            return
        with path.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
