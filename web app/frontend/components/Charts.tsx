"use client";

import { useEffect, useState } from "react";
import {
  Area,
  AreaChart,
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { MetricSnapshot } from "@/lib/types";

const tooltipStyle = {
  background: "rgba(255,255,255,0.96)",
  border: "1px solid rgba(226,232,240,0.95)",
  borderRadius: 16,
  color: "#0f172a",
  boxShadow: "0 18px 50px rgba(15,23,42,0.12)",
};

export function HealthLineChart({ data }: { data: MetricSnapshot[] }) {
  const mounted = useMounted();
  const byDate = data.reduce<Record<string, { date: string; demand: number; ads: number; inventory: number; listing: number; count: number }>>((acc, row) => {
    acc[row.date] ??= { date: row.date, demand: 0, ads: 0, inventory: 0, listing: 0, count: 0 };
    acc[row.date].demand += row.demand_health;
    acc[row.date].ads += row.ad_efficiency;
    acc[row.date].inventory += row.inventory_health;
    acc[row.date].listing += row.listing_health;
    acc[row.date].count += 1;
    return acc;
  }, {});
  const rows = Object.values(byDate).map((row) => ({
    date: row.date,
    demand: Math.round(row.demand / row.count),
    ads: Math.round(row.ads / row.count),
    inventory: Math.round(row.inventory / row.count),
    listing: Math.round(row.listing / row.count),
  }));

  return (
    <div className="h-[330px]">
      {mounted ? (
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={rows} margin={{ left: -24, right: 8, top: 10, bottom: 0 }}>
          <CartesianGrid stroke="rgba(148,163,184,0.22)" vertical={false} />
          <XAxis dataKey="date" tick={{ fill: "#64748b", fontSize: 11 }} axisLine={false} tickLine={false} />
          <YAxis tick={{ fill: "#64748b", fontSize: 11 }} axisLine={false} tickLine={false} domain={[0, 100]} />
          <Tooltip contentStyle={tooltipStyle} />
          <Line type="monotone" dataKey="demand" stroke="#67e8f9" strokeWidth={2.5} dot={false} />
          <Line type="monotone" dataKey="ads" stroke="#fbbf24" strokeWidth={2.5} dot={false} />
          <Line type="monotone" dataKey="inventory" stroke="#2dd4bf" strokeWidth={2.5} dot={false} />
          <Line type="monotone" dataKey="listing" stroke="#fb7185" strokeWidth={2.5} dot={false} />
        </LineChart>
      </ResponsiveContainer>
      ) : (
        <ChartSkeleton />
      )}
    </div>
  );
}

export function TransitionRibbon({ data }: { data: MetricSnapshot[] }) {
  const mounted = useMounted();
  const byDate = data.reduce<Record<string, { date: string; improving: number; deteriorating: number }>>((acc, row) => {
    acc[row.date] ??= { date: row.date, improving: 0, deteriorating: 0 };
    acc[row.date].improving += row.improving;
    acc[row.date].deteriorating += row.deteriorating;
    return acc;
  }, {});

  return (
    <div className="h-[210px]">
      {mounted ? (
      <ResponsiveContainer width="100%" height="100%">
        <AreaChart data={Object.values(byDate)} margin={{ left: -24, right: 8, top: 8, bottom: 0 }}>
          <defs>
            <linearGradient id="improving" x1="0" x2="0" y1="0" y2="1">
              <stop offset="0%" stopColor="#22d3ee" stopOpacity={0.42} />
              <stop offset="100%" stopColor="#22d3ee" stopOpacity={0.03} />
            </linearGradient>
            <linearGradient id="deteriorating" x1="0" x2="0" y1="0" y2="1">
              <stop offset="0%" stopColor="#f97316" stopOpacity={0.36} />
              <stop offset="100%" stopColor="#f97316" stopOpacity={0.03} />
            </linearGradient>
          </defs>
          <CartesianGrid stroke="rgba(148,163,184,0.22)" vertical={false} />
          <XAxis dataKey="date" tick={{ fill: "#64748b", fontSize: 11 }} axisLine={false} tickLine={false} />
          <YAxis tick={{ fill: "#64748b", fontSize: 11 }} axisLine={false} tickLine={false} />
          <Tooltip contentStyle={tooltipStyle} />
          <Area type="monotone" dataKey="improving" stroke="#22d3ee" fill="url(#improving)" strokeWidth={2} />
          <Area type="monotone" dataKey="deteriorating" stroke="#f97316" fill="url(#deteriorating)" strokeWidth={2} />
        </AreaChart>
      </ResponsiveContainer>
      ) : (
        <ChartSkeleton />
      )}
    </div>
  );
}

function useMounted() {
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  return mounted;
}

function ChartSkeleton() {
  return <div className="h-full w-full rounded-2xl border border-slate-200 bg-slate-50" />;
}
