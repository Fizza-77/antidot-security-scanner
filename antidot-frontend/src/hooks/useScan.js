import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import api, { computeSecurityScore } from "../services/api";

export const QUERY_KEYS = {
  scanResults: ["scan", "results"],
  files: ["files"],
  file: (id) => ["file", id],
};

export function useScanResults() {
  return useQuery({
    queryKey: QUERY_KEYS.scanResults,
    queryFn: () => api.getScanResults(),
    staleTime: 30_000,
  });
}

export function useFiles() {
  return useQuery({
    queryKey: QUERY_KEYS.files,
    queryFn: async () => {
      const data = await api.getFiles();
      return data.files || data;
    },
    staleTime: 30_000,
  });
}

export function useFileContent(fileId) {
  return useQuery({
    queryKey: QUERY_KEYS.file(fileId),
    queryFn: () => api.getFile(fileId),
    enabled: !!fileId,
  });
}

function buildScanCachePayload(result) {
  const files = result?.files || [];
  const findings = result?.findings || [];
  return {
    ...result,
    files,
    security_score: result?.security_score ?? computeSecurityScore(findings),
    scan_history: [
      {
        date: "Today",
        scans: 1,
        findings: result?.summary?.total ?? findings.length,
      },
    ],
  };
}

export function useUploadScan() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (files) => api.uploadScan(files),
    onSuccess: (result) => {
      const payload = buildScanCachePayload(result);
      queryClient.setQueryData(QUERY_KEYS.scanResults, payload);
      queryClient.setQueryData(QUERY_KEYS.files, payload.files);
      queryClient.invalidateQueries({ queryKey: ["file"] });
    },
  });
}
