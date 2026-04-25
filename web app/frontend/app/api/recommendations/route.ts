import { NextResponse } from "next/server";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export async function GET() {
  const data = await getDashboardData();
  return NextResponse.json({ recommendations: data.recommendations, source: data.source });
}
