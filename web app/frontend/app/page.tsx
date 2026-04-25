import { LandingExperience } from "@/components/LandingExperience";
import { getDashboardData } from "@/lib/adapter";

export const dynamic = "force-dynamic";

export default async function Home() {
  const data = await getDashboardData();
  return (
    <LandingExperience
      summary={data.summary}
      entities={data.entities}
      recommendations={data.recommendations}
      transitions={data.transitions}
      meta={data.meta}
      source={data.source}
    />
  );
}
