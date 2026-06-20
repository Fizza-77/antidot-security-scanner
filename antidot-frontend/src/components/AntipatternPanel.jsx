import { buildAntipatternStats } from "../utils/antipatterns";
import SeverityBadge from "./ui/SeverityBadge";

function ProgressBar({ value, color }) {
  return (
    <div className="flex-1 h-2.5 rounded-full bg-white/[0.06] overflow-hidden min-w-[120px]">
      <div
        className="h-full rounded-full transition-all duration-700 ease-out"
        style={{
          width: `${value}%`,
          backgroundColor: color,
          boxShadow: value > 0 ? `0 0 12px ${color}66` : "none",
        }}
      />
    </div>
  );
}

export default function AntipatternPanel({ findings = [] }) {
  const stats = buildAntipatternStats(findings);

  return (
    <div className="glass-card p-6">
      <div className="flex items-center justify-between mb-5">
        <div>
          <h3 className="text-lg font-bold text-white">Anti-Pattern Analysis</h3>
          <p className="text-sm text-slate-500 mt-0.5">
            Six security checks across your uploaded project
          </p>
        </div>
        <span className="text-xs text-slate-500 uppercase tracking-wider">
          {findings.length} total finding{findings.length !== 1 ? "s" : ""}
        </span>
      </div>

      <div className="space-y-3">
        {stats.map((pattern) => (
          <div
            key={pattern.id}
            className="flex items-center gap-4 p-3 rounded-xl bg-white/[0.02] border border-white/[0.04] hover:border-white/[0.08] transition-colors"
          >
            <div className="w-56 shrink-0 min-w-0">
              <p className="text-sm font-semibold text-white truncate">{pattern.name}</p>
              {pattern.count > 0 && (
                <div className="flex items-center gap-2 mt-0.5">
                  <SeverityBadge severity={pattern.severity} />
                  <span className="text-xs text-slate-500">
                    {pattern.count} hit{pattern.count !== 1 ? "s" : ""}
                  </span>
                </div>
              )}
            </div>

            <ProgressBar value={pattern.progress} color={pattern.barColor} />

            <span
              className="text-sm font-mono font-semibold w-10 text-right shrink-0 tabular-nums"
              style={{ color: pattern.count > 0 ? pattern.barColor : "#64748b" }}
            >
              {pattern.progress}%
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
