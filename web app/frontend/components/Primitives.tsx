import { cn } from "@/lib/utils";

export function Panel({ children, className }: { children: React.ReactNode; className?: string }) {
  return (
    <section className={cn("rounded-2xl border border-slate-200/80 bg-white/80 p-5 shadow-xl shadow-slate-200/60 backdrop-blur-xl", className)}>
      {children}
    </section>
  );
}

export function SectionHeader({ eyebrow, title, right }: { eyebrow: string; title: string; right?: React.ReactNode }) {
  return (
    <div className="mb-5 flex items-end justify-between gap-4">
      <div>
        <p className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-600">{eyebrow}</p>
        <h2 className="mt-2 text-xl font-semibold text-slate-950 md:text-2xl">{title}</h2>
      </div>
      {right}
    </div>
  );
}

export function StatTile({ label, value, accent = "cyan" }: { label: string; value: string | number; accent?: "cyan" | "amber" | "red" | "white" }) {
  const colors = {
    cyan: "text-cyan-700 shadow-cyan-200/70",
    amber: "text-amber-700 shadow-amber-200/70",
    red: "text-rose-700 shadow-rose-200/70",
    white: "text-slate-900 shadow-slate-200/70",
  };
  return (
    <div className={cn("rounded-2xl border border-slate-200 bg-white/90 px-4 py-3 shadow-lg backdrop-blur", colors[accent])}>
      <p className="text-xs uppercase tracking-[0.18em] text-slate-500">{label}</p>
      <p className="mt-2 text-2xl font-semibold">{value}</p>
    </div>
  );
}

export function Badge({ children, className }: { children: React.ReactNode; className?: string }) {
  return <span className={cn("inline-flex items-center rounded-full border px-2.5 py-1 text-xs font-semibold uppercase tracking-[0.12em]", className)}>{children}</span>;
}
