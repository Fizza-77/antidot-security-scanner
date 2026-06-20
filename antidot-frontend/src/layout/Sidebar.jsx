import { NavLink } from "react-router-dom";
import clsx from "clsx";
import { LayoutDashboard, FolderCode, AlertTriangle, Shield } from "lucide-react";

const NAV = [
  { to: "/", icon: LayoutDashboard, label: "Dashboard" },
  { to: "/explorer", icon: FolderCode, label: "Code Explorer" },
  { to: "/findings", icon: AlertTriangle, label: "Findings" },
];

export default function Sidebar() {
  return (
    <aside className="fixed left-0 top-0 h-screen w-60 bg-[#080f1a] border-r border-white/[0.06] flex flex-col z-40 transition-all duration-300">
      <div className="p-5 border-b border-white/[0.06]">
        <div className="flex items-center gap-2.5">
          <span className="text-2xl">🛡️</span>
          <div>
            <h1 className="text-lg font-extrabold text-white tracking-wide">ANTIDOT</h1>
            <p className="text-[10px] text-slate-500 uppercase tracking-widest">Security Scanner</p>
          </div>
        </div>
      </div>

      <nav className="flex-1 p-3 space-y-1">
        {NAV.map(({ to, icon: Icon, label }) => (
          <NavLink
            key={to}
            to={to}
            end={to === "/"}
            className={({ isActive }) =>
              clsx("nav-item", isActive && "nav-item-active")
            }
          >
            <Icon size={18} />
            {label}
          </NavLink>
        ))}
      </nav>

      <div className="p-4 border-t border-white/[0.06]">
        <div className="flex items-center gap-2 text-xs text-slate-500">
          <Shield size={14} className="text-green-500" />
          <span>Scanner active</span>
        </div>
      </div>
    </aside>
  );
}
