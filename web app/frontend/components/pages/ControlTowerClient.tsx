"use client";

import { useMemo, useState } from "react";
import { motion } from "framer-motion";
import type { AgentRun, EntityState, EntityType, Severity } from "@/lib/types";
import { AppShell } from "@/components/Shell";
import { FilterBar, entityTypeOptions, severityOptions } from "@/components/Filters";
import { OrchestrationPanel } from "@/components/Orchestration";
import { Panel, SectionHeader, StatTile } from "@/components/Primitives";
import { StateCard } from "@/components/StateCard";

export function ControlTowerClient({ entities, agents, summary }: { entities: EntityState[]; agents: AgentRun[]; summary: Record<string, number> }) {
  const [mode, setMode] = useState<"Guided Demo" | "Explore">("Guided Demo");
  const [entityType, setEntityType] = useState<EntityType | "ALL">("ALL");
  const [severity, setSeverity] = useState<Severity | "ALL">("ALL");

  const filtered = useMemo(
    () => entities.filter((entity) => (entityType === "ALL" || entity.type === entityType) && (severity === "ALL" || entity.state === severity)),
    [entities, entityType, severity],
  );

  return (
    <AppShell active="Control">
      <div className="mx-auto max-w-7xl px-4 py-6 md:px-6">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-700">Control Tower</p>
            <h1 className="mt-2 text-3xl font-semibold text-slate-950 md:text-5xl">Live Amazon State Registry</h1>
          </div>
          <div className="flex rounded-full border border-slate-200 bg-white/80 p-1 shadow-md shadow-slate-200/70 backdrop-blur">
            {(["Guided Demo", "Explore"] as const).map((item) => (
              <button
                key={item}
                onClick={() => setMode(item)}
                className={`h-10 rounded-full px-4 text-sm font-semibold transition ${mode === item ? "bg-cyan-500 text-white shadow-md shadow-cyan-200/70" : "text-slate-500 hover:text-slate-900"}`}
              >
                {item}
              </button>
            ))}
          </div>
        </div>

        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-6">
          <StatTile label="raw signals" value={summary.rawSignals.toLocaleString()} />
          <StatTile label="memory writes" value={summary.memoryWrites} />
          <StatTile label="active entities" value={summary.activeEntities} />
          <StatTile label="critical alerts" value={summary.criticalAlerts} accent="red" />
          <StatTile label="recommendations" value={summary.recommendations} accent="amber" />
          <StatTile label="avg confidence" value={`${summary.avgConfidence}%`} />
        </div>

        {mode === "Guided Demo" && (
          <motion.div initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} className="my-6 grid gap-3 md:grid-cols-4">
            {["signals enter", "agents write memory", "state transitions", "actions ranked"].map((step, index) => (
              <Panel key={step} className="p-4">
                <p className="text-xs text-slate-500">0{index + 1}</p>
                <p className="mt-2 text-sm font-semibold uppercase tracking-[0.14em] text-cyan-700">{step}</p>
                <div className="mt-4 h-1 rounded-full bg-slate-200">
                  <motion.div className="h-full rounded-full bg-cyan-500" initial={{ width: 0 }} animate={{ width: "100%" }} transition={{ duration: 1.4, delay: index * 0.22 }} />
                </div>
              </Panel>
            ))}
          </motion.div>
        )}

        <div className="mt-6">
          <OrchestrationPanel agents={agents} />
        </div>

        <div className="mt-6">
          <Panel>
            <SectionHeader
              eyebrow="State Registry"
              title="Entities Tracked Across Seven Health Dimensions"
              right={
                mode === "Explore" ? (
                  <div className="hidden flex-wrap justify-end gap-3 lg:flex">
                    <FilterBar label="type" value={entityType} options={entityTypeOptions} onChange={setEntityType} />
                    <FilterBar label="severity" value={severity} options={severityOptions} onChange={setSeverity} />
                  </div>
                ) : null
              }
            />
            {mode === "Explore" && (
              <div className="mb-5 flex flex-wrap gap-3 lg:hidden">
                <FilterBar label="type" value={entityType} options={entityTypeOptions} onChange={setEntityType} />
                <FilterBar label="severity" value={severity} options={severityOptions} onChange={setSeverity} />
              </div>
            )}
            <div className="grid gap-4 lg:grid-cols-2 xl:grid-cols-3">
              {filtered.map((entity, index) => (
                <div key={entity.id} >
                  <StateCard entity={entity} />
                </div>
              ))}
            </div>
          </Panel>
        </div>
      </div>
    </AppShell>
  );
}
