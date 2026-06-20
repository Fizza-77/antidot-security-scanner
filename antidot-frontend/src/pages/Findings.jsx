import { useScanResults } from "../hooks/useScan";
import { groupFindingsBySeverity } from "../services/api";
import FindingCard from "../components/FindingCard";
import Skeleton from "../components/ui/Skeleton";

const SECTION_STYLES = {
  Critical: "border-red-500/30 bg-red-500/5",
  High: "border-orange-500/30 bg-orange-500/5",
  Medium: "border-yellow-500/30 bg-yellow-500/5",
  Low: "border-blue-500/30 bg-blue-500/5",
};

const SECTION_ICONS = {
  Critical: "🔥",
  High: "⚠️",
  Medium: "ℹ️",
  Low: "🔵",
};

export default function Findings() {
  const { data, isLoading } = useScanResults();
  const findings = data?.findings || [];
  const grouped = groupFindingsBySeverity(findings);

  if (isLoading) {
    return (
      <div className="max-w-4xl space-y-6">
        <Skeleton rows={2} />
        {[1, 2, 3].map((i) => (
          <div key={i} className="glass-card p-6 h-32 animate-pulse" />
        ))}
      </div>
    );
  }

  if (!findings.length) {
    return (
      <div className="glass-card p-12 text-center max-w-lg mx-auto">
        <div className="text-4xl mb-4">✅</div>
        <h3 className="text-xl font-semibold text-white mb-2">No findings</h3>
        <p className="text-slate-400">Your project passed all security checks.</p>
      </div>
    );
  }

  return (
    <div className="max-w-4xl space-y-8">
      <div>
        <h2 className="text-2xl font-bold text-white mb-1">Security Findings</h2>
        <p className="text-slate-400">{findings.length} issues across your project</p>
      </div>

      {grouped.map(({ severity, items }) => (
        <section key={severity}>
          <div
            className={`flex items-center gap-2 px-4 py-2.5 rounded-lg border mb-4 ${SECTION_STYLES[severity]}`}
          >
            <span>{SECTION_ICONS[severity]}</span>
            <h3 className="font-semibold text-white">{severity}</h3>
            <span className="text-sm text-slate-400">({items.length})</span>
          </div>
          <div className="space-y-3">
            {items.map((finding, i) => (
              <FindingCard key={`${finding.file}-${finding.line}-${i}`} finding={finding} />
            ))}
          </div>
        </section>
      ))}
    </div>
  );
}
