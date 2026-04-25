import { clsx, type ClassValue } from "clsx";
import type { ActionType, Direction, Severity } from "@/lib/types";

export function cn(...inputs: ClassValue[]) {
  return clsx(inputs);
}

export const severityTone: Record<Severity, string> = {
  healthy: "border-cyan-200 bg-cyan-50 text-cyan-700",
  watch: "border-amber-200 bg-amber-50 text-amber-700",
  risk: "border-orange-200 bg-orange-50 text-orange-700",
  critical: "border-rose-200 bg-rose-50 text-rose-700",
};

export const actionTone: Record<ActionType, string> = {
  SCALE: "border-cyan-200 bg-cyan-50 text-cyan-700",
  PROTECT: "border-teal-200 bg-teal-50 text-teal-700",
  REDUCE_SPEND: "border-amber-200 bg-amber-50 text-amber-700",
  PAUSE: "border-rose-200 bg-rose-50 text-rose-700",
  FIX_LISTING: "border-sky-200 bg-sky-50 text-sky-700",
  RESTOCK: "border-orange-200 bg-orange-50 text-orange-700",
  INVESTIGATE: "border-slate-200 bg-slate-50 text-slate-700",
  PROMOTE: "border-emerald-200 bg-emerald-50 text-emerald-700",
};

export const directionTone: Record<Direction, string> = {
  improving: "text-emerald-600",
  deteriorating: "text-orange-600",
  stable: "text-slate-500",
};

export function scoreColor(score: number) {
  if (score >= 78) return "bg-cyan-500";
  if (score >= 58) return "bg-amber-500";
  if (score >= 38) return "bg-orange-500";
  return "bg-rose-500";
}

export function metricLabel(key: string) {
  return key.replaceAll("_", " ");
}
