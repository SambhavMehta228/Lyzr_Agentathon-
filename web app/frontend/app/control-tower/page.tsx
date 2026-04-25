import { ControlTowerClient } from "@/components/pages/ControlTowerClient";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export default async function ControlTowerPage() {
  const data = await getDashboardData();
  return <ControlTowerClient entities={data.entities} agents={data.agents} summary={data.summary} />;
}
