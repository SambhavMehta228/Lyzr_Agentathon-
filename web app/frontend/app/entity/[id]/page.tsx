import { notFound } from "next/navigation";
import { AppShell } from "@/components/Shell";
import { Badge, Panel, SectionHeader, StatTile } from "@/components/Primitives";
import { MetricSignature } from "@/components/MetricSignature";
import { getDashboardData } from "@/lib/adapter";
import { actionTone, directionTone, severityTone } from "@/lib/utils";

export const dynamic = "force-dynamic";

export default async function EntityPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const data = await getDashboardData();
  const entity = data.entities.find((item) => item.id === id);
  if (!entity) notFound();

  const recs = data.recommendations.filter((rec) => rec.entityId === entity.id);
  const events = data.transitions.filter((transition) => transition.entityId === entity.id);

  return (
    <AppShell>
      <div className="mx-auto max-w-7xl px-4 py-6 md:px-6">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-700">{entity.type} entity</p>
            <h1 className="mt-2 text-3xl font-semibold text-slate-950 md:text-5xl">{entity.name}</h1>
          </div>
          <div className="flex gap-2">
            <Badge className={severityTone[entity.state]}>{entity.state}</Badge>
            <Badge className={actionTone[entity.latestRecommendation]}>{entity.latestRecommendation}</Badge>
          </div>
        </div>

        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <StatTile label="confidence" value={`${entity.confidence}%`} />
          <StatTile label="direction" value={entity.direction} accent={entity.direction === "deteriorating" ? "amber" : "cyan"} />
          <StatTile label="signals" value={entity.signalCount.toLocaleString()} />
          <StatTile label="revenue at risk" value={`$${(entity.revenueAtRisk / 1000).toFixed(1)}k`} accent={entity.state === "critical" ? "red" : "white"} />
        </div>

        <div className="mt-5 grid gap-5 lg:grid-cols-[0.9fr_1.1fr]">
          <Panel>
            <SectionHeader eyebrow="State Signature" title="Seven-Dimension Health" />
            <MetricSignature entity={entity} />
            <p className={`mt-5 text-sm font-semibold capitalize ${directionTone[entity.direction]}`}>{entity.direction} memory direction</p>
          </Panel>
          <Panel>
            <SectionHeader eyebrow="Action Memory" title="Recommendations and Transitions" />
            <div className="space-y-3">
              {recs.map((rec) => (
                <div key={rec.id} className="rounded-2xl border border-slate-200 bg-white/80 p-4 shadow-sm">
                  <Badge className={actionTone[rec.action]}>{rec.action}</Badge>
                  <p className="mt-3 text-sm leading-6 text-slate-600">{rec.rationale}</p>
                  <p className="mt-3 text-sm font-semibold text-cyan-700">{rec.expectedImpact}</p>
                </div>
              ))}
              {events.map((event) => (
                <div key={event.id} className="rounded-2xl border border-slate-200 bg-slate-50 p-4">
                  <p className="text-xs text-slate-500">{event.date}</p>
                  <p className="mt-2 text-sm text-slate-700">{event.whyChanged}</p>
                </div>
              ))}
            </div>
          </Panel>
        </div>
      </div>
    </AppShell>
  );
}
