import { useState, useEffect, useMemo } from "react";
import { useLang } from "../../contexts/LangContext";
import { getBGradeEntries, getDailyScans } from "../../services/firestore";
import { BUILDINGS, LINES, KPI_TARGET } from "../../data/constants";
import { startOfYear, endOfYear } from "date-fns";
import LoadingSpinner from "../../components/common/LoadingSpinner";

export default function LineHeatmap() {
  const { t } = useLang();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [scans, setScans] = useState([]);
  const [year, setYear] = useState(new Date().getFullYear());
  const [buildingFilter, setBuildingFilter] = useState("RG A");
  const [hoveredCell, setHoveredCell] = useState(null);

  useEffect(() => { loadData(); }, [year]);

  const loadData = async () => {
    setLoading(true);
    try {
      const startDate = startOfYear(new Date(year, 0, 1));
      const endDate = endOfYear(new Date(year, 0, 1));
      const [e, s] = await Promise.all([
        getBGradeEntries({ startDate, endDate }),
        getDailyScans({ startDate, endDate }),
      ]);
      setEntries(e);
      setScans(s);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  };

  const lines = LINES[buildingFilter] || [];
  const weeks = Array.from({ length: 12 }, (_, i) => `W${String(i + 1).padStart(2, "0")}`);

  const heatmapData = useMemo(() => {
    const data = {};
    lines.forEach(line => {
      data[line] = {};
      weeks.forEach(week => {
        const weekEntries = entries.filter(e =>
          e.building === buildingFilter && e.line === line && e.week === week
        );
        const weekScans = scans.filter(s => s.building === buildingFilter);
        const bgradeQty = weekEntries.reduce((s, e) => s + (e.quantity || 0), 0);
        const productionQty = weekScans.reduce((s, e) => s + (e.scanQty || 0), 0) / (lines.length || 1);
        const percentage = productionQty > 0 ? (bgradeQty / productionQty) * 100 : 0;
        data[line][week] = { bgradeQty, percentage, productionQty: Math.round(productionQty) };
      });
    });
    return data;
  }, [entries, scans, buildingFilter, lines, weeks]);

  const getCellColor = (pct) => {
    if (pct === 0) return "bg-gray-700";
    if (pct < KPI_TARGET * 50) return "bg-green-600";   // < 0.05%
    if (pct < KPI_TARGET * 100) return "bg-yellow-500";  // < 0.10%
    return "bg-red-500";
  };

  if (loading) return <div className="py-12"><LoadingSpinner size="lg" /></div>;

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-bold text-white">{t("lineHeatmap")}</h2>

      {/* Legend */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <h4 className="text-sm font-semibold text-gray-300 mb-3">Legend (% B-Grade Rate)</h4>
        <div className="flex flex-wrap gap-4 text-sm">
          {[
            { color: "bg-gray-700", label: "No data" },
            { color: "bg-green-600", label: "< 0.05% (Good)" },
            { color: "bg-yellow-500", label: "0.05% ~ 0.10% (Warning)" },
            { color: "bg-red-500", label: "> 0.10% (Critical)" },
          ].map(l => (
            <div key={l.label} className="flex items-center gap-2">
              <div className={`w-5 h-5 rounded ${l.color}`} />
              <span className="text-gray-400">{l.label}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Filters */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-xs text-gray-400 mb-1">Year</label>
            <select value={year} onChange={e => setYear(parseInt(e.target.value))}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
              {[2024, 2025, 2026].map(y => <option key={y} value={y}>{y}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("building")}</label>
            <select value={buildingFilter} onChange={e => setBuildingFilter(e.target.value)}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
              {BUILDINGS.map(b => <option key={b} value={b}>{b}</option>)}
            </select>
          </div>
        </div>
      </div>

      {/* Heatmap */}
      <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-x-auto">
        <div className="p-4 border-b border-gray-700">
          <h3 className="text-sm font-semibold text-white">{buildingFilter} - Line Performance by Week</h3>
        </div>

        {hoveredCell && (
          <div className="fixed z-50 bg-gray-900 text-white px-3 py-2 rounded-lg text-xs shadow-lg border border-gray-700"
            style={{ left: hoveredCell.x + 10, top: hoveredCell.y + 10 }}>
            <div className="font-semibold">{hoveredCell.line} - {hoveredCell.week}</div>
            <div>B-Grade: {hoveredCell.data.bgradeQty} {t("pairs")}</div>
            <div>Rate: {hoveredCell.data.percentage.toFixed(3)}%</div>
          </div>
        )}

        <table className="w-full">
          <thead>
            <tr>
              <th className="px-3 py-2 text-left font-semibold text-gray-400 bg-gray-750 sticky left-0">{t("line")}</th>
              {weeks.map(w => (
                <th key={w} className="px-3 py-2 text-center font-semibold text-gray-400 bg-gray-750 min-w-[56px] text-xs">{w}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {lines.map(line => (
              <tr key={line} className="border-b border-gray-700">
                <td className="px-3 py-2 font-medium text-gray-300 bg-gray-750 sticky left-0 text-sm">{line}</td>
                {weeks.map(week => {
                  const cell = heatmapData[line]?.[week] || { bgradeQty: 0, percentage: 0 };
                  return (
                    <td key={week}
                      className={`px-3 py-2 text-center cursor-pointer transition-all hover:ring-2 hover:ring-white/30 ${getCellColor(cell.percentage)}`}
                      onMouseEnter={e => setHoveredCell({ line, week, data: cell, x: e.clientX, y: e.clientY })}
                      onMouseLeave={() => setHoveredCell(null)}>
                      <span className="text-xs font-medium text-white">
                        {cell.bgradeQty > 0 ? cell.bgradeQty : "-"}
                      </span>
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Line Summary */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
        {lines.map(line => {
          const total = Object.values(heatmapData[line] || {}).reduce((s, d) => s + d.bgradeQty, 0);
          return (
            <div key={line} className="bg-gray-800 rounded-xl p-3 border border-gray-700 text-center">
              <p className="text-xs text-gray-400">{line}</p>
              <p className="text-lg font-bold text-white">{total}</p>
              <p className="text-xs text-gray-500">YTD</p>
            </div>
          );
        })}
      </div>
    </div>
  );
}
