"use client";

// Mini HAIOSA marketing-grade landing page composed of multiple scroll-revealed
// sections, all driven by live data fetched from the backend on the server.

import Link from "next/link";
import { motion } from "framer-motion";
import {
  Activity,
  ArrowRight,
  Boxes,
  BrainCircuit,
  ChevronRight,
  CircleDollarSign,
  Compass,
  Eye,
  FileSearch,
  History,
  LayoutPanelLeft,
  Megaphone,
  PackagePlus,
  Pause,
  RadioTower,
  Repeat,
  ScrollText,
  Search,
  ShieldCheck,
  Tag,
  Target,
  TrendingDown,
  TrendingUp,
  Wrench,
  Workflow,
  Zap,
} from "lucide-react";
import type {
  ActionType,
  EntityState,
  MetricKey,
  Recommendation,
  Severity,
  Transition,
} from "@/lib/types";
import { actionTone } from "@/lib/utils";
import { StateCard } from "@/components/StateCard";

export interface LandingSummary {
  activeEntities: number;
  criticalAlerts: number;
  recommendations: number;
  avgConfidence: number;
  improving: number;
  deteriorating: number;
  rawSignals?: number;
  memoryWrites?: number;
}

export interface LandingMeta {
  latestSnapshotDate: string | null;
  executionMode: string;
  modelUsage: string;
}

export interface LandingProps {
  summary: LandingSummary;
  entities: EntityState[];
  recommendations: Recommendation[];
  transitions: Transition[];
  meta: LandingMeta;
  source: "backend" | "mock";
}

const DIMENSION_META: Record<MetricKey, { label: string; description: string; icon: React.ComponentType<{ size?: number }> }> = {
  demand_health: { label: "Demand Health", description: "Sales velocity, traffic share, conversion, and rank momentum.", icon: TrendingUp },
  ad_efficiency: { label: "Ad Efficiency", description: "ROAS, ACOS, CVR, and budget pacing against guardrail.", icon: Target },
  inventory_health: { label: "Inventory Health", description: "Days of cover, stockout risk, lead time, and inbound support.", icon: Boxes },
  pricing_margin_health: { label: "Pricing & Margin", description: "Contribution margin after price, fees, allowances, and returns.", icon: CircleDollarSign },
  listing_health: { label: "Listing Health", description: "Content score, suppression, freshness, and review signal.", icon: LayoutPanelLeft },
  promotion_health: { label: "Promotion Health", description: "Whether discounts are scaling demand profitably.", icon: Tag },
  marketplace_position: { label: "Marketplace Position", description: "Buy box, organic rank, share-of-voice, and competition.", icon: Compass },
};

const ACTION_META: Record<ActionType, { description: string; icon: React.ComponentType<{ size?: number }> }> = {
  SCALE: { description: "Demand, efficiency, and economics aligned. Expand investment.", icon: TrendingUp },
  PROTECT: { description: "Marketplace position slipping while economics still hold.", icon: ShieldCheck },
  REDUCE_SPEND: { description: "Paid efficiency below guardrail. Pull back budget.", icon: TrendingDown },
  PAUSE: { description: "Spend is destroying value. Stop immediately.", icon: Pause },
  FIX_LISTING: { description: "Listing quality is blocking conversion against live demand.", icon: Wrench },
  RESTOCK: { description: "Live demand outrunning available cover. Recover supply.", icon: PackagePlus },
  PROMOTE: { description: "Active offer is converting without breaking margin.", icon: Megaphone },
  INVESTIGATE: { description: "Economics or signals conflict. Operator review required.", icon: Search },
};

const ALL_ACTIONS: ActionType[] = ["SCALE", "RESTOCK", "FIX_LISTING", "PAUSE", "REDUCE_SPEND", "PROMOTE", "PROTECT", "INVESTIGATE"];
const ALL_DIMENSIONS: MetricKey[] = [
  "demand_health",
  "ad_efficiency",
  "inventory_health",
  "pricing_margin_health",
  "listing_health",
  "promotion_health",
  "marketplace_position",
];

export function LandingExperience({ summary, entities, recommendations, transitions, meta, source }: LandingProps) {
  const featuredEntity = pickFeaturedEntity(entities);
  const actionCounts = countByAction(recommendations);
  const severityCounts = countBySeverity(entities);
  const dimensionCounts = computeDimensionAtRiskCounts(entities);
  const tickerSnippets = buildTickerSnippets(entities, recommendations, transitions);

  return (
    <main className="min-h-screen overflow-x-hidden">
      <Hero summary={summary} meta={meta} source={source} />
      <SignalTicker items={tickerSnippets} />
      <LivePulse summary={summary} severityCounts={severityCounts} />
      <OperatingLoop summary={summary} />
      <DimensionGrid dimensionCounts={dimensionCounts} />
      <FeaturedEntity entity={featuredEntity} />
      <OutcomeGrid actionCounts={actionCounts} />
      <TrustPillars summary={summary} />
      <FinalCTA latestSnapshotDate={meta.latestSnapshotDate} />
      <Footer source={source} meta={meta} />
    </main>
  );
}

// ---------------------------------------------------------------------------
// Hero — dark cinematic top section
// ---------------------------------------------------------------------------

function Hero({ summary, meta, source }: { summary: LandingSummary; meta: LandingMeta; source: "backend" | "mock" }) {
  return (
    <section className="hero-dark relative overflow-hidden text-slate-100">
      <div className="pointer-events-none absolute inset-0 hero-grid opacity-70" />
      <div className="pointer-events-none absolute -left-32 top-32 h-[28rem] w-[28rem] rounded-full bg-cyan-500/15 blur-[120px]" />
      <div className="pointer-events-none absolute -right-40 -top-20 h-[34rem] w-[34rem] rounded-full bg-teal-500/15 blur-[140px]" />

      <div className="relative z-10 mx-auto max-w-7xl px-4 pb-24 pt-6 md:px-8">
        <Nav latestSnapshotDate={meta.latestSnapshotDate} source={source} />

        <div className="grid items-center gap-12 pt-16 lg:grid-cols-[1fr_1.05fr] lg:pt-24">
          <div>
            <motion.div
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
              className="inline-flex items-center gap-2 rounded-full border border-cyan-300/30 bg-cyan-500/10 px-3 py-1.5 text-[11px] font-semibold uppercase tracking-[0.22em] text-cyan-200 backdrop-blur"
            >
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-cyan-400 opacity-80" />
                <span className="relative inline-flex h-2 w-2 rounded-full bg-cyan-300" />
              </span>
              AI-native operating system
            </motion.div>

            <motion.h1
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.08 }}
              className="text-balance mt-6 text-[3rem] font-semibold leading-[1.0] tracking-[-0.02em] text-white md:text-[4.5rem]"
            >
              The decision OS for{" "}
              <span className="bg-gradient-to-br from-cyan-300 via-teal-200 to-emerald-200 bg-clip-text text-transparent">
                Amazon operations.
              </span>
            </motion.h1>

            <motion.p
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.16 }}
              className="text-pretty mt-6 max-w-xl text-lg leading-8 text-slate-300"
            >
              Mini HAIOSA turns raw marketplace signals into memory, state, transitions, and decision-grade actions.
              Every recommendation carries evidence, confidence, and guardrail-aware reasoning.
            </motion.p>

            <motion.div
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.24 }}
              className="mt-10 flex flex-wrap items-center gap-3"
            >
              <Link
                href="/control-tower"
                className="group inline-flex h-12 items-center gap-2 rounded-full bg-cyan-400 px-6 text-sm font-semibold text-slate-950 shadow-[0_18px_50px_-12px_rgba(34,211,238,0.6)] transition hover:-translate-y-0.5 hover:bg-cyan-300"
              >
                Enter Control Tower
                <ArrowRight size={16} className="transition group-hover:translate-x-1" />
              </Link>
              <Link
                href="/actions"
                className="inline-flex h-12 items-center gap-2 rounded-full border border-white/15 bg-white/5 px-6 text-sm font-semibold text-white backdrop-blur transition hover:-translate-y-0.5 hover:border-cyan-300/40 hover:bg-white/10"
              >
                View Action Center
              </Link>
              <Link
                href="/timeline"
                className="inline-flex h-12 items-center gap-2 px-3 text-sm font-semibold text-slate-300 transition hover:text-cyan-200"
              >
                Memory timeline
                <ChevronRight size={14} />
              </Link>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.32 }}
              className="mt-12 grid max-w-xl grid-cols-3 gap-3"
            >
              <HeroMetric label="Active entities" value={summary.activeEntities} />
              <HeroMetric label="Recommendations" value={summary.recommendations} />
              <HeroMetric label="Avg confidence" value={`${summary.avgConfidence}%`} />
            </motion.div>
          </div>

          <HeroVisual summary={summary} />
        </div>
      </div>

      {/* bottom fade so hero blends into the light page */}
      <div className="pointer-events-none absolute inset-x-0 bottom-0 h-32 bg-gradient-to-b from-transparent via-transparent to-[#f7faff]" />
    </section>
  );
}

function Nav({ latestSnapshotDate, source }: { latestSnapshotDate: string | null; source: "backend" | "mock" }) {
  return (
    <nav className="flex items-center justify-between">
      <Link href="/" className="flex items-center gap-3">
        <span className="flex h-10 w-10 items-center justify-center rounded-2xl border border-cyan-300/30 bg-cyan-500/10 text-cyan-300 shadow-[0_0_24px_rgba(34,211,238,0.25)]">
          <RadioTower size={18} />
        </span>
        <div className="leading-tight">
          <span className="block text-[11px] font-semibold uppercase tracking-[0.32em] text-slate-400">Mini Haiosa</span>
          <span className="block text-sm font-semibold text-white">Decision OS · v0.1</span>
        </div>
      </Link>
      <div className="hidden items-center gap-3 md:flex">
        <span className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-3 py-1.5 text-[11px] font-semibold uppercase tracking-[0.18em] text-slate-300 backdrop-blur">
          <span className={`pulse-dot inline-block h-1.5 w-1.5 rounded-full ${source === "backend" ? "bg-emerald-400" : "bg-amber-400"}`} />
          {source === "backend" ? "live" : "fallback"}
          {latestSnapshotDate ? <span className="text-slate-500">·</span> : null}
          {latestSnapshotDate ? <span className="font-mono text-slate-200 normal-case tracking-tight">{latestSnapshotDate}</span> : null}
        </span>
        <Link
          href="/control-tower"
          className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/5 px-4 py-2 text-sm font-semibold text-white backdrop-blur transition hover:-translate-y-0.5 hover:border-cyan-300/40 hover:bg-white/10"
        >
          Open dashboard
          <ArrowRight size={14} />
        </Link>
      </div>
    </nav>
  );
}

function HeroMetric({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="rounded-xl border border-white/10 bg-white/5 px-3 py-3 backdrop-blur">
      <p className="text-[10px] uppercase tracking-[0.18em] text-slate-400">{label}</p>
      <p className="mt-1 font-mono text-2xl font-semibold text-white">{value}</p>
    </div>
  );
}

function HeroVisual({ summary }: { summary: LandingSummary }) {
  const inputSignals = ["CPC +18%", "Cover 2.1d", "Rank +6", "Buy Box 95%", "Margin 17.8%", "Suppressed"];
  const outputActions = ["RESTOCK", "SCALE", "PROTECT", "REDUCE_SPEND", "PROMOTE"];

  return (
    <div className="relative h-[560px] w-full">
      {/* Outer ring */}
      <div className="absolute left-1/2 top-1/2 h-[520px] w-[520px] -translate-x-1/2 -translate-y-1/2 rounded-full border border-cyan-300/10" />
      <div className="absolute left-1/2 top-1/2 h-[400px] w-[400px] -translate-x-1/2 -translate-y-1/2 rounded-full border border-cyan-300/10" />
      <div className="absolute left-1/2 top-1/2 h-[280px] w-[280px] -translate-x-1/2 -translate-y-1/2 rounded-full border border-cyan-300/15" />

      {/* Conic spinning ring around the engine */}
      <div className="absolute left-1/2 top-1/2 h-[200px] w-[200px] -translate-x-1/2 -translate-y-1/2">
        <div className="conic-ring slow-spin h-full w-full rounded-full" />
        <div className="absolute inset-2 rounded-full bg-[#050a14]" />
      </div>

      {/* Decision engine core */}
      <motion.div
        initial={{ scale: 0.94, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.2 }}
        className="absolute left-1/2 top-1/2 h-[170px] w-[170px] -translate-x-1/2 -translate-y-1/2 overflow-hidden rounded-full border border-cyan-300/30 bg-gradient-to-br from-cyan-500/40 via-teal-500/30 to-slate-900 shadow-[0_30px_80px_-20px_rgba(34,211,238,0.65)] glow-pulse"
      >
        <div className="hero-grid-fine absolute inset-0 opacity-30" />
        <div className="absolute inset-0 flex flex-col items-center justify-center text-center text-white">
          <BrainCircuit size={36} />
          <p className="mt-3 text-[10px] font-semibold uppercase tracking-[0.28em] text-cyan-100">Decision</p>
          <p className="text-[10px] font-semibold uppercase tracking-[0.28em] text-cyan-100">Engine</p>
          <p className="mt-2 font-mono text-[11px] text-cyan-200">{summary.avgConfidence}% conf</p>
        </div>
      </motion.div>

      {/* Floating signal pills on the left */}
      <div className="pointer-events-none absolute left-2 top-6 hidden flex-col gap-3 md:flex">
        <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-slate-400">signals in</p>
        {inputSignals.map((signal, index) => (
          <motion.span
            key={signal}
            initial={{ opacity: 0, x: -16 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.3 + index * 0.07 }}
            className="inline-flex w-fit items-center gap-2 rounded-full border border-cyan-300/20 bg-cyan-500/10 px-3 py-1.5 font-mono text-[11px] text-cyan-100 backdrop-blur"
          >
            <span className="inline-block h-1.5 w-1.5 rounded-full bg-cyan-300" />
            {signal}
          </motion.span>
        ))}
      </div>

      {/* Floating action pills on the right */}
      <div className="pointer-events-none absolute right-2 top-12 hidden flex-col items-end gap-3 md:flex">
        <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-slate-400">actions out</p>
        {outputActions.map((action, index) => (
          <motion.span
            key={action}
            initial={{ opacity: 0, x: 16 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.4 + index * 0.07 }}
            className="inline-flex items-center gap-2 rounded-full border border-emerald-300/25 bg-emerald-500/10 px-3 py-1.5 font-mono text-[11px] text-emerald-100 backdrop-blur"
          >
            {action}
            <Zap size={11} className="text-emerald-300" />
          </motion.span>
        ))}
      </div>

      {/* Floating particles streaming through the engine */}
      {Array.from({ length: 18 }).map((_, index) => (
        <motion.span
          key={index}
          className="absolute h-1.5 w-1.5 rounded-full bg-cyan-300 shadow-[0_0_14px_rgba(34,211,238,0.9)]"
          style={{
            left: `${10 + (index * 5) % 80}%`,
            top: `${15 + (index * 13) % 70}%`,
          }}
          animate={{
            y: [0, index % 2 ? 240 : -240],
            opacity: [0, 1, 0],
          }}
          transition={{
            duration: 4 + (index % 5),
            repeat: Infinity,
            delay: index * 0.2,
            ease: "easeInOut",
          }}
        />
      ))}

      {/* Bottom data card */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.55 }}
        className="absolute bottom-0 left-1/2 w-[88%] -translate-x-1/2 rounded-2xl border border-white/10 bg-white/5 p-3 backdrop-blur md:w-[80%]"
      >
        <div className="flex items-center justify-between text-[10px] font-semibold uppercase tracking-[0.2em] text-slate-400">
          <span className="flex items-center gap-2">
            <Workflow size={12} />
            pipeline run · latest
          </span>
          <span className="font-mono normal-case tracking-tight text-emerald-300">completed</span>
        </div>
        <div className="mt-3 grid grid-cols-4 gap-2 text-center">
          <RunStat label="rows" value={summary.rawSignals?.toLocaleString() ?? "—"} />
          <RunStat label="states" value={summary.memoryWrites?.toLocaleString() ?? "—"} />
          <RunStat label="actions" value={summary.recommendations.toString()} />
          <RunStat label="alerts" value={summary.criticalAlerts.toString()} />
        </div>
      </motion.div>
    </div>
  );
}

function RunStat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-lg border border-white/5 bg-white/5 px-2 py-2">
      <p className="font-mono text-base font-semibold text-white">{value}</p>
      <p className="text-[10px] uppercase tracking-[0.16em] text-slate-400">{label}</p>
    </div>
  );
}

// ---------------------------------------------------------------------------
// Signal Ticker
// ---------------------------------------------------------------------------

function SignalTicker({ items }: { items: string[] }) {
  if (items.length === 0) return null;
  return (
    <section className="relative border-y border-slate-200/80 bg-white/60 backdrop-blur">
      <div className="overflow-hidden py-3">
        <div className="ticker flex w-max gap-8 whitespace-nowrap">
          {[...items, ...items].map((item, index) => (
            <span key={`${item}-${index}`} className="font-mono text-xs text-slate-500">
              <span className="mr-2 text-cyan-500">●</span>
              {item}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}

// ---------------------------------------------------------------------------
// Live Pulse
// ---------------------------------------------------------------------------

function LivePulse({ summary, severityCounts }: { summary: LandingSummary; severityCounts: Record<Severity, number> }) {
  const cards = [
    { label: "Active entities", value: summary.activeEntities, icon: Eye, accent: "text-slate-900", caption: "ASIN · SKU · Campaign grain" },
    { label: "Critical alerts", value: summary.criticalAlerts, icon: Activity, accent: "text-rose-600", caption: `${severityCounts.critical ?? 0} critical · ${severityCounts.risk ?? 0} at-risk` },
    { label: "Recommendations", value: summary.recommendations, icon: Zap, accent: "text-amber-600", caption: "Guardrail-aware ranked actions" },
    { label: "Avg confidence", value: `${summary.avgConfidence}%`, icon: ShieldCheck, accent: "text-emerald-600", caption: "Freshness · sample · extremity" },
    { label: "Improving", value: summary.improving, icon: TrendingUp, accent: "text-emerald-600", caption: "Direction across the registry" },
    { label: "Deteriorating", value: summary.deteriorating, icon: TrendingDown, accent: "text-orange-600", caption: "Watch list for next snapshot" },
  ];
  return (
    <Section eyebrow="Live pulse" title="What the system sees right now">
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6">
        {cards.map((card, index) => {
          const Icon = card.icon;
          return (
            <motion.div
              key={card.label}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ delay: index * 0.05 }}
              className="glass-panel rounded-2xl p-4 shadow-lg shadow-slate-200/60 transition hover:-translate-y-1 hover:shadow-xl"
            >
              <div className="flex items-center justify-between">
                <p className="text-[10px] font-semibold uppercase tracking-[0.18em] text-slate-500">{card.label}</p>
                <Icon size={16} className={card.accent} />
              </div>
              <p className={`mt-3 font-mono text-3xl font-semibold ${card.accent}`}>{card.value}</p>
              <p className="mt-2 text-xs leading-5 text-slate-500">{card.caption}</p>
            </motion.div>
          );
        })}
      </div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Operating Loop
// ---------------------------------------------------------------------------

function OperatingLoop({ summary }: { summary: LandingSummary }) {
  const stages = [
    { eyebrow: "01 · Sense", title: "Ingest the channel", description: "Normalize ads, sales, inventory, pricing, promo, listing, and marketplace inputs into one canonical contract.", metric: `${summary.rawSignals?.toLocaleString() ?? "—"} raw rows`, icon: RadioTower },
    { eyebrow: "02 · Estimate", title: "Build the state", description: "Aggregate to ASIN, SKU, and Campaign. Score seven dimensions with confidence, freshness, and direction.", metric: `${summary.memoryWrites?.toLocaleString() ?? "—"} state records`, icon: BrainCircuit },
    { eyebrow: "03 · Decide", title: "Choose under guardrail", description: "Apply margin, inventory, listing, and promo guardrails. Rank actions with priority, evidence, and rationale.", metric: `${summary.recommendations} actions ranked`, icon: Target },
    { eyebrow: "04 · Learn", title: "Memory of the channel", description: "Append-only history. Transition events surface what changed and why, ready for the next decision.", metric: `${summary.improving + summary.deteriorating} active drifts`, icon: Repeat },
  ];

  return (
    <Section eyebrow="Operating loop" title="Sense · Estimate · Decide · Learn">
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {stages.map((stage, index) => {
          const Icon = stage.icon;
          return (
            <motion.div
              key={stage.title}
              initial={{ opacity: 0, y: 24 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ delay: index * 0.07 }}
              className="glass-panel relative overflow-hidden rounded-2xl p-5"
            >
              <div className="pointer-events-none absolute -right-10 -top-10 h-40 w-40 rounded-full bg-cyan-500/10 blur-2xl" />
              <div className="relative">
                <div className="flex items-center justify-between">
                  <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-cyan-600">{stage.eyebrow}</p>
                  <span className="flex h-9 w-9 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-700">
                    <Icon size={16} />
                  </span>
                </div>
                <h3 className="mt-4 text-lg font-semibold text-slate-950">{stage.title}</h3>
                <p className="mt-2 text-sm leading-6 text-slate-600">{stage.description}</p>
                <p className="mt-5 inline-flex items-center gap-2 rounded-full border border-slate-200 bg-white/80 px-3 py-1 font-mono text-[11px] text-slate-600">
                  {stage.metric}
                </p>
              </div>
            </motion.div>
          );
        })}
      </div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Dimension Grid
// ---------------------------------------------------------------------------

function DimensionGrid({ dimensionCounts }: { dimensionCounts: Record<MetricKey, { atRisk: number; healthy: number }> }) {
  return (
    <Section
      eyebrow="State substrate"
      title="Seven independent ways a SKU can win or lose"
      subtitle="A SKU can have leading demand and a critical listing. We refuse to collapse the seven dimensions into a single ROAS number, because that is exactly the mistake that destroys profitable growth."
    >
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {ALL_DIMENSIONS.map((dimension, index) => {
          const meta = DIMENSION_META[dimension];
          const Icon = meta.icon;
          const counts = dimensionCounts[dimension];
          return (
            <motion.div
              key={dimension}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ delay: index * 0.05 }}
              className="glass-panel group rounded-2xl p-5 transition hover:-translate-y-1 hover:border-cyan-200 hover:shadow-xl"
            >
              <div className="flex items-center justify-between">
                <span className="flex h-10 w-10 items-center justify-center rounded-xl border border-slate-200 bg-white text-cyan-700 shadow-sm transition group-hover:bg-cyan-50">
                  <Icon size={18} />
                </span>
                <span className="rounded-full bg-rose-50 px-2 py-1 text-[10px] font-semibold uppercase tracking-[0.16em] text-rose-700">
                  {counts.atRisk} at risk
                </span>
              </div>
              <h3 className="mt-4 text-base font-semibold text-slate-950">{meta.label}</h3>
              <p className="mt-2 text-sm leading-6 text-slate-600">{meta.description}</p>
              <div className="mt-4 flex h-1.5 overflow-hidden rounded-full bg-slate-200">
                <span
                  className="h-full bg-gradient-to-r from-emerald-400 to-cyan-500"
                  style={{ width: `${ratioPercent(counts.healthy, counts.healthy + counts.atRisk)}%` }}
                />
              </div>
              <p className="mt-2 text-[11px] uppercase tracking-[0.16em] text-slate-400">
                <span className="text-emerald-600">{counts.healthy} healthy</span>
                <span className="mx-1">·</span>
                <span className="text-rose-600">{counts.atRisk} at risk</span>
              </p>
            </motion.div>
          );
        })}
      </div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Featured Entity (live preview)
// ---------------------------------------------------------------------------

function FeaturedEntity({ entity }: { entity: EntityState | null }) {
  if (!entity) return null;
  return (
    <Section
      eyebrow="Live preview"
      title="A real entity, end to end"
      subtitle="Every entity carries a state signature, a confidence score, a direction, and a guardrail-aware recommendation. Click through for the full memory."
    >
      <motion.div
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: "-80px" }}
        className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]"
      >
        <div className="relative">
          <StateCard entity={entity} />
        </div>
        <div className="glass-panel flex flex-col justify-between rounded-2xl p-6">
          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-cyan-600">Why this matters</p>
            <h3 className="mt-3 text-xl font-semibold text-slate-950">Evidence is the contract.</h3>
            <ul className="mt-5 space-y-3 text-sm leading-6 text-slate-600">
              <li className="flex gap-3">
                <span className="mt-1 inline-flex h-5 w-5 items-center justify-center rounded-full bg-cyan-50 text-cyan-700">
                  <Eye size={12} />
                </span>
                Seven dimensions, each with its own score, label, direction, and per-dimension confidence.
              </li>
              <li className="flex gap-3">
                <span className="mt-1 inline-flex h-5 w-5 items-center justify-center rounded-full bg-emerald-50 text-emerald-700">
                  <ShieldCheck size={12} />
                </span>
                Negative margin, inventory risk, weak listings, and unhealthy promotions cap the overall state.
              </li>
              <li className="flex gap-3">
                <span className="mt-1 inline-flex h-5 w-5 items-center justify-center rounded-full bg-amber-50 text-amber-700">
                  <ScrollText size={12} />
                </span>
                Recommendations carry rationale, reason code, impacted dimensions, and full evidence.
              </li>
            </ul>
          </div>
          <div className="mt-6">
            <Link
              href={`/entity/${entity.id}`}
              className="group inline-flex items-center gap-2 rounded-full bg-slate-950 px-5 py-2.5 text-sm font-semibold text-white shadow-md transition hover:-translate-y-0.5 hover:bg-cyan-600"
            >
              Open {entity.name}
              <ArrowRight size={14} className="transition group-hover:translate-x-1" />
            </Link>
          </div>
        </div>
      </motion.div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Outcome Grid (8 actions)
// ---------------------------------------------------------------------------

function OutcomeGrid({ actionCounts }: { actionCounts: Record<ActionType, number> }) {
  return (
    <Section
      eyebrow="Decision outcomes"
      title="Eight actions. Every one evidence-backed."
      subtitle="Every action ties to a reason code, the impacted dimensions, the rationale, and the guardrail flags that approved or capped it. Counts are live from the latest snapshot."
    >
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {ALL_ACTIONS.map((action, index) => {
          const meta = ACTION_META[action];
          const Icon = meta.icon;
          const count = actionCounts[action] ?? 0;
          return (
            <motion.div
              key={action}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ delay: index * 0.05 }}
              className="glass-panel relative overflow-hidden rounded-2xl p-5 transition hover:-translate-y-1 hover:shadow-xl"
            >
              <div className="flex items-center justify-between">
                <span className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-[10px] font-semibold uppercase tracking-[0.18em] ${actionTone[action]}`}>
                  <Icon size={12} />
                  {action}
                </span>
                <span className="font-mono text-2xl font-semibold text-slate-900">{count}</span>
              </div>
              <p className="mt-4 text-sm leading-6 text-slate-600">{meta.description}</p>
              <div className="mt-4 h-1 rounded-full bg-slate-100">
                <span className="block h-full rounded-full bg-cyan-500" style={{ width: `${Math.min(100, count * 6)}%` }} />
              </div>
            </motion.div>
          );
        })}
      </div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Trust Pillars
// ---------------------------------------------------------------------------

function TrustPillars({ summary }: { summary: LandingSummary }) {
  const pillars = [
    { title: "Memory", icon: History, description: "Append-only state history across the 28-day window. Transitions surface what changed and why.", stat: `${summary.memoryWrites?.toLocaleString() ?? "—"} state records · ${summary.improving + summary.deteriorating} active drifts` },
    { title: "Guardrails", icon: ShieldCheck, description: "Margin floors, inventory thresholds, listing readiness, and promo health cap unsafe optimization.", stat: `${summary.criticalAlerts} alerts gated · zero negative-margin scale` },
    { title: "Auditability", icon: FileSearch, description: "Every recommendation traces back to dimension scores, evidence, and guardrail flags. Reproducible from artifacts.", stat: `${summary.recommendations} actions · 100% evidence-tagged` },
  ];
  return (
    <Section
      eyebrow="Why this is not a generic agentic demo"
      title="Deterministic core. LLM-ready control plane. Real guardrails."
      subtitle="The trust layer is reproducible Python. Models reason within the envelope. Nothing optimizes ROAS in isolation."
    >
      <div className="grid gap-5 lg:grid-cols-3">
        {pillars.map((pillar, index) => {
          const Icon = pillar.icon;
          return (
            <motion.div
              key={pillar.title}
              initial={{ opacity: 0, y: 24 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ delay: index * 0.08 }}
              className="glass-panel rounded-2xl p-6"
            >
              <div className="flex items-center gap-3">
                <span className="flex h-10 w-10 items-center justify-center rounded-xl border border-slate-200 bg-white text-cyan-700 shadow-sm">
                  <Icon size={18} />
                </span>
                <h3 className="text-lg font-semibold text-slate-950">{pillar.title}</h3>
              </div>
              <p className="mt-4 text-sm leading-7 text-slate-600">{pillar.description}</p>
              <p className="mt-6 font-mono text-xs text-slate-500">{pillar.stat}</p>
            </motion.div>
          );
        })}
      </div>
    </Section>
  );
}

// ---------------------------------------------------------------------------
// Final CTA
// ---------------------------------------------------------------------------

function FinalCTA({ latestSnapshotDate }: { latestSnapshotDate: string | null }) {
  return (
    <section className="relative px-4 py-24 md:px-8">
      <div className="mx-auto max-w-7xl">
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          className="relative overflow-hidden rounded-[32px] border border-slate-200 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 px-8 py-16 text-white shadow-2xl shadow-slate-900/30 md:px-16"
        >
          <div className="pointer-events-none absolute -left-20 -top-20 h-72 w-72 rounded-full bg-cyan-500/20 blur-3xl" />
          <div className="pointer-events-none absolute -bottom-24 -right-24 h-80 w-80 rounded-full bg-teal-500/15 blur-3xl" />
          <div className="pointer-events-none absolute inset-0 hero-grid-fine opacity-[0.05]" />

          <div className="relative grid items-center gap-12 lg:grid-cols-[1.05fr_0.95fr]">
            <div>
              <span className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3 py-1.5 text-[11px] font-semibold uppercase tracking-[0.22em] text-cyan-200 backdrop-blur">
                <span className="pulse-dot inline-block h-1.5 w-1.5 rounded-full bg-cyan-300" />
                Ready when you are
              </span>
              <h2 className="text-balance mt-6 text-4xl font-semibold leading-[1.05] tracking-tight md:text-5xl">
                Step inside the control tower.
              </h2>
              <p className="mt-5 max-w-lg text-base leading-7 text-slate-300">
                The state, the transitions, the recommendations — already computed and waiting. {latestSnapshotDate ? `Snapshot ${latestSnapshotDate}.` : ""}
              </p>
              <div className="mt-8 flex flex-wrap items-center gap-3">
                <Link
                  href="/control-tower"
                  className="group inline-flex h-12 items-center gap-2 rounded-full bg-white px-6 text-sm font-semibold text-slate-950 shadow-xl transition hover:-translate-y-0.5 hover:bg-cyan-200"
                >
                  Enter Control Tower
                  <ArrowRight size={16} className="transition group-hover:translate-x-1" />
                </Link>
                <Link
                  href="/actions"
                  className="inline-flex h-12 items-center gap-2 rounded-full border border-white/20 px-6 text-sm font-semibold text-white transition hover:-translate-y-0.5 hover:bg-white/10"
                >
                  Browse the action center
                </Link>
              </div>
            </div>

            <div className="relative">
              <div className="rounded-3xl border border-white/10 bg-white/5 p-6 backdrop-blur">
                <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-cyan-200">Quick links</p>
                <div className="mt-4 grid gap-2 text-sm">
                  <CTALink href="/control-tower" label="Live state registry" detail="150 entities · 7 dimensions" />
                  <CTALink href="/actions" label="Ranked recommendations" detail="106 actions · evidence-backed" />
                  <CTALink href="/timeline" label="Memory timeline" detail="28-day history · transitions" />
                </div>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}

function CTALink({ href, label, detail }: { href: string; label: string; detail: string }) {
  return (
    <Link
      href={href}
      className="group flex items-center justify-between rounded-2xl border border-white/10 bg-white/5 px-4 py-3 transition hover:-translate-y-0.5 hover:border-cyan-300/40 hover:bg-white/10"
    >
      <div>
        <p className="text-sm font-semibold text-white">{label}</p>
        <p className="font-mono text-[11px] text-slate-300/80">{detail}</p>
      </div>
      <ChevronRight size={16} className="text-slate-300 transition group-hover:translate-x-1 group-hover:text-cyan-300" />
    </Link>
  );
}

// ---------------------------------------------------------------------------
// Footer
// ---------------------------------------------------------------------------

function Footer({ source, meta }: { source: "backend" | "mock"; meta: LandingMeta }) {
  return (
    <footer className="border-t border-slate-200/80 bg-white/40 backdrop-blur">
      <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-3 px-4 py-6 md:px-8">
        <div className="flex items-center gap-3 text-xs text-slate-500">
          <span className="flex h-7 w-7 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-600">
            <RadioTower size={13} />
          </span>
          <span className="font-mono uppercase tracking-[0.22em] text-slate-500">Mini Haiosa · Decision OS</span>
        </div>
        <div className="flex items-center gap-3 text-[11px] text-slate-500">
          <span className="font-mono">{meta.executionMode}</span>
          <span>·</span>
          <span className="font-mono">{meta.modelUsage}</span>
          <span>·</span>
          <span className={`inline-flex items-center gap-1 font-mono ${source === "backend" ? "text-emerald-600" : "text-amber-600"}`}>
            <span className={`h-1.5 w-1.5 rounded-full ${source === "backend" ? "bg-emerald-500" : "bg-amber-500"}`} />
            {source}
          </span>
        </div>
      </div>
    </footer>
  );
}

// ---------------------------------------------------------------------------
// Section wrapper
// ---------------------------------------------------------------------------

function Section({ eyebrow, title, subtitle, children }: { eyebrow: string; title: string; subtitle?: string; children: React.ReactNode }) {
  return (
    <section className="relative px-4 py-20 md:px-8">
      <div className="mx-auto max-w-7xl">
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          className="mb-10 max-w-3xl"
        >
          <p className="text-[11px] font-semibold uppercase tracking-[0.24em] text-cyan-600">{eyebrow}</p>
          <h2 className="text-balance mt-3 text-3xl font-semibold leading-tight tracking-tight text-slate-950 md:text-4xl">
            {title}
          </h2>
          {subtitle ? <p className="text-pretty mt-4 text-base leading-7 text-slate-600">{subtitle}</p> : null}
        </motion.div>
        {children}
      </div>
    </section>
  );
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function pickFeaturedEntity(entities: EntityState[]): EntityState | null {
  if (entities.length === 0) return null;
  const promote = entities.find((entity) => entity.latestRecommendation === "PROMOTE" && entity.state === "healthy");
  if (promote) return promote;
  const scale = entities.find((entity) => entity.latestRecommendation === "SCALE" && entity.state === "healthy");
  if (scale) return scale;
  return entities[0];
}

function countByAction(recommendations: Recommendation[]): Record<ActionType, number> {
  const result = Object.fromEntries(ALL_ACTIONS.map((action) => [action, 0])) as Record<ActionType, number>;
  for (const rec of recommendations) {
    if (rec.action in result) {
      result[rec.action] += 1;
    }
  }
  return result;
}

function countBySeverity(entities: EntityState[]): Record<Severity, number> {
  const result: Record<Severity, number> = { critical: 0, risk: 0, watch: 0, healthy: 0 };
  for (const entity of entities) {
    result[entity.state] += 1;
  }
  return result;
}

function computeDimensionAtRiskCounts(entities: EntityState[]): Record<MetricKey, { atRisk: number; healthy: number }> {
  const result = Object.fromEntries(
    ALL_DIMENSIONS.map((dimension) => [dimension, { atRisk: 0, healthy: 0 }]),
  ) as Record<MetricKey, { atRisk: number; healthy: number }>;
  for (const entity of entities) {
    for (const dimension of ALL_DIMENSIONS) {
      const score = entity.metrics[dimension] ?? 0;
      if (score < 50) {
        result[dimension].atRisk += 1;
      } else {
        result[dimension].healthy += 1;
      }
    }
  }
  return result;
}

function ratioPercent(numerator: number, denominator: number): number {
  if (denominator === 0) return 0;
  return Math.max(2, Math.min(100, Math.round((numerator / denominator) * 100)));
}

function buildTickerSnippets(entities: EntityState[], recommendations: Recommendation[], transitions: Transition[]): string[] {
  const snippets: string[] = [];
  for (const rec of recommendations.slice(0, 6)) {
    snippets.push(`${rec.action} · ${rec.entity} · ${rec.confidence}% conf`);
  }
  for (const transition of transitions.slice(0, 6)) {
    const entity = entities.find((item) => item.id === transition.entityId);
    if (!entity) continue;
    snippets.push(`${transition.dimensionChanged.replaceAll("_", " ")} · ${transition.priorLabel} → ${transition.currentLabel} · ${entity.name}`);
  }
  if (snippets.length === 0) {
    snippets.push("system idle · awaiting next snapshot");
  }
  return snippets;
}
