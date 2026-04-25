"use client";

import type { ActionType, EntityType, Severity } from "@/lib/types";
import { cn } from "@/lib/utils";

export function FilterBar<T extends string>({
  label,
  value,
  options,
  onChange,
}: {
  label: string;
  value: T | "ALL";
  options: readonly T[];
  onChange: (value: T | "ALL") => void;
}) {
  return (
    <div className="flex flex-wrap items-center gap-2">
      <span className="text-xs uppercase tracking-[0.18em] text-slate-500">{label}</span>
      {["ALL", ...options].map((option) => (
        <button
          key={option}
          type="button"
          onClick={() => onChange(option as T | "ALL")}
          className={cn(
            "h-9 rounded-full border px-3 text-xs font-semibold uppercase tracking-[0.12em] transition hover:-translate-y-0.5 hover:shadow-md",
            value === option ? "border-cyan-300 bg-cyan-50 text-cyan-700 shadow-sm shadow-cyan-200/60" : "border-slate-200 bg-white text-slate-500 hover:border-cyan-200 hover:text-slate-900",
          )}
        >
          {option}
        </button>
      ))}
    </div>
  );
}

export const entityTypeOptions: EntityType[] = ["ASIN", "SKU", "Campaign"];
export const severityOptions: Severity[] = ["healthy", "watch", "risk", "critical"];
export const actionOptions: ActionType[] = ["SCALE", "PROTECT", "REDUCE_SPEND", "PAUSE", "FIX_LISTING", "RESTOCK", "INVESTIGATE", "PROMOTE"];
