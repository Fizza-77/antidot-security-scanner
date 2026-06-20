import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from "recharts";
import { vulnerabilityCategory } from "../../services/api";

const COLORS = ["#ff4d4d", "#ffa64d", "#ffd24d", "#3b82f6", "#a855f7", "#4ade80"];

export default function VulnBarChart({ findings }) {
  const counts = {};
  for (const f of findings) {
    const type = vulnerabilityCategory(f.vulnerability);
    counts[type] = (counts[type] || 0) + 1;
  }
  const data = Object.entries(counts).map(([name, count]) => ({ name, count }));

  if (!data.length) {
    return (
      <div className="glass-card p-6 h-72 flex items-center justify-center text-slate-500">
        No vulnerability data
      </div>
    );
  }

  return (
    <div className="glass-card p-6">
      <h3 className="text-sm font-semibold text-slate-300 mb-4">Vulnerabilities by Type</h3>
      <ResponsiveContainer width="100%" height={260}>
        <BarChart data={data} margin={{ top: 5, right: 5, left: -20, bottom: 5 }}>
          <XAxis dataKey="name" tick={{ fill: "#94a3b8", fontSize: 11 }} angle={-20} textAnchor="end" height={60} />
          <YAxis tick={{ fill: "#94a3b8", fontSize: 11 }} allowDecimals={false} />
          <Tooltip
            contentStyle={{ background: "#111a2e", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 8 }}
            labelStyle={{ color: "#e2e8f0" }}
          />
          <Bar dataKey="count" radius={[6, 6, 0, 0]}>
            {data.map((_, i) => (
              <Cell key={i} fill={COLORS[i % COLORS.length]} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
