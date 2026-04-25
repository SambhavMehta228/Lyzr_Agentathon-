"""State-builder macro agent for aggregating raw slice signals into entity-day snapshots."""

from mini_haiosa.state.aggregation import aggregate_entity_snapshots


class StateBuilderAgent:
    """Aggregate raw input rows into entity-level daily snapshots."""

    def run(self, rows: list[dict[str, object]], entity_types: tuple[str, ...]) -> list[dict[str, object]]:
        """Build snapshots for each supported entity type."""

        snapshots: list[dict[str, object]] = []
        for entity_type in entity_types:
            snapshots.extend(aggregate_entity_snapshots(rows, entity_type))
        return snapshots
