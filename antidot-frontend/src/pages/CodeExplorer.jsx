import { useState, useEffect, useMemo } from "react";
import { useFiles, useFileContent, useScanResults } from "../hooks/useScan";
import FileTree from "../components/FileTree";
import CodeEditor from "../components/CodeEditor";
import SeverityBadge from "../components/ui/SeverityBadge";
import { vulnerabilityCategory } from "../services/api";

export default function CodeExplorer() {
  const { data: scanData } = useScanResults();
  const { data: filesFromApi, isLoading: filesLoading } = useFiles();
  const [selectedFile, setSelectedFile] = useState(null);
  const [highlightLine, setHighlightLine] = useState(null);

  const fileList = useMemo(() => {
    if (filesFromApi?.length) return filesFromApi;
    if (scanData?.files?.length) return scanData.files;
    return [];
  }, [filesFromApi, scanData?.files]);

  const { data: fileData, isLoading: contentLoading, isError } = useFileContent(selectedFile);

  const findings = fileData?.findings || fileData?.vulnerabilities || [];

  useEffect(() => {
    if (fileList.length === 0) {
      setSelectedFile(null);
      setHighlightLine(null);
      return;
    }

    const ids = fileList.map((f) => f.id || f.path);
    if (!selectedFile || !ids.includes(selectedFile)) {
      setSelectedFile(ids[0]);
      setHighlightLine(null);
    }
  }, [fileList, selectedFile]);

  const loading = filesLoading && fileList.length === 0;

  return (
    <div className="h-[calc(100vh-7rem)] flex gap-4">
      {/* Left: File tree */}
      <div className="w-72 shrink-0 glass-card overflow-hidden flex flex-col">
        <FileTree
          files={fileList}
          selected={selectedFile}
          onSelect={(id) => {
            setSelectedFile(id);
            setHighlightLine(null);
          }}
          loading={loading}
        />
      </div>

      {/* Right: Monaco editor */}
      <div className="flex-1 flex flex-col glass-card overflow-hidden min-w-0">
        <div className="px-4 py-3 border-b border-white/[0.06] flex items-center justify-between">
          <div>
            <p className="text-sm font-semibold text-white font-mono">
              {selectedFile || "No file selected"}
            </p>
            {selectedFile && (
              <p className="text-xs text-slate-500 mt-0.5">
                {findings.length} issue{findings.length !== 1 ? "s" : ""} detected
              </p>
            )}
          </div>
        </div>

        <div className="flex-1 min-h-0">
          {!selectedFile ? (
            <div className="h-full flex items-center justify-center text-slate-500">
              Upload Python files to explore source code
            </div>
          ) : contentLoading ? (
            <div className="h-full flex items-center justify-center text-slate-500">
              Loading source...
            </div>
          ) : isError ? (
            <div className="h-full flex items-center justify-center text-red-400">
              Could not load file. Try uploading again.
            </div>
          ) : (
            <CodeEditor
              content={fileData?.content}
              findings={findings}
              highlightLine={highlightLine}
            />
          )}
        </div>

        {findings.length > 0 && (
          <div className="border-t border-white/[0.06] p-3 max-h-36 overflow-y-auto">
            <p className="text-xs font-semibold text-slate-500 uppercase mb-2">Findings in file</p>
            <div className="flex flex-wrap gap-2">
              {findings.map((f, i) => (
                <button
                  key={i}
                  onClick={() => setHighlightLine(f.line)}
                  className="flex items-center gap-2 px-2.5 py-1 rounded-lg bg-red-500/10 border border-red-500/20 text-xs text-red-300 hover:bg-red-500/20 transition-colors"
                  title={f.vulnerability}
                >
                  <SeverityBadge severity={f.severity} />
                  <span>L{f.line}</span>
                  <span className="text-slate-400 truncate max-w-[120px]">
                    {vulnerabilityCategory(f.vulnerability)}
                  </span>
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
