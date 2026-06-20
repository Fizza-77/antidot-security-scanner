import { useScanResults } from "../hooks/useScan";
import { resolveSecurityScore } from "../services/api";
import SecurityGauge from "../components/SecurityGauge";
import AntipatternPanel from "../components/AntipatternPanel";
import VulnBarChart from "../components/charts/VulnBarChart";
import SeverityPieChart from "../components/charts/SeverityPieChart";
import ScansLineChart from "../components/charts/ScansLineChart";
import { ChartSkeleton } from "../components/ui/Skeleton";
import { Shield } from "lucide-react";

export default function Dashboard() {
  const { data, isLoading } = useScanResults();
  const findings = data?.findings || [];

  const total = data?.summary?.total ?? findings.length;

  const score = resolveSecurityScore(data);

  if (isLoading) {
    return (
      <div className="space-y-6">
        <div className="h-32 glass-card animate-pulse" />
        <div className="grid grid-cols-3 gap-4">
          <ChartSkeleton />
          <ChartSkeleton />
          <ChartSkeleton />
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-7xl">
      {/* Hero */}
      <div className="relative overflow-hidden rounded-2xl border border-white/[0.08] bg-gradient-to-br from-blue-600/20 via-antidot-card to-purple-600/10 p-8 shadow-glow">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_rgba(59,130,246,0.15),_transparent_50%)]" />
        <div className="relative flex items-center justify-between">
          <div>
            <div className="flex items-center gap-2 text-blue-400 text-sm font-semibold mb-2">
              <Shield size={16} />
              Security Overview
            </div>
            <h2 className="text-3xl font-bold text-white mb-2">
              {total === 0 ? "No issues detected" : `${total} vulnerabilities found`}
            </h2>
          </div>
          <div className="hidden lg:block text-6xl opacity-20">🛡️</div>
        </div>
      </div>

      <AntipatternPanel findings={findings} />

      {/* Score + Charts row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <SecurityGauge score={score} />
        <div className="lg:col-span-2">
          <VulnBarChart findings={findings} />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <SeverityPieChart findings={findings} />
        <ScansLineChart history={data?.scan_history} />
      </div>
    </div>
  );
}
