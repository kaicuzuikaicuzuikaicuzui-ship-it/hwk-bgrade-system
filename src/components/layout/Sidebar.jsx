import { NavLink } from "react-router-dom";
import { useLang } from "../../contexts/LangContext";
import {
  LayoutDashboard, FileInput, ScanLine, FileText, DollarSign,
  Package, BarChart3, TrendingUp, Grid3X3, FileSpreadsheet,
  Settings, X
} from "lucide-react";

const menuSections = [
  {
    labelKey: "dashboard",
    items: [
      { path: "/dashboard", icon: LayoutDashboard, labelKey: "dashboard" },
    ],
  },
  {
    labelKey: "dataEntry",
    items: [
      { path: "/entry", icon: FileInput, labelKey: "entry" },
      { path: "/scan-entry", icon: ScanLine, labelKey: "scanEntry" },
    ],
  },
  {
    labelKey: "reports",
    items: [
      { path: "/report/daily", icon: FileText, labelKey: "dailyReport" },
      { path: "/report/cost", icon: DollarSign, labelKey: "costReport" },
      { path: "/repacking", icon: Package, labelKey: "repacking" },
      { path: "/reports/generate", icon: FileSpreadsheet, labelKey: "reportGen" },
    ],
  },
  {
    labelKey: "analytics",
    items: [
      { path: "/analytics/pareto", icon: BarChart3, labelKey: "pareto" },
      { path: "/analytics/models", icon: TrendingUp, labelKey: "modelPerf" },
      { path: "/analytics/heatmap", icon: Grid3X3, labelKey: "lineHeatmap" },
    ],
  },
  {
    labelKey: "admin",
    items: [
      { path: "/admin/models", icon: Settings, labelKey: "modelMgmt" },
    ],
  },
];

export default function Sidebar({ isOpen, onClose }) {
  const { t } = useLang();

  return (
    <>
      {isOpen && (
        <div className="fixed inset-0 bg-black/60 z-40 lg:hidden" onClick={onClose} />
      )}
      <aside
        className={`fixed top-0 left-0 z-50 h-full w-64 bg-gray-800 text-white transform transition-transform duration-300
          lg:translate-x-0 lg:static lg:z-auto flex flex-col
          ${isOpen ? "translate-x-0" : "-translate-x-full"}`}
      >
        <div className="flex items-center justify-between p-4 border-b border-gray-700">
          <div>
            <h1 className="font-bold text-sm tracking-wide text-green-400">HWK B-GRADE</h1>
            <p className="text-[10px] text-gray-400">Quality System v3.0</p>
          </div>
          <button onClick={onClose} className="lg:hidden text-gray-400 hover:text-white">
            <X size={20} />
          </button>
        </div>

        <nav className="flex-1 p-3 overflow-y-auto">
          {menuSections.map((section, i) => (
            <div key={i} className="mb-3">
              <h3 className="text-[10px] font-semibold text-gray-500 uppercase tracking-wider mb-1 px-3">
                {t(section.labelKey)}
              </h3>
              <ul className="space-y-0.5">
                {section.items.map((item) => (
                  <li key={item.path}>
                    <NavLink
                      to={item.path}
                      onClick={onClose}
                      className={({ isActive }) =>
                        `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm relative transition-colors ${
                          isActive
                            ? "bg-green-600 text-white"
                            : "text-gray-400 hover:bg-gray-700 hover:text-white"
                        }`
                      }
                    >
                      {({ isActive }) => (
                        <>
                          {isActive && <span className="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-6 bg-green-400 rounded-r-full" />}
                          <item.icon size={18} />
                          <span>{t(item.labelKey)}</span>
                        </>
                      )}
                    </NavLink>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </nav>

        <div className="p-4 border-t border-gray-700">
          <div className="bg-gray-700 rounded-lg p-3">
            <p className="text-xs text-gray-400 mb-1">Target KPI</p>
            <span className="text-lg font-bold text-green-400">0.10%</span>
            <span className="text-xs text-gray-500 ml-2">B-Grade Rate</span>
          </div>
        </div>
      </aside>
    </>
  );
}
