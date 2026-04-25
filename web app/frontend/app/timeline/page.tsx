import { AppShell } from "@/components/Shell";
import { HealthLineChart, TransitionRibbon } from "@/components/Charts";
import { Badge, Panel, SectionHeader } from "@/components/Primitives";
import { getDashboardData } from "@/lib/adapter";
import { directionTone, metricLabel, severityTone } from "@/lib/utils";

export const dynamic = "force-dynamic";

export default async function TimelinePage() {
  const data = await getDashboardData();
  const { entities, history, transitions } = data;

  return (
    <AppShell active="Timeline">
      <div className="mx-auto max-w-7xl px-4 py-6 md:px-6">
        <div className="mb-6">
          <p className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-700">Historical Memory</p>
          <h1 className="mt-2 text-3xl font-semibold text-slate-950 md:text-5xl">14-Day State Transition Memory</h1>
        </div>

        <div className="grid gap-5 lg:grid-cols-[1.35fr_0.65fr]">
          <Panel>
            <SectionHeader eyebrow="Metric Changes" title="Health Dimensions Over Time" />
            <HealthLineChart data={history} />
            <div className="mt-4 flex flex-wrap gap-3 text-xs font-semibold text-slate-500">
              <span className="text-cyan-600">demand</span>
              <span className="text-amber-600">ads</span>
              <span className="text-teal-600">inventory</span>
              <span className="text-rose-600">listing</span>
            </div>
          </Panel>
          <Panel>
            <SectionHeader eyebrow="Transition Ribbon" title="Improving vs Deteriorating" />
            <TransitionRibbon data={history} />
          </Panel>
        </div>

        <div className="mt-5 grid gap-5 lg:grid-cols-[0.8fr_1.2fr]">
          <Panel>
            <SectionHeader eyebrow="Memory Index" title="Entity State Drift" />
            <div className="space-y-3">
              {entities.slice(0, 12).map((entity) => (
                <div key={entity.id} className="rounded-2xl border border-slate-200 bg-white/80 p-4 shadow-sm">
                  <div className="flex items-center justify-between gap-3">
                    <div>
                      <p className="font-semibold text-slate-950">{entity.name}</p>
                      <p className="mt-1 text-xs text-slate-500">{entity.type} memory lane</p>
                    </div>
                    <Badge className={severityTone[entity.state]}>{entity.state}</Badge>
                  </div>
                  <div className="mt-4 h-2 rounded-full bg-slate-200">
                    <div className="h-full rounded-full bg-cyan-500" style={{ width: `${entity.confidence}%` }} />
                  </div>
                  <p className={`mt-2 text-xs font-semibold capitalize ${directionTone[entity.direction]}`}>{entity.direction}</p>
                </div>
              ))}
            </div>
          </Panel>

          <Panel>
            <SectionHeader eyebrow="State Change Events" title="Transition Markers" />
            <div className="space-y-3">
              {transitions.slice(0, 20).map((transition) => {
                const entity = entities.find((item) => item.id === transition.entityId);
                return (
                  <article key={transition.id} className="rounded-2xl border border-slate-200 bg-white/90 p-4 shadow-sm">
                    <div className="flex flex-wrap items-start justify-between gap-3">
                      <div>
                        <p className="text-xs uppercase tracking-[0.18em] text-slate-500">{transition.date}</p>
                        <h3 className="mt-2 text-lg font-semibold text-slate-950">{entity?.name ?? transition.entityId}</h3>
                      </div>
                      <Badge className={transition.direction === "improving" ? "border-emerald-200 bg-emerald-50 text-emerald-700" : "border-orange-200 bg-orange-50 text-orange-700"}>
                        {transition.direction}
                      </Badge>
                    </div>
                    <div className="mt-4 grid gap-3 md:grid-cols-3">
                      <div>
                        <p className="text-xs text-slate-500">dimension changed</p>
                        <p className="mt-1 text-sm font-semibold text-cyan-700">{metricLabel(transition.dimensionChanged)}</p>
                      </div>
                      <div>
                        <p className="text-xs text-slate-500">prior label</p>
                        <p className="mt-1 text-sm text-slate-700">{transition.priorLabel}</p>
                      </div>
                      <div>
                        <p className="text-xs text-slate-500">current label</p>
                        <p className="mt-1 text-sm text-slate-700">{transition.currentLabel}</p>
                      </div>
                    </div>
                    <p className="mt-4 border-t border-slate-200 pt-4 text-sm leading-6 text-slate-600">{transition.whyChanged}</p>
                  </article>
                );
              })}
            </div>
          </Panel>
        </div>
      </div>
    </AppShell>
  );
}
