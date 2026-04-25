export type EntityType = "ASIN" | "SKU" | "Campaign";
export type Severity = "healthy" | "watch" | "risk" | "critical";
export type Direction = "improving" | "deteriorating" | "stable";
export type MetricKey =
  | "demand_health"
  | "ad_efficiency"
  | "inventory_health"
  | "pricing_margin_health"
  | "listing_health"
  | "promotion_health"
  | "marketplace_position";

export type ActionType =
  | "SCALE"
  | "PROTECT"
  | "REDUCE_SPEND"
  | "PAUSE"
  | "FIX_LISTING"
  | "RESTOCK"
  | "INVESTIGATE"
  | "PROMOTE";

export interface EntityState {
  id: string;
  name: string;
  type: EntityType;
  state: Severity;
  confidence: number;
  direction: Direction;
  latestRecommendation: ActionType;
  metrics: Record<MetricKey, number>;
  signalCount: number;
  revenueAtRisk: number;
}

export interface MetricSnapshot {
  date: string;
  entityId: string;
  demand_health: number;
  ad_efficiency: number;
  inventory_health: number;
  pricing_margin_health: number;
  listing_health: number;
  promotion_health: number;
  marketplace_position: number;
  improving: number;
  deteriorating: number;
}

export interface Transition {
  id: string;
  entityId: string;
  date: string;
  dimensionChanged: MetricKey;
  priorLabel: Severity;
  currentLabel: Severity;
  direction: Direction;
  whyChanged: string;
}

export interface Recommendation {
  id: string;
  entityId: string;
  entity: string;
  action: ActionType;
  priority: "P0" | "P1" | "P2";
  confidence: number;
  evidenceTags: string[];
  rationale: string;
  impactedDimensions: MetricKey[];
  expectedImpact: string;
}

export interface AgentRun {
  id: string;
  name: string;
  kind: "macro" | "micro";
  status: "running" | "complete" | "queued";
  latencyMs: number;
  memoryWrites: number;
  confidence: number;
}
