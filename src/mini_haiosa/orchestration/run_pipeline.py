"""CLI entrypoint for running the complete Mini HAIOSA control-tower workflow."""

import argparse
from pathlib import Path

from mini_haiosa.agents.macro.control_tower_agent import ControlTowerAgent
from mini_haiosa.config.settings import PipelineSettings


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for the local workflow runner."""

    parser = argparse.ArgumentParser(description="Run the Mini HAIOSA workflow.")
    parser.add_argument("--input-path", type=Path, default=PipelineSettings().input_path)
    parser.add_argument("--output-dir", type=Path, default=PipelineSettings().output_dir)
    return parser.parse_args()


def main() -> None:
    """Run the workflow with CLI-provided settings."""

    args = parse_args()
    settings = PipelineSettings(input_path=args.input_path, output_dir=args.output_dir)
    summary = ControlTowerAgent(settings).run()
    print(
        "workflow_complete "
        f"raw_rows={summary.raw_row_count} "
        f"snapshots={summary.snapshot_count} "
        f"state_records={summary.state_record_count} "
        f"current_state={summary.current_state_count} "
        f"transitions={summary.transition_count} "
        f"recommendations={summary.recommendation_count}"
    )


if __name__ == "__main__":
    main()
