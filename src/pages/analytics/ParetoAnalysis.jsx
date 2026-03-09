import { useState, useEffect, useMemo } from "react";
import { useLang } from "../../contexts/LangContext";
import { getBGradeEntries } from "../../services/firestore";
import { BUILDINGS, CTQ_COLORS } from "../../data/constants";
import { format, startOfMonth, endOfMonth } from "date-fns";
import { Lightbulb } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";
import {
  ComposedChart, Bar, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, PieChart, Pie, Cell, ReferenceLine,
} from "recharts";

const darkTooltipStyle = {
  contentStyle: { backgroundColor: "#1f2937", border: "1px solid #374151", borderRadius: "8px" },
  labelStyle: { color: "#9ca3af" },
  itemStyle: { color: "#d1d5db" },
};

export default function ParetoAnalysis() {
  const { t } = useLang();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [startDate, setStartDate] = useState(format(startOfMonth(new Date()), "yyyy-MM-dd"));
  const [endDate, setEndDate] = useState(format(endOfMonth(new Date()), "yyyy-MM-dd"));
  const [buildingFilter, setBuildingFilter] = useState("");

  useEffect(() => { loadData(); }, [startDate, endDate, buildingFilter]);

  const loadData = async () => {
    setLoading(true);
    try {
      const data = await getBGradeEntries({
        startDate: new Date(startDate),
        endDate: new Date(endDate),
        buildings: buildingFilter ? [buildingFilter] : [],
      });
      setEntries(data);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  };

  const paretoData = useMemo(() => {
    const counts = {};
    entries.forEach(e => {
      const name = e.defectNameEn || "Unknown";
      if (!counts[name]) counts[name] = { qty: 0, ctq: e.ctq };
      counts[name].qty += e.quantity || 0;
    });
    const sorted = Object.entries(counts).map(([name, d]) => ({ name, ...d })).sort((a, b) => b.qty - a.qty);
    const total = sorted.reduce((s, d) => s + d.qty, 0);
    let cum = 0;
    return sorted.map(d => {
      cum += d.qty;
      return { ...d, percentage: total > 0 ? (d.qty / total) * 100 : 0, cumulative: total > 0 ? (cum / total) * 100 : 0 };
    }).slice(0, 10);
  }, [entries]);

  const ctqData = useMemo(() => {
    const counts = { Durability: 0, Appearance: 0, COLOR: 0 };
    entries.forEach(e => {
      const ctq = e.ctq?.trim();
      if (ctq && ctq in counts) counts[ctq] += e.quantity || 0;
    });
    const total = Object.values(counts).reduce((s, v) => s + v, 0);
    return Object.entries(counts).map(([name, value]) => ({
      name, value, percentage: total > 0 ? (value / total) * 100 : 0, color: CTQ_COLORS[name] || "#999",
    }));
  }, [entries]);

  const rootCauseData = useMemo(() => {
    const counts = {};
    entries.forEach(e => {
      const cause = e.rootCause || "Unknown";
      if (!counts[cause]) counts[cause] = 0;
      counts[cause] += e.quantity || 0;
    });
    return Object.entries(counts).map(([name, qty]) => ({ name, qty })).sort((a, b) => b.qty - a.qty).slice(0, 8);
  }, [entries]);

  const top3 = paretoData.slice(0, 3);
  const totalAll = entries.reduce((s, e) => s + (e.quantity || 0), 0);
  const top3Pct = totalAll > 0 ? ((top3.reduce((s, d) => s + d.qty, 0) / totalAll) * 100).toFixed(1) : "0";

  if (loading) return <div className="py-12"><LoadingSpinner size="lg" /></div>;

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-bold text-white">{t("pareto")}</h2>

      {/* Filters */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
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
        </div>
      </div>

      {/* Insight */}
      <div className="bg-green-900/20 border border-green-700 rounded-xl p-4 flex items-start gap-3">
        <Lightbulb className="text-green-400 mt-0.5 flex-shrink-0" size={24} />
        <div>
          <h4 className="font-semibold text-green-300">Key Insight</h4>
          <p className="text-gray-300 mt-1 text-sm">Top 3 defects account for <strong className="text-green-400">{top3Pct}%</strong> of all B-Grade</p>
          <div className="flex flex-wrap gap-2 mt-2">
            {top3.map((d, i) => (
              <span key={i} className="px-2 py-0.5 rounded-full text-xs font-medium bg-green-900/50 text-green-400">
                {i + 1}. {d.name}
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Pareto Chart */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <h3 className="text-sm font-semibold text-white mb-4">Defect Pareto Chart</h3>
        <ResponsiveContainer width="100%" height={350}>
          <ComposedChart data={paretoData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="name" tick={{ fill: "#9ca3af", fontSize: 10 }} angle={-45} textAnchor="end" height={80} />
            <YAxis yAxisId="left" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
            <YAxis yAxisId="right" orientation="right" domain={[0, 100]} stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
            <Tooltip {...darkTooltipStyle} />
            <Legend wrapperStyle={{ color: "#d1d5db" }} />
            <ReferenceLine yAxisId="right" y={80} stroke="#ef4444" strokeDasharray="5 5" label={{ value: "80%", fill: "#ef4444", fontSize: 11 }} />
            <Bar yAxisId="left" dataKey="qty" name="Quantity">
              {paretoData.map((d, i) => <Cell key={i} fill={CTQ_COLORS[d.ctq] || "#22c55e"} />)}
            </Bar>
            <Line yAxisId="right" type="monotone" dataKey="cumulative" name="Cumulative %" stroke="#f59e0b" strokeWidth={2} dot />
          </ComposedChart>
        </ResponsiveContainer>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* CTQ Pie */}
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
          <h3 className="text-sm font-semibold text-white mb-4">{t("ctq")} Breakdown</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie data={ctqData} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100}
                label={({ name, percentage }) => `${name}: ${percentage.toFixed(1)}%`}>
                {ctqData.map((e, i) => <Cell key={i} fill={e.color} />)}
              </Pie>
              <Tooltip {...darkTooltipStyle} />
              <Legend wrapperStyle={{ color: "#d1d5db" }} />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Root Cause */}
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
          <h3 className="text-sm font-semibold text-white mb-4">{t("rootCause")} Analysis</h3>
          <ResponsiveContainer width="100%" height={300}>
            <ComposedChart data={rootCauseData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis type="number" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <YAxis dataKey="name" type="category" tick={{ fill: "#9ca3af", fontSize: 9 }} width={130} />
              <Tooltip {...darkTooltipStyle} />
              <Bar dataKey="qty" name="Quantity" fill="#f97316" />
            </ComposedChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        {[
          { label: t("totalBGrade"), value: totalAll.toLocaleString() },
          { label: "Unique Defects", value: new Set(entries.map(e => e.defectNameEn)).size },
          { label: "Top Defect", value: paretoData[0]?.name || "-", small: true },
          { label: "Top Defect %", value: `${paretoData[0]?.percentage?.toFixed(1) || 0}%` },
        ].map((s, i) => (
          <div key={i} className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
            <p className="text-xs text-gray-400">{s.label}</p>
            <p className={`font-bold text-white ${s.small ? "text-sm" : "text-2xl"}`}>{s.value}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
