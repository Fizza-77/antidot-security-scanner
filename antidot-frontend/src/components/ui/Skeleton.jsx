export default function Skeleton({ className = "", rows = 1 }) {
  return (
    <div className={`animate-pulse space-y-3 ${className}`}>
      {Array.from({ length: rows }).map((_, i) => (
        <div key={i} className="h-4 bg-white/5 rounded-lg w-full" />
      ))}
    </div>
  );
}

export function CardSkeleton() {
  return (
    <div className="glass-card p-6 animate-pulse">
      <div className="h-4 bg-white/5 rounded w-1/3 mb-4" />
      <div className="h-10 bg-white/5 rounded w-1/2" />
    </div>
  );
}

export function ChartSkeleton() {
  return (
    <div className="glass-card p-6 h-72 animate-pulse flex items-end gap-2">
      {[40, 65, 30, 80, 50, 70, 45].map((h, i) => (
        <div key={i} className="flex-1 bg-white/5 rounded-t" style={{ height: `${h}%` }} />
      ))}
    </div>
  );
}
