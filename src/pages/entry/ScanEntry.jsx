import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { saveDailyScan, getBGradeEntries } from "../../services/firestore";
import { BUILDINGS, LINES, KPI_TARGET } from "../../data/constants";
import { Save } from "lucide-react";
import { format } from "date-fns";

export default function ScanEntry() {
  const { t } = useLang();
  const toast = useToast();
  const [date, setDate] = useState(format(new Date(), "yyyy-MM-dd"));
  const [building, setBuilding] = useState("");
  const [line, setLine] = useState("");
  const [scanQty, setScanQty] = useState("");
  const [todayBGrade, setTodayBGrade] = useState(0);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    if (!building || !date) return;
    const d = new Date(date);
    const start = new Date(d); start.setHours(0, 0, 0, 0);
    const end = new Date(d); end.setHours(23, 59, 59, 999);
    getBGradeEntries({ startDate: start, endDate: end, buildings: [building] })
      .then(entries => {
        setTodayBGrade(entries.reduce((s, e) => s + (e.quantity || 0), 0));
      }).catch(() => {});
  }, [building, date]);

  const pct = scanQty > 0 ? ((todayBGrade / parseInt(scanQty)) * 100).toFixed(3) : "0.000";
  const isExceed = parseFloat(pct) > KPI_TARGET * 100;
  const lines = building ? LINES[building] || [] : [];

  const handleSave = async () => {
    if (!building || !line || !scanQty) { toast.error("Fill all fields"); return; }
    setSaving(true);
    try {
      await saveDailyScan({ date: new Date(date), building, line, scanQty: parseInt(scanQty) });
      toast.success(t("saveSuccess"));
      setScanQty("");
    } catch {
      toast.error(t("saveError"));
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="max-w-lg mx-auto space-y-6">
      <h2 className="text-xl font-bold text-white">{t("scanEntry")}</h2>

      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 space-y-4">
        <div>
          <label className="block text-xs text-gray-400 mb-1">{t("date")}</label>
          <input type="date" value={date} onChange={e => setDate(e.target.value)}
            className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
        </div>
        <div>
          <label className="block text-xs text-gray-400 mb-1">{t("building")}</label>
          <select value={building} onChange={e => { setBuilding(e.target.value); setLine(""); }}
            className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
            <option value="">--</option>
            {BUILDINGS.map(b => <option key={b} value={b}>{b}</option>)}
          </select>
        </div>
        <div>
          <label className="block text-xs text-gray-400 mb-1">{t("line")}</label>
          <select value={line} onChange={e => setLine(e.target.value)}
            className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
            <option value="">--</option>
            {lines.map(l => <option key={l} value={l}>{l}</option>)}
          </select>
        </div>
        <div>
          <label className="block text-xs text-gray-400 mb-1">{t("scanQty")}</label>
          <input type="number" min="0" value={scanQty} onChange={e => setScanQty(e.target.value)}
            className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
        </div>

        {/* Preview */}
        {building && scanQty > 0 && (
          <div className={`rounded-lg p-4 border ${isExceed ? "bg-red-900/30 border-red-500" : "bg-green-900/30 border-green-500"}`}>
            <p className="text-sm text-gray-300">
              B-Grade {todayBGrade} / Scan {scanQty} = <span className={`font-bold text-lg ${isExceed ? "text-red-400" : "text-green-400"}`}>{pct}%</span>
            </p>
          </div>
        )}

        <button onClick={handleSave} disabled={saving}
          className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors disabled:opacity-50">
          <Save size={18} /> {saving ? t("loading") : t("save")}
        </button>
      </div>
    </div>
  );
}
