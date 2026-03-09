import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { getBGradeEntries } from "../../services/firestore";
import { BUILDINGS } from "../../data/constants";
import { doc, updateDoc, serverTimestamp } from "firebase/firestore";
import { db } from "../../services/firebase";
import { format, startOfMonth, endOfMonth } from "date-fns";
import { Clock, CheckCircle, PlayCircle } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";

const STATUS_OPTIONS = [
  { value: "PENDING", label: "Pending", icon: Clock, color: "bg-yellow-900/50 text-yellow-400" },
  { value: "IN_PROGRESS", label: "In Progress", icon: PlayCircle, color: "bg-blue-900/50 text-blue-400" },
  { value: "COMPLETED", label: "Completed", icon: CheckCircle, color: "bg-green-900/50 text-green-400" },
];

export default function RepackingTracker() {
  const { t } = useLang();
  const toast = useToast();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [monthFilter, setMonthFilter] = useState(format(new Date(), "yyyy-MM"));
  const [buildingFilter, setBuildingFilter] = useState("");
  const [statusFilter, setStatusFilter] = useState("");

  useEffect(() => { loadData(); }, [monthFilter]);

  const loadData = async () => {
    setLoading(true);
    try {
      const [year, month] = monthFilter.split("-").map(Number);
      const startDate = startOfMonth(new Date(year, month - 1));
      const endDate = endOfMonth(new Date(year, month - 1));
      const data = await getBGradeEntries({ startDate, endDate });
      const repacking = data
        .filter(e => e.decision === "REPACKING")
        .map(e => ({ ...e, repackingStatus: e.repackingStatus || "PENDING" }));
      setEntries(repacking);
    } catch {
      toast.error("Failed to load data");
    } finally {
      setLoading(false);
    }
  };

  const handleStatusChange = async (entryId, newStatus) => {
    try {
      await updateDoc(doc(db, "bgrade_entries", entryId), {
        repackingStatus: newStatus,
        updatedAt: serverTimestamp(),
      });
      setEntries(prev => prev.map(e => e.id === entryId ? { ...e, repackingStatus: newStatus } : e));
      toast.success(`Status → ${newStatus}`);
    } catch {
      toast.error("Failed to update");
    }
  };

  const filtered = entries.filter(e => {
    if (buildingFilter && e.building !== buildingFilter) return false;
    if (statusFilter && e.repackingStatus !== statusFilter) return false;
    return true;
  });

  const statusCounts = {
    PENDING: entries.filter(e => e.repackingStatus === "PENDING").length,
    IN_PROGRESS: entries.filter(e => e.repackingStatus === "IN_PROGRESS").length,
    COMPLETED: entries.filter(e => e.repackingStatus === "COMPLETED").length,
  };

  const fmtDate = (d) => {
    const dt = d?.toDate ? d.toDate() : new Date(d);
    return format(dt, "dd/MM/yyyy");
  };

  if (loading) return <div className="py-12"><LoadingSpinner size="lg" /></div>;

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-bold text-white">{t("repacking")}</h2>

      {/* Status Summary */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        {STATUS_OPTIONS.map(s => {
          const Icon = s.icon;
          const colors = s.value === "PENDING" ? "text-yellow-400 bg-yellow-900/30" :
                         s.value === "IN_PROGRESS" ? "text-blue-400 bg-blue-900/30" :
                         "text-green-400 bg-green-900/30";
          const textColor = s.value === "PENDING" ? "text-yellow-400" :
                            s.value === "IN_PROGRESS" ? "text-blue-400" : "text-green-400";
          return (
            <div key={s.value} className="bg-gray-800 rounded-xl p-4 border border-gray-700 flex items-center gap-4">
              <div className={`p-3 rounded-lg ${colors}`}><Icon size={24} /></div>
              <div>
                <p className="text-xs text-gray-400">{s.label}</p>
                <p className={`text-2xl font-bold ${textColor}`}>{statusCounts[s.value]}</p>
              </div>
            </div>
          );
        })}
      </div>

      {/* Filters */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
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
          <div>
            <label className="block text-xs text-gray-400 mb-1">{t("status")}</label>
            <select value={statusFilter} onChange={e => setStatusFilter(e.target.value)}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
              <option value="">{t("all")}</option>
              {STATUS_OPTIONS.map(s => <option key={s.value} value={s.value}>{s.label}</option>)}
            </select>
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-gray-700">
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("date")}</th>
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("model")}</th>
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("poNo")}</th>
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("building")}</th>
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("line")}</th>
              <th className="px-4 py-3 text-right text-gray-400 font-semibold">{t("qty")}</th>
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("defect")}</th>
              <th className="px-4 py-3 text-center text-gray-400 font-semibold">{t("status")}</th>
            </tr>
          </thead>
          <tbody>
            {filtered.length === 0 ? (
              <tr><td colSpan="8" className="px-4 py-8 text-center text-gray-500">{t("noData")}</td></tr>
            ) : (
              filtered.map(entry => {
                const current = STATUS_OPTIONS.find(s => s.value === entry.repackingStatus);
                return (
                  <tr key={entry.id} className="border-b border-gray-700 hover:bg-gray-750">
                    <td className="px-4 py-3 text-gray-300">{fmtDate(entry.date)}</td>
                    <td className="px-4 py-3 text-white font-medium">{entry.modelCode}</td>
                    <td className="px-4 py-3 text-gray-300">{entry.poNo}</td>
                    <td className="px-4 py-3 text-gray-300">{entry.building}</td>
                    <td className="px-4 py-3 text-gray-300">{entry.line}</td>
                    <td className="px-4 py-3 text-right text-white font-semibold">{entry.quantity}</td>
                    <td className="px-4 py-3 text-gray-400 text-xs">{entry.defectNameEn}</td>
                    <td className="px-4 py-3">
                      <select value={entry.repackingStatus} onChange={e => handleStatusChange(entry.id, e.target.value)}
                        className={`px-3 py-1.5 rounded-full text-xs font-medium border-0 cursor-pointer ${current?.color || "bg-gray-700 text-gray-400"}`}>
                        {STATUS_OPTIONS.map(s => <option key={s.value} value={s.value}>{s.label}</option>)}
                      </select>
                    </td>
                  </tr>
                );
              })
            )}
          </tbody>
        </table>
      </div>

      <div className="text-right text-xs text-gray-500">
        {filtered.length} / {entries.length} entries | Total: {filtered.reduce((s, e) => s + (e.quantity || 0), 0)} {t("pairs")}
      </div>
    </div>
  );
}
