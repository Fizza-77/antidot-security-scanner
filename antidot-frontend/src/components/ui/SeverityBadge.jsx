import clsx from "clsx";

const STYLES = {
  Critical: "bg-red-500/20 text-red-400 border-red-500/30",
  High: "bg-orange-500/20 text-orange-400 border-orange-500/30",
  Medium: "bg-yellow-500/20 text-yellow-400 border-yellow-500/30",
  Low: "bg-blue-500/20 text-blue-400 border-blue-500/30",
};

export default function SeverityBadge({ severity, className }) {
  return (
    <span
      className={clsx(
        "inline-flex items-center px-2 py-0.5 rounded-full text-xs font-semibold border uppercase tracking-wide",
        STYLES[severity] || STYLES.Low,
        className
      )}
    >
      {severity}
    </span>
  );
}
