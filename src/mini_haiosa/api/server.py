"""HTTP server exposing input-run and output-dashboard endpoints for Mini HAIOSA."""

import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from mini_haiosa.agents.macro.control_tower_agent import ControlTowerAgent
from mini_haiosa.config.settings import PipelineSettings


class MiniHaiosaApiHandler(BaseHTTPRequestHandler):
    """Serve workflow execution and dashboard payload responses."""

    def _json_response(self, payload: object, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status.value)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        """Handle dashboard and health reads."""

        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path == "/health":
            self._json_response({"status": "ok"})
            return

        if parsed.path == "/api/output/dashboard":
            output_dir = Path(_first_value(query, "output_dir") or str(PipelineSettings().output_dir))
            payload_path = output_dir / "dashboard_payload.json"
            if not payload_path.exists():
                self._json_response(
                    {"error": "dashboard_payload_not_found", "hint": "Run POST /api/input/run first."},
                    status=HTTPStatus.NOT_FOUND,
                )
                return
            payload = json.loads(payload_path.read_text())
            self._json_response(_apply_dashboard_filters(payload, query))
            return

        self._json_response({"error": "endpoint_not_found"}, status=HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        """Handle workflow execution requests."""

        parsed = urlparse(self.path)
        if parsed.path != "/api/input/run":
            self._json_response({"error": "endpoint_not_found"}, status=HTTPStatus.NOT_FOUND)
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        request_payload = json.loads(self.rfile.read(content_length).decode("utf-8") or "{}") if content_length else {}
        settings = PipelineSettings(
            input_path=Path(request_payload.get("input_path", str(PipelineSettings().input_path))),
            output_dir=Path(request_payload.get("output_dir", str(PipelineSettings().output_dir))),
        )
        summary = ControlTowerAgent(settings).run()
        manifest = json.loads((settings.output_dir / "run_manifest.json").read_text())
        dashboard = json.loads((settings.output_dir / "dashboard_payload.json").read_text())
        self._json_response(
            {
                "status": "completed",
                "message": "Mini HAIOSA workflow completed successfully.",
                "run_summary": {
                    "input_path": str(summary.input_path),
                    "output_dir": str(summary.output_dir),
                    "raw_row_count": summary.raw_row_count,
                    "snapshot_count": summary.snapshot_count,
                    "state_record_count": summary.state_record_count,
                    "current_state_count": summary.current_state_count,
                    "transition_count": summary.transition_count,
                    "recommendation_count": summary.recommendation_count,
                },
                "artifacts": manifest["artifacts"],
                "latest_snapshot_date": dashboard["metadata"]["latest_snapshot_date"],
            },
            status=HTTPStatus.CREATED,
        )

    def log_message(self, format: str, *args: object) -> None:
        """Suppress default request logs to keep output clean."""

        return


def _apply_dashboard_filters(payload: dict[str, object], query: dict[str, list[str]]) -> dict[str, object]:
    """Apply optional entity-type, scenario, and limit filters to the dashboard payload."""

    entity_type = (_first_value(query, "entity_type") or "").lower()
    scenario_tag = _first_value(query, "scenario_tag")
    action = _first_value(query, "action")
    overall_label = _first_value(query, "overall_label")
    limit_value = _first_value(query, "limit")
    limit = int(limit_value) if limit_value else None

    filtered = dict(payload)
    metadata = dict(payload["metadata"])
    tables = dict(payload["tables"])
    current_entities = dict(payload["tables"]["current_entities"])

    if entity_type and entity_type in current_entities:
        current_entities = {entity_type: current_entities[entity_type]}

    def include_entity(row: dict[str, object]) -> bool:
        """Return whether an entity card passes the requested filters."""

        if scenario_tag and row["scenario_tag"] != scenario_tag:
            return False
        if overall_label and row["overall"]["label"] != overall_label:
            return False
        if action:
            latest_recommendation = row.get("latest_recommendation")
            if latest_recommendation is None or latest_recommendation["action"] != action:
                return False
        return True

    current_entities = {
        key: [row for row in rows if include_entity(row)]
        for key, rows in current_entities.items()
    }
    selected_entity_keys = {
        (entity_key.upper(), row["entity_id"])
        for entity_key, rows in current_entities.items()
        for row in rows
    }

    tables["recommendations"] = [
        row
        for row in tables["recommendations"]
        if (row["entity_type"], row["entity_id"]) in selected_entity_keys
        and (not action or row["action"] == action)
        and (not overall_label or row["overall_label"] == overall_label)
    ]
    tables["recent_transitions"] = [
        row
        for row in tables["recent_transitions"]
        if (row["entity_type"], row["entity_id"]) in selected_entity_keys
    ]

    if limit is not None:
        current_entities = {key: rows[:limit] for key, rows in current_entities.items()}
        tables["recommendations"] = tables["recommendations"][:limit]
        tables["recent_transitions"] = tables["recent_transitions"][:limit]

    tables["current_entities"] = current_entities
    metadata["applied_filters"] = {
        "entity_type": entity_type or "all",
        "scenario_tag": scenario_tag or "all",
        "action": action or "all",
        "overall_label": overall_label or "all",
        "limit": limit,
    }
    filtered["metadata"] = metadata
    filtered["tables"] = tables
    return filtered


def _first_value(query: dict[str, list[str]], key: str) -> str | None:
    """Read the first query-parameter value."""

    values = query.get(key, [])
    return values[0] if values else None


def parse_args() -> argparse.Namespace:
    """Parse CLI args for the local API server."""

    parser = argparse.ArgumentParser(description="Run the Mini HAIOSA API server.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8090)
    return parser.parse_args()


def main() -> None:
    """Run the API server."""

    args = parse_args()
    server = ThreadingHTTPServer((args.host, args.port), MiniHaiosaApiHandler)
    print(f"Mini HAIOSA API running on http://{args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
