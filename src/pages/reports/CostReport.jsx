import { useState, useEffect, useMemo } from "react";
import { useLang } from "../../contexts/LangContext";
import { getBGradeEntries } from "../../services/firestore";
import { BUILDINGS, BUILDING_COLORS, FOB_BGRADE_RATE } from "../../data/constants";
import { startOfYear, endOfYear } from "date-fns";
import { DollarSign, AlertTriangle } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, ComposedChart, Line, Cell,
} from "recharts";

const MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];

const darkTooltipStyle = {
  contentStyle: { backgroundColor: "#1f2937", border: "1px solid #374151", borderRadius: "8px" },
  labelStyle: { color: "#9ca3af" },
  itemStyle: { color: "#d1d5db" },
};

export default function CostReport() {
  const { t } = useLang();
  const [loading, setLoading] = useState(true);
  const [entries, setEntries] = useState([]);
  const [selectedYear, setSelectedYear] = useState(new Date().getFullYear());

  useEffect(() => { loadData(); }, [selectedYear]);

  const loadData = async () => {
    setLoading(true);
    try {
      const data = await getBGradeEntries({
        startDate: startOfYear(new Date(selectedYear, 0, 1)),
        endDate: endOfYear(new Date(selectedYear, 0, 1)),
      });
      setEntries(data);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  };

  const getMonth = (e) => {
    const d = e.date?.toDate ? e.date.toDate() : new Date(e.date);
    return d.getMonth();
  };

  const monthlyCostData = useMemo(() => {
    let cumulative = 0;
    return MONTHS.map((month, idx) => {
      const monthEntries = entries.filter(e => getMonth(e) === idx);
      const cost = monthEntries.reduce((s, e) => s + (e.totalFobCost || 0), 0);
      const qty = monthEntries.reduce((s, e) => s + (e.quantity || 0), 0);
      cumulative += cost;
      return { month: month.substring(0, 3), cost: +cost.toFixed(2), qty, cumulative: +cumulative.toFixed(2) };
    });
  }, [entries]);

  const buildingCostData = useMemo(() => {
    return BUILDINGS.map(building => {
      const bEntries = entries.filter(e => e.building === building);
      return {
        building,
        cost: +bEntries.reduce((s, e) => s + (e.totalFobCost || 0), 0).toFixed(2),
        qty: bEntries.reduce((s, e) => s + (e.quantity || 0), 0),
      };
    });
  }, [entries]);

  const summary = useMemo(() => {
    const totalCost = entries.reduce((s, e) => s + (e.totalFobCost || 0), 0);
    const totalQty = entries.reduce((s, e) => s + (e.quantity || 0), 0);
    return { totalCost: totalCost.toFixed(2), totalQty, avgCost: totalQty > 0 ? (totalCost / totalQty).toFixed(2) : "0.00" };
  }, [entries]);

  if (loading) return <div className="py-12"><LoadingSpinner size="lg" /></div>;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-xl font-bold text-white">{t("costReport")}</h2>
        <select value={selectedYear} onChange={e => setSelectedYear(parseInt(e.target.value))}
          className="px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500 w-28">
          {[2024, 2025, 2026].map(y => <option key={y} value={y}>{y}</option>)}
        </select>
      </div>

      {/* Formula */}
      <div className="bg-blue-900/30 border border-blue-700 rounded-xl p-4 flex items-start gap-3">
        <AlertTriangle className="text-blue-400 mt-0.5 flex-shrink-0" size={20} />
        <div>
          <h4 className="font-semibold text-blue-300">FOB Cost Impact Formula</h4>
          <p className="text-sm text-blue-400 mt-1"><strong>Cost = Qty x FOB Price x {FOB_BGRADE_RATE * 100}%</strong></p>
          <p className="text-xs text-blue-500 mt-1">B-grade shoes sold at {FOB_BGRADE_RATE * 100}% of original FOB price.</p>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">Total Cost Impact ({selectedYear})</p>
          <p className="text-3xl font-bold text-red-400">${summary.totalCost}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">Total B-Grade Pairs</p>
          <p className="text-3xl font-bold text-white">{summary.totalQty.toLocaleString()}</p>
        </div>
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700 text-center">
          <p className="text-xs text-gray-400">Avg Cost per Pair</p>
          <p className="text-3xl font-bold text-green-400">${summary.avgCost}</p>
        </div>
      </div>

      {/* Monthly Table */}
      <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-x-auto">
        <div className="p-4 border-b border-gray-700">
          <h3 className="text-sm font-semibold text-white">Monthly Cost Summary</h3>
        </div>
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-gray-700">
              <th className="px-4 py-3 text-left text-gray-400 font-semibold">Month</th>
              <th className="px-4 py-3 text-right text-gray-400 font-semibold">B-Grade Qty</th>
              <th className="px-4 py-3 text-right text-gray-400 font-semibold">FOB Cost Impact</th>
              <th className="px-4 py-3 text-right text-gray-400 font-semibold">Cumulative</th>
            </tr>
          </thead>
          <tbody>
            {monthlyCostData.map((row, i) => (
              <tr key={i} className="border-b border-gray-700 hover:bg-gray-750">
                <td className="px-4 py-3 text-gray-300 font-medium">{MONTHS[i]}</td>
                <td className="px-4 py-3 text-right text-gray-300">{row.qty.toLocaleString()}</td>
                <td className="px-4 py-3 text-right text-red-400 font-medium">${row.cost.toFixed(2)}</td>
                <td className="px-4 py-3 text-right text-gray-400">${row.cumulative.toFixed(2)}</td>
              </tr>
            ))}
            <tr className="bg-gray-750 font-bold">
              <td className="px-4 py-3 text-white">TOTAL</td>
              <td className="px-4 py-3 text-right text-white">{summary.totalQty.toLocaleString()}</td>
              <td className="px-4 py-3 text-right text-red-400">${summary.totalCost}</td>
              <td className="px-4 py-3 text-right text-gray-400">-</td>
            </tr>
          </tbody>
        </table>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
          <h3 className="text-sm font-semibold text-white mb-4">Cumulative Cost Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <ComposedChart data={monthlyCostData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis dataKey="month" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <YAxis yAxisId="left" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <YAxis yAxisId="right" orientation="right" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <Tooltip {...darkTooltipStyle} />
              <Legend wrapperStyle={{ color: "#d1d5db" }} />
              <Bar yAxisId="left" dataKey="cost" name="Monthly Cost ($)" fill="#ef4444" />
              <Line yAxisId="right" type="monotone" dataKey="cumulative" name="Cumulative ($)" stroke="#22c55e" strokeWidth={2} dot={false} />
            </ComposedChart>
          </ResponsiveContainer>
        </div>

        <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
          <h3 className="text-sm font-semibold text-white mb-4">Cost by Building</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={buildingCostData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis dataKey="building" stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <YAxis stroke="#9ca3af" tick={{ fill: "#9ca3af", fontSize: 12 }} />
              <Tooltip {...darkTooltipStyle} formatter={(v) => [`$${v.toFixed(2)}`, "FOB Cost"]} />
              <Bar dataKey="cost" name="FOB Cost ($)" radius={[4, 4, 0, 0]}>
                {buildingCostData.map((e, i) => (
                  <Cell key={i} fill={BUILDING_COLORS[e.building] || "#6b7280"} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
