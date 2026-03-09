import { useState, useRef } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { getBGradeEntries, getDailyScans } from "../../services/firestore";
import { BUILDINGS, KPI_TARGET } from "../../data/constants";
import { exportReportToExcel } from "../../utils/exportUtils";
import { format, startOfMonth, endOfMonth, startOfWeek, endOfWeek, getISOWeek } from "date-fns";
import { FileText, Download, Printer, CheckCircle, XCircle, AlertTriangle } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";

const MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];

export default function ReportGenerator() {
  const { t } = useLang();
  const toast = useToast();
  const printRef = useRef();

  const [reportType, setReportType] = useState("monthly");
  const [selectedYear, setSelectedYear] = useState(new Date().getFullYear());
  const [selectedMonth, setSelectedMonth] = useState(new Date().getMonth());
  const [selectedWeek, setSelectedWeek] = useState(getISOWeek(new Date()));
  const [selectedBuildings, setSelectedBuildings] = useState([...BUILDINGS]);
  const [loading, setLoading] = useState(false);
  const [reportData, setReportData] = useState(null);

  const generateReport = async () => {
    setLoading(true);
    try {
      let startDate, endDate;
      if (reportType === "monthly") {
        startDate = startOfMonth(new Date(selectedYear, selectedMonth));
        endDate = endOfMonth(startDate);
      } else {
        const jan1 = new Date(selectedYear, 0, 1);
        const weekStart = new Date(jan1.getTime() + (selectedWeek - 1) * 7 * 86400000);
        startDate = startOfWeek(weekStart, { weekStartsOn: 1 });
        endDate = endOfWeek(weekStart, { weekStartsOn: 1 });
      }

      const [entries, scans] = await Promise.all([
        getBGradeEntries({ startDate, endDate, buildings: selectedBuildings }),
        getDailyScans({ startDate, endDate }),
      ]);

      const filteredScans = scans.filter(s => selectedBuildings.includes(s.building));

      const totalBGrade = entries.reduce((s, e) => s + (e.quantity || 0), 0);
      const totalProduction = filteredScans.reduce((s, e) => s + (e.scanQty || 0), 0);
      const totalFobCost = entries.reduce((s, e) => s + (e.totalFobCost || 0), 0);
      const percentage = totalProduction > 0 ? (totalBGrade / totalProduction) * 100 : 0;

      const byBuilding = {};
      selectedBuildings.forEach(b => {
        byBuilding[b] = {
          bgrade: entries.filter(e => e.building === b).reduce((s, e) => s + (e.quantity || 0), 0),
          production: filteredScans.filter(s => s.building === b).reduce((s, e) => s + (e.scanQty || 0), 0),
        };
      });

      const defectCounts = {};
      entries.forEach(e => {
        const name = e.defectNameEn || "Unknown";
        if (!defectCounts[name]) defectCounts[name] = { qty: 0, ctq: e.ctq };
        defectCounts[name].qty += e.quantity || 0;
      });
      const topDefects = Object.entries(defectCounts)
        .map(([name, d]) => ({ name, ...d }))
        .sort((a, b) => b.qty - a.qty)
        .slice(0, 10);

      const alerts = [];
      Object.entries(byBuilding).forEach(([building, d]) => {
        if (d.production > 0) {
          const pct = (d.bgrade / d.production) * 100;
          if (pct > KPI_TARGET * 100) {
            alerts.push({ building, percentage: pct.toFixed(3) });
          }
        }
      });

      const period = reportType === "monthly"
        ? `${MONTHS[selectedMonth]} ${selectedYear}`
        : `W${String(selectedWeek).padStart(2, "0")} ${selectedYear}`;

      setReportData({
        type: reportType, period, generatedAt: new Date(),
        totalBGrade, totalProduction, totalFobCost, percentage,
        byBuilding, topDefects, alerts, entries,
      });
      toast.success("Report generated");
    } catch {
      toast.error("Failed to generate report");
    } finally {
      setLoading(false);
    }
  };

  const toggleBuilding = (b) => {
    setSelectedBuildings(prev =>
      prev.includes(b)
        ? prev.length > 1 ? prev.filter(x => x !== b) : prev
        : [...prev, b]
    );
  };

  const handleExport = () => {
    if (!reportData) return;
    exportReportToExcel(reportData, `hwk_bgrade_${reportType}_report`);
    toast.success("Excel downloaded");
  };

  const btnBase = "px-4 py-2 rounded-lg text-sm font-medium transition-colors";
  const btnActive = "bg-green-600 text-white";
  const btnInactive = "bg-gray-700 text-gray-400 hover:bg-gray-600";

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-bold text-white">{t("reportGen")}</h2>

      {/* Config */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 space-y-4">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div>
            <label className="block text-xs text-gray-400 mb-1">Report Type</label>
            <div className="flex gap-2">
              <button onClick={() => setReportType("weekly")} className={`flex-1 ${btnBase} ${reportType === "weekly" ? btnActive : btnInactive}`}>
                {t("weekly")}
              </button>
              <button onClick={() => setReportType("monthly")} className={`flex-1 ${btnBase} ${reportType === "monthly" ? btnActive : btnInactive}`}>
                {t("monthly")}
              </button>
            </div>
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">Year</label>
            <select value={selectedYear} onChange={e => setSelectedYear(parseInt(e.target.value))}
              className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
              {[2024, 2025, 2026, 2027].map(y => <option key={y} value={y}>{y}</option>)}
            </select>
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">{reportType === "weekly" ? "Week" : "Month"}</label>
            {reportType === "monthly" ? (
              <select value={selectedMonth} onChange={e => setSelectedMonth(parseInt(e.target.value))}
                className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                {MONTHS.map((m, i) => <option key={i} value={i}>{m}</option>)}
              </select>
            ) : (
              <select value={selectedWeek} onChange={e => setSelectedWeek(parseInt(e.target.value))}
                className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                {Array.from({ length: 52 }, (_, i) => i + 1).map(w => (
                  <option key={w} value={w}>W{String(w).padStart(2, "0")}</option>
                ))}
              </select>
            )}
          </div>
          <div>
            <label className="block text-xs text-gray-400 mb-1">&nbsp;</label>
            <button onClick={generateReport} disabled={loading}
              className="w-full flex items-center justify-center gap-2 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors disabled:opacity-50 text-sm">
              {loading ? <LoadingSpinner size="sm" /> : <FileText size={16} />}
              {loading ? t("loading") : t("generate")}
            </button>
          </div>
        </div>

        <div>
          <label className="block text-xs text-gray-400 mb-2">{t("building")}</label>
          <div className="flex flex-wrap gap-2">
            {BUILDINGS.map(b => (
              <button key={b} onClick={() => toggleBuilding(b)}
                className={`${btnBase} ${selectedBuildings.includes(b) ? btnActive : btnInactive}`}>
                {b}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Report Preview */}
      {reportData && (
        <div className="bg-gray-800 rounded-xl border border-gray-700" ref={printRef}>
          {/* Actions */}
          <div className="flex items-center justify-between p-4 border-b border-gray-700 print:hidden">
            <h3 className="text-sm font-semibold text-white">{t("preview")}</h3>
            <div className="flex gap-2">
              <button onClick={handleExport} className="flex items-center gap-2 px-3 py-2 bg-gray-700 text-gray-300 rounded-lg hover:bg-gray-600 text-sm">
                <Download size={16} /> Excel
              </button>
              <button onClick={() => window.print()} className="flex items-center gap-2 px-3 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 text-sm">
                <Printer size={16} /> {t("print")}
              </button>
            </div>
          </div>

          {/* Report Content (print-friendly white background) */}
          <div className="p-6 print:p-4">
            <div className="bg-white rounded-lg p-6 text-gray-900 text-sm font-mono print:shadow-none">
              {/* Header */}
              <div className="text-center border-b-2 border-gray-400 pb-4 mb-4">
                <h1 className="text-xl font-bold">HWK B-GRADE {reportData.type.toUpperCase()} REPORT</h1>
                <p className="text-gray-600">Hwaseung Rach Gia (HWK Vietnam)</p>
                <div className="flex justify-center gap-8 mt-2 text-xs text-gray-500">
                  <span>Period: {reportData.period}</span>
                  <span>Generated: {format(reportData.generatedAt, "dd/MM/yyyy HH:mm")} (ICT)</span>
                </div>
              </div>

              {/* Summary */}
              <div className="mb-6">
                <h2 className="font-bold text-base mb-2">SUMMARY</h2>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                  <div className="bg-gray-50 p-3 rounded">
                    <p className="text-xs text-gray-500">Total B-Grade</p>
                    <p className="text-lg font-bold">{reportData.totalBGrade.toLocaleString()} {t("pairs")}</p>
                  </div>
                  <div className="bg-gray-50 p-3 rounded">
                    <p className="text-xs text-gray-500">Total Production</p>
                    <p className="text-lg font-bold">{reportData.totalProduction.toLocaleString()} {t("pairs")}</p>
                  </div>
                  <div className={`p-3 rounded ${reportData.percentage > KPI_TARGET * 100 ? "bg-red-50" : "bg-green-50"}`}>
                    <p className="text-xs text-gray-500">% B-Grade</p>
                    <p className={`text-lg font-bold flex items-center gap-2 ${reportData.percentage > KPI_TARGET * 100 ? "text-red-600" : "text-green-600"}`}>
                      {reportData.percentage.toFixed(3)}%
                      {reportData.percentage <= KPI_TARGET * 100 ? <CheckCircle size={16} /> : <XCircle size={16} />}
                    </p>
                  </div>
                  <div className="bg-gray-50 p-3 rounded">
                    <p className="text-xs text-gray-500">FOB Cost Impact</p>
                    <p className="text-lg font-bold text-red-600">${reportData.totalFobCost.toLocaleString(undefined, { minimumFractionDigits: 2 })}</p>
                  </div>
                </div>
              </div>

              {/* By Building */}
              <div className="mb-6">
                <h2 className="font-bold text-base mb-2">BY BUILDING</h2>
                <table className="w-full text-xs">
                  <thead>
                    <tr className="border-b border-gray-300">
                      <th className="text-left py-2">Building</th>
                      <th className="text-right py-2">B-Grade</th>
                      <th className="text-right py-2">Production</th>
                      <th className="text-right py-2">%</th>
                      <th className="text-center py-2">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {Object.entries(reportData.byBuilding).map(([building, d]) => {
                      const pct = d.production > 0 ? (d.bgrade / d.production) * 100 : 0;
                      const over = pct > KPI_TARGET * 100;
                      return (
                        <tr key={building} className="border-b border-gray-200">
                          <td className="py-2 font-medium">{building}</td>
                          <td className="text-right py-2">{d.bgrade.toLocaleString()}</td>
                          <td className="text-right py-2">{d.production.toLocaleString()}</td>
                          <td className={`text-right py-2 font-medium ${over ? "text-red-600" : "text-green-600"}`}>{pct.toFixed(3)}%</td>
                          <td className="text-center py-2">{over ? "OVER" : "OK"}</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>

              {/* Alerts */}
              {reportData.alerts.length > 0 && (
                <div className="mb-6 bg-red-50 border border-red-200 rounded-lg p-4">
                  <h2 className="font-bold text-base mb-2 text-red-700 flex items-center gap-2">
                    <AlertTriangle size={18} /> ATTENTION REQUIRED
                  </h2>
                  {reportData.alerts.map((a, i) => (
                    <p key={i} className="text-sm text-red-600">
                      {a.building} exceeded target ({a.percentage}% &gt; {(KPI_TARGET * 100).toFixed(2)}%)
                    </p>
                  ))}
                </div>
              )}

              {/* Top Defects */}
              <div className="mb-6">
                <h2 className="font-bold text-base mb-2">TOP 10 DEFECTS</h2>
                <table className="w-full text-xs">
                  <thead>
                    <tr className="border-b border-gray-300">
                      <th className="text-left py-2">#</th>
                      <th className="text-left py-2">Defect</th>
                      <th className="text-left py-2">CTQ</th>
                      <th className="text-right py-2">Qty</th>
                      <th className="text-right py-2">%</th>
                    </tr>
                  </thead>
                  <tbody>
                    {reportData.topDefects.map((d, i) => (
                      <tr key={i} className="border-b border-gray-200">
                        <td className="py-2">{i + 1}</td>
                        <td className="py-2">{d.name}</td>
                        <td className="py-2">
                          <span className={`px-1.5 py-0.5 rounded text-xs font-medium ${
                            d.ctq === "Durability" ? "bg-red-100 text-red-700" :
                            d.ctq === "Appearance" ? "bg-orange-100 text-orange-700" :
                            "bg-yellow-100 text-yellow-700"
                          }`}>{d.ctq}</span>
                        </td>
                        <td className="text-right py-2">{d.qty}</td>
                        <td className="text-right py-2">
                          {reportData.totalBGrade > 0 ? ((d.qty / reportData.totalBGrade) * 100).toFixed(1) : 0}%
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* Footer */}
              <div className="border-t-2 border-gray-400 pt-4 text-center text-xs text-gray-500">
                <p>HWK Vietnam Quality Management</p>
                <p>Adidas Manufacturing Partner | Rach Gia, Vietnam</p>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
