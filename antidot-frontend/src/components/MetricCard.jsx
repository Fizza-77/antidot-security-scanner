import AnimatedCounter from "./ui/AnimatedCounter";

const ICONS = {
  total: "🛡️",
  Critical: "🔥",
  High: "⚠️",
  Medium: "ℹ️",
};

const ACCENTS = {
  total: "from-blue-500/20 to-blue-600/5 border-blue-500/20",
  Critical: "from-red-500/20 to-red-600/5 border-red-500/20",
  High: "from-orange-500/20 to-orange-600/5 border-orange-500/20",
  Medium: "from-yellow-500/20 to-yellow-600/5 border-yellow-500/20",
};

export default function MetricCard({ label, value, type = "total", icon }) {
  return (
    <div
      className={`glass-card p-5 border bg-gradient-to-br transition-all duration-300 hover:scale-[1.02] hover:shadow-glow ${ACCENTS[type]}`}
    >
      <div className="flex items-start justify-between mb-3">
        <span className="text-2xl">{icon || ICONS[type]}</span>
      </div>
      <p className="text-3xl font-bold text-white mb-1">
        <AnimatedCounter value={value} />
      </p>
      <p className="text-sm text-slate-400 font-medium">{label}</p>
    </div>
  );
}
