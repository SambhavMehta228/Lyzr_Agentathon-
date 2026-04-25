import { NextResponse } from "next/server";
import { runPipeline } from "@/lib/backend";

export const dynamic = "force-dynamic";

export async function POST(request: Request) {
  const body = await request.json().catch(() => ({}));
  try {
    const result = await runPipeline(body);
    return NextResponse.json(result.body, { status: result.status });
  } catch (error) {
    return NextResponse.json(
      { status: "error", message: "Backend unreachable. Make sure the Python API is running on http://127.0.0.1:8090." },
      { status: 502 },
    );
  }
}
