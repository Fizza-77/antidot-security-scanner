import { vulnerabilityCategory } from "../services/api";

export const ANTIPATTERNS = [
  {
    id: "Eval Injection",
    name: "Eval Injection",
    icon: "⚡",
    defaultSeverity: "Critical",
    color: "#ff4d4d",
  },
  {
    id: "Command Injection",
    name: "Command Injection",
    icon: "💻",
    defaultSeverity: "Critical",
    color: "#ff4d4d",
  },
  {
    id: "SQL Injection",
    name: "SQL Injection",
    icon: "🗄️",
    defaultSeverity: "Critical",
    color: "#ff4d4d",
  },
  {
    id: "HTTP without TLS",
    name: "HTTP without TLS",
    icon: "🔓",
    defaultSeverity: "Medium",
    color: "#ffd24d",
  },
  {
    id: "Deployment with Debug=True",
    name: "Debug Mode Enabled",
    icon: "🐛",
    defaultSeverity: "Medium",
    color: "#ffd24d",
  },
  {
    id: "No Certificate Validation",
    name: "No Certificate Validation",
    icon: "📜",
    defaultSeverity: "High",
    color: "#ffa64d",
  },
];

const SEVERITY_RANK = { Critical: 4, High: 3, Medium: 2, Low: 1 };

export function matchAntipattern(finding, patternId) {
  const category = vulnerabilityCategory(finding?.vulnerability);
  if (category === patternId) return true;
  if (patternId === "Deployment with Debug=True" && category.includes("Debug")) return true;
  return (finding?.vulnerability || "").toLowerCase().includes(patternId.toLowerCase());
}

export function getPatternFindings(findings, patternId) {
  return (findings || []).filter((f) => matchAntipattern(f, patternId));
}

function highestSeverity(findings) {
  if (!findings.length) return null;
  return findings.reduce(
    (top, f) => (SEVERITY_RANK[f.severity] > SEVERITY_RANK[top] ? f.severity : top),
    findings[0].severity || "Low"
  );
}

/** Progress 0–100 driven by finding count and highest severity in category. */
export function progressForPattern(findings, defaultSeverity) {
  const count = findings.length;
  if (count === 0) return 0;

  const severity = highestSeverity(findings) || defaultSeverity;
  if (severity === "Critical") return Math.min(100, 80 + count * 4);
  if (severity === "High") return Math.min(70, 40 + count * 5);
  if (severity === "Medium") return Math.min(40, 10 + count * 6);
  return Math.min(25, 5 + count * 4);
}

export function progressColor(progress, severity) {
  if (progress === 0) return "#22c55e";
  if (severity === "Critical" || progress >= 80) return "#ff4d4d";
  if (severity === "High" || progress >= 50) return "#ffa64d";
  return "#ffd24d";
}

export function buildAntipatternStats(findings) {
  return ANTIPATTERNS.map((pattern) => {
    const matched = getPatternFindings(findings, pattern.id);
    const severity = highestSeverity(matched) || pattern.defaultSeverity;
    const progress = progressForPattern(matched, pattern.defaultSeverity);
    return {
      ...pattern,
      count: matched.length,
      severity,
      progress,
      barColor: progressColor(progress, severity),
    };
  });
}
