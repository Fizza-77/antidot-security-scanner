import AnimatedCounter from "./ui/AnimatedCounter";

export default function SecurityGauge({ score }) {
  const hasScore = typeof score === "number" && !Number.isNaN(score);
  const value = hasScore ? Math.max(0, Math.min(100, Math.round(score))) : 0;

  const radius = 54;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (value / 100) * circumference;
  const color = !hasScore
    ? "#64748b"
    : value >= 80
      ? "#4ade80"
      : value >= 50
        ? "#ffa64d"
        : "#ff4d4d";

  return (
    <div className="glass-card p-6 flex flex-col items-center justify-center">
      <p className="text-sm font-semibold text-slate-400 uppercase tracking-wider mb-4">
        Security Score
      </p>
      <div className="relative">
        <svg width="140" height="140" className="-rotate-90">
          <circle
            cx="70"
            cy="70"
            r={radius}
            fill="none"
            stroke="rgba(255,255,255,0.06)"
            strokeWidth="10"
          />
          <circle
            cx="70"
            cy="70"
            r={radius}
            fill="none"
            stroke={color}
            strokeWidth="10"
            strokeLinecap="round"
            strokeDasharray={circumference}
            strokeDashoffset={hasScore ? offset : circumference}
            className="transition-all duration-1000 ease-out"
            style={{ filter: hasScore ? `drop-shadow(0 0 8px ${color}66)` : "none" }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          {hasScore ? (
            <>
              <span className="text-3xl font-bold text-white">
                <AnimatedCounter value={value} />
              </span>
              <span className="text-xs text-slate-500">/ 100</span>
            </>
          ) : (
            <span className="text-2xl font-bold text-slate-500">—</span>
          )}
        </div>
      </div>
      <p className="mt-4 text-sm text-slate-400 text-center">
        {!hasScore
          ? "Upload a project to calculate score"
          : value >= 80
            ? "Good security posture"
            : value >= 50
              ? "Needs attention"
              : "Critical risk level"}
      </p>
    </div>
  );
}
