import { Upload } from "lucide-react";

export default function TopBar({ projectName = "No project", onUpload, uploading = false }) {
  return (
    <header className="h-14 border-b border-white/[0.06] bg-antidot-bg/80 backdrop-blur-xl flex items-center justify-between px-6 sticky top-0 z-30">
      <div>
        <p className="text-xs text-slate-500 uppercase tracking-wider">Project</p>
        <p className="text-sm font-semibold text-white">{projectName}</p>
      </div>

      <div className="flex items-center gap-3">
        <label className={`flex items-center gap-2 px-4 py-2 rounded-lg text-white text-sm font-semibold cursor-pointer transition-all duration-200 ${
          uploading ? "bg-blue-400 cursor-wait" : "bg-blue-600 hover:bg-blue-500 hover:shadow-glow"
        }`}>
          <Upload size={16} />
          {uploading ? "Scanning..." : "Upload Files"}
          <input
            type="file"
            multiple
            accept=".py,.zip"
            className="hidden"
            onChange={(e) => {
              if (e.target.files?.length) onUpload?.(Array.from(e.target.files));
              e.target.value = "";
            }}
          />
        </label>
      </div>
    </header>
  );
}
