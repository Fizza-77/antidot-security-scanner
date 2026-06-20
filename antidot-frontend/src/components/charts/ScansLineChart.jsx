import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";
export default function ScansLineChart({ history = [] }) {
  if (!history.length) {
    return (
      <div className="glass-card p-6 h-72 flex items-center justify-center text-slate-500">
        Upload a project to see scan activity
      </div>
    );
  }

  const data = history;
  return (
    <div className="glass-card p-6">
      <h3 className="text-sm font-semibold text-slate-300 mb-4">Scans Over Time</h3>
      <ResponsiveContainer width="100%" height={260}>
        <LineChart data={history} margin={{ top: 5, right: 10, left: -20, bottom: 5 }}>
          <CartesianGrid stroke="rgba(255,255,255,0.05)" strokeDasharray="3 3" />
          <XAxis dataKey="date" tick={{ fill: "#94a3b8", fontSize: 11 }} />
          <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} allowDecimals={false} />
          <Tooltip
            contentStyle={{ background: "#111a2e", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 8 }}
          />
          <Line
            type="monotone"
            dataKey="findings"
            stroke="#3b82f6"
            strokeWidth={2}
            dot={{ fill: "#3b82f6", r: 4 }}
            activeDot={{ r: 6, fill: "#60a5fa" }}
            name="Findings"
          />
          <Line
            type="monotone"
            dataKey="scans"
            stroke="#4ade80"
            strokeWidth={2}
            dot={{ fill: "#4ade80", r: 4 }}
            name="Scans"
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
