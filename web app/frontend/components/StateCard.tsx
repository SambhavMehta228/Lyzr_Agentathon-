import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import type { EntityState } from "@/lib/types";
import { actionTone, directionTone, severityTone } from "@/lib/utils";
import { Badge, Panel } from "@/components/Primitives";
import { MetricSignature } from "@/components/MetricSignature";

export function StateCard({ entity }: { entity: EntityState }) {
  return (
    <Panel className="group p-4 transition hover:-translate-y-1 hover:border-cyan-200 hover:bg-white hover:shadow-2xl hover:shadow-cyan-100/70">
      <div className="relative z-10">
        <div className="flex items-start justify-between gap-3">
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <Badge className="border-slate-200 bg-slate-50 text-slate-600">{entity.type}</Badge>
              <Badge className={severityTone[entity.state]}>{entity.state}</Badge>
            </div>
            <h3 className="mt-3 text-lg font-semibold text-slate-950">{entity.name}</h3>
          </div>
          <Link href={`/entity/${entity.id}`} className="rounded-full border border-slate-200 bg-white p-2 text-slate-500 shadow-sm transition group-hover:border-cyan-300 group-hover:text-cyan-700 group-hover:shadow-md">
            <ArrowUpRight size={16} />
          </Link>
        </div>
        <div className="mt-4 grid grid-cols-3 gap-2">
          <div>
            <p className="text-xs text-slate-500">Confidence</p>
            <p className="text-xl font-semibold text-cyan-700">{entity.confidence}%</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Direction</p>
            <p className={`text-sm font-semibold capitalize ${directionTone[entity.direction]}`}>{entity.direction}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Signals</p>
            <p className="text-sm font-semibold text-slate-800">{entity.signalCount.toLocaleString()}</p>
          </div>
        </div>
        <div className="my-4 border-t border-slate-200" />
        <MetricSignature entity={entity} />
        <div className="mt-4 flex items-center justify-between gap-3 border-t border-slate-200 pt-4">
          <span className="text-xs uppercase tracking-[0.16em] text-slate-500">latest recommendation</span>
          <Badge className={actionTone[entity.latestRecommendation]}>{entity.latestRecommendation}</Badge>
        </div>
      </div>
    </Panel>
  );
}
