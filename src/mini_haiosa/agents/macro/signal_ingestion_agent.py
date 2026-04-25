"""Signal-ingestion macro agent for reading the canonical CSV source into typed rows."""

from pathlib import Path

from mini_haiosa.ingestion.csv_loader import load_signal_rows


class SignalIngestionAgent:
    """Load raw signals from the canonical input source."""

    def run(self, input_path: Path) -> list[dict[str, object]]:
        """Read and return the typed raw signal rows."""

        return load_signal_rows(input_path)
