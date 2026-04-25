import Link from "next/link";
import { Activity, Bot, Clock3, Command, Target } from "lucide-react";
import { cn } from "@/lib/utils";

const nav = [
  { href: "/control-tower", label: "Control", icon: Command },
  { href: "/timeline", label: "Timeline", icon: Clock3 },
  { href: "/actions", label: "Actions", icon: Target },
];

export function AppShell({ children, active }: { children: React.ReactNode; active?: string }) {
  return (
    <main className="grid-shell min-h-screen">
      <header className="sticky top-0 z-40 border-b border-slate-200/80 bg-white/80 backdrop-blur-xl">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 md:px-6">
          <Link href="/" className="flex items-center gap-3">
            <span className="flex h-10 w-10 items-center justify-center rounded-2xl border border-cyan-200 bg-cyan-50 text-cyan-700 shadow-lg shadow-cyan-200/50">
              <Bot size={20} />
            </span>
            <span>
              <span className="block text-sm font-semibold tracking-[0.22em] text-slate-950">MINI HAIOSA</span>
              <span className="block text-xs text-slate-500">Memory Decision Engine</span>
            </span>
          </Link>
          <nav className="flex items-center gap-2">
            {nav.map((item) => {
              const Icon = item.icon;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={cn(
                    "flex h-10 items-center gap-2 rounded-full border px-3 text-sm text-slate-600 transition hover:-translate-y-0.5 hover:border-cyan-300 hover:bg-cyan-50 hover:text-cyan-700 hover:shadow-md",
                    active === item.label ? "border-cyan-300 bg-cyan-50 text-cyan-700 shadow-md shadow-cyan-200/60" : "border-slate-200 bg-white",
                  )}
                >
                  <Icon size={16} />
                  <span className="hidden sm:inline">{item.label}</span>
                </Link>
              );
            })}
          </nav>
        </div>
      </header>
      {children}
      <div className="pointer-events-none fixed bottom-4 right-4 hidden items-center gap-2 rounded-full border border-cyan-200 bg-white/80 px-3 py-2 text-xs font-semibold text-cyan-700 shadow-lg shadow-cyan-200/50 backdrop-blur md:flex">
        <Activity size={14} />
        LIVE MEMORY SYNC
      </div>
    </main>
  );
}
