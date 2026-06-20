import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const client = axios.create({
  baseURL: API_URL,
  timeout: 30000,
});

export const api = {
  /** GET /scan/results */
  async getScanResults() {
    const { data } = await client.get("/scan/results");
    return data;
  },

  /** GET /summary */
  async getSummary() {
    const { data } = await client.get("/summary");
    return data;
  },

  /** POST /scan/upload */
  async uploadScan(files) {
    const form = new FormData();
    for (const file of files) {
      form.append("files", file);
    }
    const { data } = await client.post("/scan/upload", form, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return data;
  },

  /** GET /files */
  async getFiles() {
    const { data } = await client.get("/files");
    return data;
  },

  /** GET /file/{path} */
  async getFile(fileId) {
    const path = String(fileId).replace(/\\/g, "/");
    const encoded = path.split("/").map(encodeURIComponent).join("/");
    const { data } = await client.get(`/file/${encoded}`);
    return data;
  },
};

export function vulnerabilityCategory(vulnerability) {
  if (!vulnerability) return "Unknown";
  const idx = vulnerability.indexOf(":");
  return idx > -1 ? vulnerability.slice(0, idx).trim() : vulnerability;
}

export function groupFindingsBySeverity(findings) {
  const order = ["Critical", "High", "Medium", "Low"];
  const grouped = { Critical: [], High: [], Medium: [], Low: [] };
  for (const f of findings || []) {
    const sev = f.severity || "Low";
    grouped[sev] = grouped[sev] || [];
    grouped[sev].push(f);
  }
  return order
    .map((s) => ({ severity: s, items: grouped[s] || [] }))
    .filter((g) => g.items.length);
}

export function computeSecurityScore(findings) {
  if (!findings?.length) return 100;
  const weights = { Critical: 15, High: 8, Medium: 4, Low: 2 };
  const penalty = findings.reduce(
    (sum, f) => sum + (weights[f.severity] ?? weights.Low),
    0
  );
  return Math.max(0, Math.min(100, 100 - penalty));
}

export function resolveSecurityScore(data) {
  if (!data?.scanned_at) return null;
  return computeSecurityScore(data?.findings || []);
}

export default api;
