import { metricKeys } from "@/data/mock";
import type { EntityState } from "@/lib/types";
import { metricLabel, scoreColor } from "@/lib/utils";

export function MetricSignature({ entity, compact = false }: { entity: EntityState; compact?: boolean }) {
  return (
    <div className="space-y-2">
      {metricKeys.map((key) => {
        const score = entity.metrics[key];
        return (
          <div key={key} className="grid grid-cols-[minmax(116px,1fr)_112px_34px] items-center gap-3">
            <span className="truncate text-xs text-slate-500">{metricLabel(key)}</span>
            <div className="flex h-2.5 gap-1">
              {Array.from({ length: 7 }).map((_, index) => {
                const filled = score >= (index + 1) * 14;
                return <span key={index} className={`h-full flex-1 rounded-full ${filled ? scoreColor(score) : "bg-slate-200"}`} />;
              })}
            </div>
            {!compact && <span className="text-right text-xs font-semibold text-slate-600">{score}</span>}
          </div>
        );
      })}
    </div>
  );
}
