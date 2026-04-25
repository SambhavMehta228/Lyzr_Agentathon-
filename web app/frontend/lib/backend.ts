// Server-side client for the Mini HAIOSA Python API.
// Fetches the dashboard payload and proxies pipeline runs.

const BACKEND_URL = process.env.MINI_HAIOSA_API ?? "http://127.0.0.1:8090";

export interface BackendDashboardPayload {
  metadata: {
    generated_at: string;
    latest_snapshot_date: string;
    input_path: string;
    output_dir: string;
    execution_mode: string;
    run_counts: {
      raw_rows: number;
      snapshots: number;
      state_records: number;
      current_state: number;
      transitions: number;
      recommendations: number;
    };
  };
  overview: {
    kpis: {
      total_revenue: number;
      total_spend: number;
      total_units: number;
      average_overall_score: number;
      at_risk_entities: number;
      strong_entities: number;
      recommendation_count: number;
      transition_count: number;
    };
    state_counts: Record<string, number>;
    action_counts: Record<string, number>;
    top_risks: Array<{ entity_type: string; entity_id: string; entity_name: string; overall_label: string; overall_score: number }>;
    top_opportunities: Array<{ entity_type: string; entity_id: string; entity_name: string; action: string; priority: string; confidence_score: number }>;
  };
  charts: {
    daily_business_trend: Array<{ snapshot_date: string; revenue: number; spend: number; units: number; average_overall_score: number; at_risk_entities: number }>;
    daily_state_mix: Array<{ snapshot_date: string; at_risk: number; stable: number; strong: number; leading: number; critical: number }>;
    current_state_distribution: { overall: Record<string, number>; by_entity_type: Record<string, Record<string, number>> };
    dimension_distribution: Array<{ dimension: string; labels: Record<string, number> }>;
    action_distribution: Array<{ action: string; count: number }>;
    transition_trend: Array<{ snapshot_date: string; total: number; favorable: number; unfavorable: number; mixed: number }>;
  };
  tables: {
    current_entities: Record<string, BackendEntityCard[]>;
    recommendations: BackendRecommendationCard[];
    recent_transitions: BackendTransitionCard[];
  };
  agent_execution: {
    execution_mode: string;
    current_model_usage: string;
    stage_trace: Array<{ stage: string; agent: string; status: string; input_units: number; output_units: number; recommended_model: string }>;
  };
}

export interface BackendEntityCard {
  entity_type: string;
  entity_id: string;
  entity_name: string;
  scenario_tag: string;
  overall: { score: number; label: string; direction: string; confidence_score: number };
  guardrail_flags: string[];
  metrics: Array<{ dimension: string; score: number; label: string; confidence_score: number; direction: string; evidence: string }>;
  business_metrics: {
    total_sales: number;
    spend: number;
    total_units: number;
    roas: number;
    acos_pct: number;
    days_of_cover: number;
    contribution_margin_pct: number;
    buy_box_share_pct: number;
    traffic_share_pct: number;
    organic_rank: number;
  };
  latest_recommendation: null | {
    action: string;
    priority: string;
    confidence_score: number;
    reason_code: string;
    impacted_dimensions: string[];
    rationale: string;
  };
  recent_transition_count: number;
}

export interface BackendRecommendationCard {
  snapshot_date: string;
  entity_type: string;
  entity_id: string;
  entity_name: string;
  scenario_tag: string;
  action: string;
  priority: string;
  confidence_score: number;
  reason_code: string;
  rationale: string;
  impacted_dimensions: string[];
  evidence: string;
  overall_label: string;
  guardrail_flags: string[];
}

export interface BackendTransitionCard {
  snapshot_date: string;
  entity_type: string;
  entity_id: string;
  entity_name: string;
  dimension: string;
  prior_label: string;
  current_label: string;
  score_delta: number;
  direction: string;
  magnitude: string;
  evidence: string;
}

export async function fetchDashboardPayload(): Promise<BackendDashboardPayload | null> {
  try {
    const response = await fetch(`${BACKEND_URL}/api/output/dashboard`, {
      cache: "no-store",
      next: { revalidate: 0 },
    });
    if (!response.ok) {
      return null;
    }
    return (await response.json()) as BackendDashboardPayload;
  } catch {
    return null;
  }
}

export async function runPipeline(input?: { input_path?: string; output_dir?: string }) {
  const response = await fetch(`${BACKEND_URL}/api/input/run`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(input ?? {}),
    cache: "no-store",
  });
  return { status: response.status, body: await response.json() };
}
