import { useState, useEffect, useMemo, Fragment } from "react";
import { useLang } from "../../contexts/LangContext";
import { getBGradeEntries } from "../../services/firestore";
import { BUILDINGS } from "../../data/constants";
import { format, startOfMonth, endOfMonth } from "date-fns";
import { ChevronDown, ChevronUp, AlertTriangle } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";

export default function ModelPerformance() {
  const { t } = useLang();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [monthFilter, setMonthFilter] = useState(format(new Date(), "yyyy-MM"));
  const [buildingFilter, setBuildingFilter] = useState("");
  const [sortField, setSortField] = useState("quantity");
  const [sortDirection, setSortDirection] = useState("desc");
  const [expandedModel, setExpandedModel] = useState(null);

  useEffect(() => { loadData(); }, [monthFilter, buildingFilter]);

  const loadData = async () => {
    setLoading(true);
    try {
      const [year, month] = monthFilter.split("-").map(Number);
      const data = await getBGradeEntries({
        startDate: startOfMonth(new Date(year, month - 1)),
        endDate: endOfMonth(new Date(year, month - 1)),
        buildings: buildingFilter ? [buildingFilter] : [],
      });
      setEntries(data);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  };

  const modelData = useMemo(() => {
    const models = {};
    entries.forEach(e => {
      const model = e.modelCode || "Unknown";
      if (!models[model]) {
        models[model] = { model, quantity: 0, totalFobCost: 0, buildings: new Set(), defects: {}, entries: [] };
      }
      models[model].quantity += e.quantity || 0;
      models[model].totalFobCost += e.totalFobCost || 0;
      models[model].buildings.add(e.building);
      models[model].entries.push(e);
      const defect = e.defectNameEn || "Unknown";
      models[model].defects[defect] = (models[model].defects[defect] || 0) + (e.quantity || 0);
    });
    return Object.values(models).map(m => {
      const topDefect = Object.entries(m.defects).sort((a, b) => b[1] - a[1])[0];
      return {
        ...m, buildings: Array.from(m.buildings).join(", "),
        topDefect: topDefect ? topDefect[0] : "-",
        topDefectQty: topDefect ? topDefect[1] : 0,
      };
    });
  }, [entries]);

  const sortedData = useMemo(() => {
    return [...modelData].sort((a, b) => {
      let aV = a[sortField], bV = b[sortField];
      if (typeof aV === "string") { aV = aV.toLowerCase(); bV = bV.toLowerCase(); }
      return aV < bV ? (sortDirection === "asc" ? -1 : 1) : aV > bV ? (sortDirection === "asc" ? 1 : -1) : 0;
    });
  }, [modelData, sortField, sortDirection]);

  const handleSort = (field) => {
    if (sortField === field) setSortDirection(d => d === "asc" ? "desc" : "asc");
    else { setSortField(field); setSortDirection("desc"); }
  };

  const SortIcon = ({ field }) => {
    if (sortField !== field) return null;
    return sortDirection === "asc" ? <ChevronUp size={14} /> : <ChevronDown size={14} />;
  };

  const totalQty = entries.reduce((s, e) => s + (e.quantity || 0), 0);
  const totalCost = entries.reduce((s, e) => s + (e.totalFobCost || 0), 0);
  const highCount = sortedData.filter(m => m.quantity > 50).length;

  const fmtDate = (d) => {
    const dt = d?.toDate ? d.toDate() : new Date(d);
    return format(dt, "dd/MM");
  };

  if (loading) return <div className="py-12"><LoadingSpinner size="lg" /></div>;

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-bold text-white">{t("modelPerf")}</h2>

      {highCount > 0 && (
        <div className="bg-red-900/30 border border-red-700 rounded-xl p-4 flex items-center gap-3">
          <AlertTriangle className="text-red-400" size={20} />
          <span className="text-red-300"><strong>{highCount}</strong> models exceed 50 B-grade pairs</span>
        </div>
      )}

      {/* Filters */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("monthly")}</label>
            <input type="month" value={monthFilter} onChange={e => setMonthFilter(e.target.value)}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("building")}</label>
            <select value={buildingFilter} onChange={e => setBuildingFilter(e.target.value)}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
              <option value="">{t("all")}</option>
              {BUILDINGS.map(b => <option key={b} value={b}>{b}</option>)}
            </select>
          </div>
        </div>
      </div>

      {/* Summary */}
      <div className="grid grid-cols-3 gap-4">
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">Total Models</p>
          <p className="text-2xl font-bold text-white">{modelData.length}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">{t("totalBGrade")}</p>
          <p className="text-2xl font-bold text-white">{totalQty.toLocaleString()}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">FOB Cost</p>
          <p className="text-2xl font-bold text-green-400">${totalCost.toFixed(2)}</p>
        </div>
      </div>

      {/* Table */}
      <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-gray-700">
              {[
                { key: "model", label: t("model") },
                { key: "quantity", label: t("totalBGrade"), right: true },
                { key: null, label: "Top Defect" },
                { key: null, label: t("building") },
                { key: "totalFobCost", label: "FOB Cost", right: true },
                { key: null, label: "" },
              ].map((col, i) => (
                <th key={i}
                  className={`px-4 py-3 font-semibold text-gray-400 ${col.right ? "text-right" : "text-left"} ${col.key ? "cursor-pointer hover:text-gray-200" : ""}`}
                  onClick={col.key ? () => handleSort(col.key) : undefined}>
                  <div className={`flex items-center gap-1 ${col.right ? "justify-end" : ""}`}>
                    {col.label} {col.key && <SortIcon field={col.key} />}
                  </div>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {sortedData.length === 0 ? (
              <tr><td colSpan="6" className="px-4 py-8 text-center text-gray-500">{t("noData")}</td></tr>
            ) : (
              sortedData.map(m => (
                <Fragment key={m.model}>
                  <tr className={`border-b border-gray-700 cursor-pointer hover:bg-gray-750 ${m.quantity > 50 ? "bg-red-900/20" : ""}`}
                    onClick={() => setExpandedModel(expandedModel === m.model ? null : m.model)}>
                    <td className="px-4 py-3 font-medium text-white">
                      {m.quantity > 50 && <AlertTriangle className="inline text-red-400 mr-1" size={14} />}
                      {m.model}
                    </td>
                    <td className={`px-4 py-3 text-right font-semibold ${m.quantity > 50 ? "text-red-400" : "text-white"}`}>
                      {m.quantity}
                    </td>
                    <td className="px-4 py-3">
                      <span className="px-2 py-0.5 rounded-full text-xs bg-gray-700 text-gray-300">
                        {m.topDefect} ({m.topDefectQty})
                      </span>
                    </td>
                    <td className="px-4 py-3 text-gray-400 text-sm">{m.buildings}</td>
                    <td className="px-4 py-3 text-right text-green-400 font-medium">${m.totalFobCost.toFixed(2)}</td>
                    <td className="px-4 py-3">
                      {expandedModel === m.model ? <ChevronUp size={16} className="text-gray-400" /> : <ChevronDown size={16} className="text-gray-400" />}
                    </td>
                  </tr>
                  {expandedModel === m.model && (
                    <tr>
                      <td colSpan="6" className="bg-gray-750 px-6 py-4">
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                          <div>
                            <h4 className="font-semibold text-gray-300 mb-2">Defect Breakdown</h4>
                            <ul className="space-y-1 text-sm">
                              {Object.entries(m.defects).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([defect, qty]) => (
                                <li key={defect} className="flex justify-between text-gray-400">
                                  <span>{defect}</span><span className="font-medium text-white">{qty}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                          <div>
                            <h4 className="font-semibold text-gray-300 mb-2">Recent Entries</h4>
                            <ul className="space-y-1 text-sm">
                              {m.entries.slice(0, 5).map((e, i) => (
                                <li key={i} className="flex justify-between text-gray-400">
                                  <span>{fmtDate(e.date)} - {e.line}</span>
                                  <span className="text-white">{e.quantity} pcs</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        </div>
                      </td>
                    </tr>
                  )}
                </Fragment>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
