import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { getBGradeEntries } from "../../services/firestore";
import { exportToExcel } from "../../utils/exportUtils";
import { BUILDINGS } from "../../data/constants";
import { format, subDays } from "date-fns";
import { Download, ChevronUp, ChevronDown, FileSpreadsheet } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";

export default function DailyReport() {
  const { t } = useLang();
  const toast = useToast();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [filteredEntries, setFilteredEntries] = useState([]);
  const [startDate, setStartDate] = useState(format(subDays(new Date(), 7), "yyyy-MM-dd"));
  const [endDate, setEndDate] = useState(format(new Date(), "yyyy-MM-dd"));
  const [buildingFilter, setBuildingFilter] = useState("");
  const [modelFilter, setModelFilter] = useState("");
  const [sortField, setSortField] = useState("date");
  const [sortDirection, setSortDirection] = useState("desc");

  useEffect(() => { loadData(); }, [startDate, endDate]);
  useEffect(() => { applyFilters(); }, [entries, buildingFilter, modelFilter, sortField, sortDirection]);

  const loadData = async () => {
    setLoading(true);
    try {
      const data = await getBGradeEntries({
        startDate: new Date(startDate),
        endDate: new Date(endDate),
      });
      setEntries(data);
    } catch {
      toast.error("Failed to load data");
    } finally {
      setLoading(false);
    }
  };

  const applyFilters = () => {
    let filtered = [...entries];
    if (buildingFilter) filtered = filtered.filter(e => e.building === buildingFilter);
    if (modelFilter) filtered = filtered.filter(e => e.modelCode?.toLowerCase().includes(modelFilter.toLowerCase()));

    filtered.sort((a, b) => {
      let aVal = a[sortField];
      let bVal = b[sortField];
      if (sortField === "date") {
        aVal = aVal?.toDate ? aVal.toDate() : new Date(aVal);
        bVal = bVal?.toDate ? bVal.toDate() : new Date(bVal);
      }
      if (aVal < bVal) return sortDirection === "asc" ? -1 : 1;
      if (aVal > bVal) return sortDirection === "asc" ? 1 : -1;
      return 0;
    });
    setFilteredEntries(filtered);
  };

  const handleSort = (field) => {
    if (sortField === field) {
      setSortDirection(d => d === "asc" ? "desc" : "asc");
    } else {
      setSortField(field);
      setSortDirection("asc");
    }
  };

  const exportCSV = () => {
    const headers = ["Date", "Building", "Line", "Model", "Defect", "Qty", "Decision", "FOB Cost"];
    const rows = filteredEntries.map(e => {
      const d = e.date?.toDate ? e.date.toDate() : new Date(e.date);
      return [
        format(d, "dd/MM/yyyy"), e.building, e.line, e.modelCode,
        e.defectNameEn, e.quantity, e.decision, (e.totalFobCost || 0).toFixed(2),
      ];
    });
    const csvContent = [headers, ...rows].map(row => row.join(",")).join("\n");
    const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = `bgrade_report_${startDate}_${endDate}.csv`;
    link.click();
    toast.success("CSV exported");
  };

  const handleExportExcel = () => {
    if (filteredEntries.length === 0) { toast.error(t("noData")); return; }
    exportToExcel(filteredEntries, `bgrade_report_${startDate}_${endDate}`);
    toast.success("Excel exported");
  };

  const SortIcon = ({ field }) => {
    if (sortField !== field) return null;
    return sortDirection === "asc" ? <ChevronUp size={14} /> : <ChevronDown size={14} />;
  };

  const totalQty = filteredEntries.reduce((s, e) => s + (e.quantity || 0), 0);
  const totalCost = filteredEntries.reduce((s, e) => s + (e.totalFobCost || 0), 0);

  const fmtDate = (d) => {
    const dt = d?.toDate ? d.toDate() : new Date(d);
    return format(dt, "dd/MM/yyyy");
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-xl font-bold text-white">{t("dailyReport")}</h2>
        <div className="flex gap-2">
          <button onClick={exportCSV} className="flex items-center gap-2 px-3 py-2 bg-gray-700 text-gray-300 rounded-lg hover:bg-gray-600 text-sm">
            <Download size={16} /> CSV
          </button>
          <button onClick={handleExportExcel} className="flex items-center gap-2 px-3 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 text-sm">
            <FileSpreadsheet size={16} /> Excel
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="grid grid-cols-1 sm:grid-cols-4 gap-4">
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("from")}</label>
            <input type="date" value={startDate} onChange={e => setStartDate(e.target.value)}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("to")}</label>
            <input type="date" value={endDate} onChange={e => setEndDate(e.target.value)}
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
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("model")}</label>
            <input type="text" value={modelFilter} onChange={e => setModelFilter(e.target.value)} placeholder={t("search")}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
          </div>
        </div>
      </div>

      {/* Summary */}
      <div className="grid grid-cols-3 gap-4">
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">Records</p>
          <p className="text-2xl font-bold text-white">{filteredEntries.length}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">{t("totalBGrade")}</p>
          <p className="text-2xl font-bold text-white">{totalQty.toLocaleString()}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">{t("fobCost")}</p>
          <p className="text-2xl font-bold text-green-400">${totalCost.toFixed(2)}</p>
        </div>
      </div>

      {/* Table */}
      {loading ? (
        <div className="py-12"><LoadingSpinner size="lg" /></div>
      ) : (
        <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="bg-gray-750 border-b border-gray-700">
                {[
                  { key: "date", label: t("date") },
                  { key: "building", label: t("building") },
                  { key: null, label: t("line") },
                  { key: "modelCode", label: t("model") },
                  { key: null, label: t("defect") },
                  { key: "quantity", label: t("qty"), right: true },
                  { key: null, label: t("decision") },
                  { key: null, label: "FOB Cost", right: true },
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
              {filteredEntries.length === 0 ? (
                <tr><td colSpan="8" className="px-4 py-8 text-center text-gray-500">{t("noData")}</td></tr>
              ) : (
                filteredEntries.map((entry, idx) => (
                  <tr key={entry.id || idx} className="border-b border-gray-700 hover:bg-gray-750">
                    <td className="px-4 py-3 text-gray-300">{fmtDate(entry.date)}</td>
                    <td className="px-4 py-3 text-gray-300">{entry.building}</td>
                    <td className="px-4 py-3 text-gray-300">{entry.line}</td>
                    <td className="px-4 py-3 text-white font-medium">{entry.modelCode}</td>
                    <td className="px-4 py-3 text-gray-400 text-xs">{entry.defectNameEn}</td>
                    <td className="px-4 py-3 text-right text-white font-semibold">{entry.quantity}</td>
                    <td className="px-4 py-3">
                      <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${
                        entry.decision === "CAN NOT REPAIR" ? "bg-red-900/50 text-red-400" :
                        entry.decision === "REPACKING" ? "bg-yellow-900/50 text-yellow-400" :
                        entry.decision === "CAN REPAIR" ? "bg-blue-900/50 text-blue-400" :
                        "bg-gray-700 text-gray-400"
                      }`}>
                        {entry.decision}
                      </span>
                    </td>
                    <td className="px-4 py-3 text-right text-green-400 font-medium">
                      ${(entry.totalFobCost || 0).toFixed(2)}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
