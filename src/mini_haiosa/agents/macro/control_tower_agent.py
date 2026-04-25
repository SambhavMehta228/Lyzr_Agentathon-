"""Control-tower macro agent for orchestrating the end-to-end Mini HAIOSA workflow."""

from mini_haiosa.agents.macro.executive_summary_agent import ExecutiveSummaryAgent
from mini_haiosa.agents.macro.recommendation_agent import RecommendationAgent
from mini_haiosa.agents.macro.signal_ingestion_agent import SignalIngestionAgent
from mini_haiosa.agents.macro.state_analyst_agent import StateAnalystAgent
from mini_haiosa.agents.macro.state_builder_agent import StateBuilderAgent
from mini_haiosa.config.settings import PipelineSettings
from mini_haiosa.domain.models import ControlTowerRunSummary
from mini_haiosa.logging.logger import build_logger
from mini_haiosa.presentation.dashboard_payload_builder import DashboardPayloadBuilder
from mini_haiosa.storage.output_repository import OutputRepository


class ControlTowerAgent:
    """Coordinate ingestion, state building, scoring, recommendationing, and output persistence."""

    def __init__(self, settings: PipelineSettings | None = None) -> None:
        self.settings = settings or PipelineSettings()
        self.logger = build_logger("mini_haiosa.control_tower")
        self.signal_ingestion_agent = SignalIngestionAgent()
        self.state_builder_agent = StateBuilderAgent()
        self.state_analyst_agent = StateAnalystAgent(
            history_window_days=self.settings.history_window_days,
            dimension_weights=self.settings.dimension_weights,
        )
        self.recommendation_agent = RecommendationAgent()
        self.executive_summary_agent = ExecutiveSummaryAgent()
        self.dashboard_payload_builder = DashboardPayloadBuilder()
        self.output_repository = OutputRepository(self.settings.output_dir)

    def run(self) -> ControlTowerRunSummary:
        """Execute the complete local workflow and persist all core artifacts."""

        self.logger.info("stage=ingestion status=START input=%s", self.settings.input_path)
        raw_rows = self.signal_ingestion_agent.run(self.settings.input_path)
        self.logger.info("stage=ingestion status=DONE rows=%s", len(raw_rows))

        self.logger.info("stage=state_builder status=START entity_types=%s", ",".join(self.settings.entity_types))
        snapshots = self.state_builder_agent.run(raw_rows, self.settings.entity_types)
        self.logger.info("stage=state_builder status=DONE snapshots=%s", len(snapshots))

        self.logger.info("stage=state_analysis status=START")
        state_history, transitions = self.state_analyst_agent.run(snapshots)
        self.logger.info(
            "stage=state_analysis status=DONE state_records=%s transitions=%s",
            len(state_history),
            len(transitions),
        )

        latest_date = max(record.snapshot_date for record in state_history)
        current_state = [record for record in state_history if record.snapshot_date == latest_date]

        self.logger.info("stage=recommendations status=START latest_date=%s", latest_date)
        recommendations = self.recommendation_agent.run(state_history)
        self.logger.info("stage=recommendations status=DONE recommendations=%s", len(recommendations))

        self.logger.info("stage=summary status=START")
        summary_payload = self.executive_summary_agent.run(current_state, recommendations, transitions)
        self.logger.info("stage=summary status=DONE")

        self.logger.info("stage=dashboard_payload status=START")
        dashboard_payload = self.dashboard_payload_builder.build(
            run_summary=ControlTowerRunSummary(
                input_path=self.settings.input_path,
                output_dir=self.settings.output_dir,
                raw_row_count=len(raw_rows),
                snapshot_count=len(snapshots),
                state_record_count=len(state_history),
                current_state_count=len(current_state),
                transition_count=len(transitions),
                recommendation_count=len(recommendations),
            ),
            current_state=current_state,
            state_history=state_history,
            recommendations=recommendations,
            transitions=transitions,
            executive_summary=summary_payload,
        )
        self.logger.info("stage=dashboard_payload status=DONE")

        history_path = self.output_repository.write_state_history(state_history)
        current_path = self.output_repository.write_current_state(current_state)
        transition_path = self.output_repository.write_transitions(transitions)
        recommendation_path = self.output_repository.write_recommendations(recommendations)
        summary_path = self.output_repository.write_summary(summary_payload)
        dashboard_path = self.output_repository.write_dashboard_payload(dashboard_payload)
        manifest_target = self.settings.output_dir / "run_manifest.json"
        manifest_path = self.output_repository.write_manifest(
            {
                "input_path": str(self.settings.input_path),
                "output_dir": str(self.settings.output_dir),
                "row_counts": {
                    "raw_rows": len(raw_rows),
                    "snapshots": len(snapshots),
                    "state_history": len(state_history),
                    "current_state": len(current_state),
                    "transitions": len(transitions),
                    "recommendations": len(recommendations),
                },
                "artifacts": {
                    "state_history": str(history_path),
                    "current_state": str(current_path),
                    "transitions": str(transition_path),
                    "recommendations": str(recommendation_path),
                    "executive_summary": str(summary_path),
                    "dashboard_payload": str(dashboard_path),
                    "run_manifest": str(manifest_target),
                },
            }
        )

        self.logger.info("stage=outputs status=DONE manifest=%s", manifest_path)
        return ControlTowerRunSummary(
            input_path=self.settings.input_path,
            output_dir=self.settings.output_dir,
            raw_row_count=len(raw_rows),
            snapshot_count=len(snapshots),
            state_record_count=len(state_history),
            current_state_count=len(current_state),
            transition_count=len(transitions),
            recommendation_count=len(recommendations),
        )
