"use client";

import { useMemo, useState } from "react";
import { motion } from "framer-motion";
import type { ActionType, Recommendation } from "@/lib/types";
import { AppShell } from "@/components/Shell";
import { FilterBar, actionOptions } from "@/components/Filters";
import { Badge, Panel, SectionHeader } from "@/components/Primitives";
import { actionTone, metricLabel } from "@/lib/utils";

export function ActionsClient({ recommendations }: { recommendations: Recommendation[] }) {
  const [action, setAction] = useState<ActionType | "ALL">("ALL");
  const [confidence, setConfidence] = useState<"ALL" | "80" | "90">("ALL");

  const filtered = useMemo(
    () => recommendations.filter((rec) => (action === "ALL" || rec.action === action) && (confidence === "ALL" || rec.confidence >= Number(confidence))),
    [recommendations, action, confidence],
  );

  return (
    <AppShell active="Actions">
      <div className="mx-auto max-w-7xl px-4 py-6 md:px-6">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-700">Action Center</p>
            <h1 className="mt-2 text-3xl font-semibold text-slate-950 md:text-5xl">Ranked Business Recommendations</h1>
          </div>
          <div className="flex flex-wrap justify-end gap-3">
            <FilterBar label="action" value={action} options={actionOptions} onChange={setAction} />
            <FilterBar label="confidence" value={confidence} options={["80", "90"] as const} onChange={setConfidence} />
          </div>
        </div>

        <Panel>
          <SectionHeader eyebrow="Policy Output" title="Decision-Grade Actions With Evidence" />
          <div className="grid gap-4 lg:grid-cols-2">
            {filtered.map((rec, index) => (
              <motion.article
                key={rec.id}
                initial={{ opacity: 0, y: 16 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.06 }}
                className="rounded-2xl border border-slate-200 bg-white/90 p-5 shadow-lg shadow-slate-200/60 backdrop-blur transition hover:-translate-y-1 hover:border-cyan-200 hover:shadow-2xl hover:shadow-cyan-100/70"
              >
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <div className="flex flex-wrap gap-2">
                      <Badge className={actionTone[rec.action]}>{rec.action}</Badge>
                      <Badge className={rec.priority === "P0" ? "border-rose-200 bg-rose-50 text-rose-700" : rec.priority === "P1" ? "border-amber-200 bg-amber-50 text-amber-700" : "border-slate-200 bg-slate-50 text-slate-600"}>
                        {rec.priority}
                      </Badge>
                    </div>
                    <h2 className="mt-4 text-xl font-semibold text-slate-950">{rec.entity}</h2>
                  </div>
                  <div className="text-right">
                    <p className="text-xs uppercase tracking-[0.18em] text-slate-500">confidence</p>
                    <p className="mt-1 text-2xl font-semibold text-cyan-700">{rec.confidence}%</p>
                  </div>
                </div>
                <p className="mt-4 text-sm leading-6 text-slate-600">{rec.rationale}</p>
                <div className="mt-4 flex flex-wrap gap-2">
                  {rec.evidenceTags.map((tag) => (
                    <span key={tag} className="rounded-full border border-slate-200 bg-slate-50 px-2.5 py-1 text-xs font-medium text-slate-600">
                      {tag}
                    </span>
                  ))}
                </div>
                <div className="mt-5 grid gap-4 border-t border-slate-200 pt-4 md:grid-cols-2">
                  <div>
                    <p className="text-xs uppercase tracking-[0.18em] text-slate-500">impacted dimensions</p>
                    <p className="mt-2 text-sm text-slate-700">{rec.impactedDimensions.map(metricLabel).join(", ")}</p>
                  </div>
                  <div>
                    <p className="text-xs uppercase tracking-[0.18em] text-slate-500">expected impact</p>
                    <p className="mt-2 text-sm font-semibold text-cyan-700">{rec.expectedImpact}</p>
                  </div>
                </div>
              </motion.article>
            ))}
          </div>
        </Panel>
      </div>
    </AppShell>
  );
}
