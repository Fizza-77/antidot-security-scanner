import { useState } from "react";
import { ChevronDown, ChevronUp, FileCode, MapPin } from "lucide-react";
import SeverityBadge from "./ui/SeverityBadge";
import { vulnerabilityCategory } from "../services/api";

const EXPLANATIONS = {
  "Eval Injection": "eval() executes arbitrary code and can lead to remote code execution.",
  "Command Injection": "Shell commands built from user input can be hijacked by attackers.",
  "SQL Injection": "Unsafe SQL string construction allows database manipulation.",
  "HTTP without TLS": "Plain HTTP transmits data without encryption.",
  "Deployment with Debug=True": "Debug mode exposes sensitive internals in production.",
  "No Certificate Validation": "Disabled SSL verification enables man-in-the-middle attacks.",
};

export default function FindingCard({ finding }) {
  const [expanded, setExpanded] = useState(false);
  const category = vulnerabilityCategory(finding.vulnerability);
  const explanation = EXPLANATIONS[category] || "This pattern may introduce security risks.";

  return (
    <div className="glass-card p-5 transition-all duration-300 hover:border-white/15 hover:shadow-glow group">
      <div className="flex items-start justify-between gap-4">
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-2 flex-wrap">
            <h4 className="font-semibold text-white">{category}</h4>
            <SeverityBadge severity={finding.severity} />
          </div>
          <div className="flex items-center gap-4 text-sm text-slate-400">
            <span className="flex items-center gap-1">
              <FileCode size={14} />
              {finding.file}
            </span>
            <span className="flex items-center gap-1">
              <MapPin size={14} />
              Line {finding.line}
            </span>
          </div>
        </div>
        <button
          onClick={() => setExpanded(!expanded)}
          className="p-1.5 rounded-lg text-slate-500 hover:text-white hover:bg-white/5 transition-colors"
          title="Toggle details"
        >
          {expanded ? <ChevronUp size={18} /> : <ChevronDown size={18} />}
        </button>
      </div>

      <pre className="mt-3 p-3 rounded-lg bg-black/30 border border-white/5 text-sm font-mono text-red-300 overflow-x-auto">
        {finding.code}
      </pre>

      {expanded && (
        <div className="mt-4 pt-4 border-t border-white/5 animate-fade-in">
          <p className="text-sm text-slate-400 leading-relaxed">{explanation}</p>
          <p className="text-xs text-slate-500 mt-2">
            Full: {finding.vulnerability}
          </p>
        </div>
      )}
    </div>
  );
}
