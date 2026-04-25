import { NextResponse } from "next/server";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export async function GET() {
  const data = await getDashboardData();
  return NextResponse.json({ runs: data.agents, source: data.source });
}
