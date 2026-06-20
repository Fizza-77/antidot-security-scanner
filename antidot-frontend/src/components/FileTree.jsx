import clsx from "clsx";
import { FileCode, Folder, ChevronRight, ChevronDown } from "lucide-react";
import { useState } from "react";

function FileItem({ file, selected, onSelect }) {
  const icon = file.hasVuln || file.count > 0 ? "🔴" : "🟢";
  return (
    <button
      onClick={() => onSelect(file.id || file.path)}
      className={clsx(
        "w-full flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-mono transition-all duration-200 text-left",
        selected
          ? "bg-blue-500/15 text-blue-300 border border-blue-500/25"
          : "text-slate-400 hover:bg-white/5 hover:text-slate-200"
      )}
    >
      <span>{icon}</span>
      <span className="flex-1 truncate">{file.name}</span>
      <span className={clsx("text-xs", file.count > 0 ? "text-red-400" : "text-green-500")}>
        ({file.count ?? 0})
      </span>
    </button>
  );
}

function FolderNode({ name, children, defaultOpen = true }) {
  const [open, setOpen] = useState(defaultOpen);
  return (
    <div className="mb-1">
      <button
        onClick={() => setOpen(!open)}
        className="flex items-center gap-1.5 px-2 py-1.5 text-xs font-semibold text-slate-500 uppercase tracking-wider hover:text-slate-300 w-full"
      >
        {open ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
        <Folder size={14} />
        {name}/
      </button>
      {open && <div className="ml-3 border-l border-white/5 pl-2">{children}</div>}
    </div>
  );
}

function buildTree(files) {
  const root = { dirs: {}, files: [] };
  for (const file of files) {
    const parts = (file.path || file.name).split("/");
    let node = root;
    for (let i = 0; i < parts.length - 1; i++) {
      node.dirs[parts[i]] = node.dirs[parts[i]] || { dirs: {}, files: [] };
      node = node.dirs[parts[i]];
    }
    node.files.push(file);
  }
  return root;
}

function TreeLevel({ node, selected, onSelect, depth = 0 }) {
  return (
    <>
      {Object.entries(node.dirs)
        .sort(([a], [b]) => a.localeCompare(b))
        .map(([name, sub]) => (
          <FolderNode key={name} name={name}>
            <TreeLevel node={sub} selected={selected} onSelect={onSelect} depth={depth + 1} />
          </FolderNode>
        ))}
      {node.files
        .sort((a, b) => a.name.localeCompare(b.name))
        .map((file) => (
          <FileItem
            key={file.id || file.path}
            file={file}
            selected={selected === (file.id || file.path)}
            onSelect={onSelect}
          />
        ))}
    </>
  );
}

export default function FileTree({ files, selected, onSelect, loading }) {
  if (loading) {
    return (
      <div className="p-4 space-y-2">
        {[1, 2, 3, 4].map((i) => (
          <div key={i} className="h-8 bg-white/5 rounded-lg animate-pulse" />
        ))}
      </div>
    );
  }

  const tree = buildTree(files || []);

  return (
    <div className="h-full overflow-y-auto p-3">
      <div className="flex items-center gap-2 px-2 mb-3 text-xs font-semibold text-slate-500 uppercase tracking-wider">
        <FileCode size={14} />
        Explorer
      </div>
      {!files?.length ? (
        <p className="text-sm text-slate-500 px-2">No files scanned</p>
      ) : (
        <TreeLevel node={tree} selected={selected} onSelect={onSelect} />
      )}
    </div>
  );
}
