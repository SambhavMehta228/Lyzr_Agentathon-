"use client";

import { motion } from "framer-motion";
import { Cpu, Database, Radio, Sparkles } from "lucide-react";
import type { AgentRun } from "@/lib/types";
import { Badge, Panel, SectionHeader } from "@/components/Primitives";

export function OrchestrationPanel({ agents }: { agents: AgentRun[] }) {
  const macro = agents.filter((agent) => agent.kind === "macro");
  const micro = agents.filter((agent) => agent.kind === "micro");

  return (
    <Panel>
      <SectionHeader eyebrow="Agent Fabric" title="Signals Become Memory, State, and Action" />
      <div className="grid gap-5 xl:grid-cols-[1.25fr_0.75fr]">
        <div className="relative min-h-[360px] overflow-hidden rounded-2xl border border-slate-200 bg-gradient-to-br from-white via-slate-50 to-cyan-50/60 p-4 shadow-inner shadow-cyan-100/50">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_50%,rgba(6,182,212,0.13),transparent_28rem)]" />
          <div className="relative z-10 grid h-full grid-cols-1 items-center gap-4 md:grid-cols-4">
            {["Raw Signals", "Orchestration", "State Registry", "Decision Actions"].map((stage, stageIndex) => (
              <div key={stage} className="relative">
                <motion.div
                  initial={{ opacity: 0, y: 14 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: stageIndex * 0.12 }}
                  className="rounded-2xl border border-cyan-100 bg-white/90 p-4 shadow-xl shadow-slate-200/70 backdrop-blur"
                >
                  <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-2xl border border-cyan-200 bg-cyan-50 text-cyan-700 shadow-md shadow-cyan-200/60">
                    {stageIndex === 0 ? <Radio size={18} /> : stageIndex === 1 ? <Cpu size={18} /> : stageIndex === 2 ? <Database size={18} /> : <Sparkles size={18} />}
                  </div>
                  <p className="text-sm font-semibold text-slate-950">{stage}</p>
                  <p className="mt-2 text-xs leading-5 text-slate-500">
                    {stageIndex === 0 && "Ads, rank, price, stock, content, competitor pressure."}
                    {stageIndex === 1 && "Macro agents dispatch micro specialists with policy memory."}
                    {stageIndex === 2 && "Seven-dimension health signatures refresh entity state."}
                    {stageIndex === 3 && "Ranked business actions with evidence and confidence."}
                  </p>
                </motion.div>
                {stageIndex < 3 && (
                  <motion.div
                    className="absolute -right-5 top-1/2 hidden h-px w-10 bg-cyan-400/60 md:block"
                    animate={{ opacity: [0.2, 1, 0.2] }}
                    transition={{ repeat: Infinity, duration: 2, delay: stageIndex * 0.3 }}
                  />
                )}
              </div>
            ))}
          </div>
          {Array.from({ length: 18 }).map((_, index) => (
            <motion.span
              key={index}
              className="absolute h-1.5 w-1.5 rounded-full bg-cyan-500 shadow-[0_0_18px_rgba(6,182,212,0.65)]"
              style={{ top: `${18 + (index % 6) * 12}%`, left: `${8 + (index % 3) * 8}%` }}
              animate={{ x: [0, 760], opacity: [0, 1, 0] }}
              transition={{ repeat: Infinity, duration: 4 + (index % 5), delay: index * 0.17 }}
            />
          ))}
        </div>
        <div className="space-y-3">
          {macro.map((agent, index) => (
            <motion.div
              key={agent.id}
              initial={{ opacity: 0, x: 16 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.1 + index * 0.06 }}
              className="flex items-center justify-between rounded-2xl border border-slate-200 bg-white/80 p-3 shadow-sm"
            >
              <div>
                <p className="text-sm font-semibold text-slate-950">{agent.name}</p>
                <p className="mt-1 text-xs text-slate-500">{agent.memoryWrites} memory writes</p>
              </div>
              <Badge className={agent.status === "running" ? "border-cyan-200 bg-cyan-50 text-cyan-700" : agent.status === "queued" ? "border-slate-200 bg-slate-50 text-slate-500" : "border-teal-200 bg-teal-50 text-teal-700"}>
                {agent.status}
              </Badge>
            </motion.div>
          ))}
        </div>
      </div>
      <div className="mt-5 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
        {micro.map((agent) => (
          <div key={agent.id} className="rounded-2xl border border-slate-200 bg-white/80 p-3 shadow-sm">
            <div className="flex items-center justify-between gap-3">
              <p className="text-sm text-slate-700">{agent.name}</p>
              <span className="h-2 w-2 rounded-full bg-cyan-500 shadow-[0_0_14px_rgba(6,182,212,0.65)]" />
            </div>
            <div className="mt-3 h-1.5 rounded-full bg-slate-200">
              <div className="h-full rounded-full bg-cyan-500" style={{ width: `${agent.confidence || 22}%` }} />
            </div>
          </div>
        ))}
      </div>
    </Panel>
  );
}
