import { NextResponse } from "next/server";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export async function GET() {
  const data = await getDashboardData();
  return NextResponse.json({ summary: data.summary, entities: data.entities, source: data.source, meta: data.meta });
}
