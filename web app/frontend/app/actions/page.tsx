import { ActionsClient } from "@/components/pages/ActionsClient";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export default async function ActionsPage() {
  const data = await getDashboardData();
  return <ActionsClient recommendations={data.recommendations} />;
}
