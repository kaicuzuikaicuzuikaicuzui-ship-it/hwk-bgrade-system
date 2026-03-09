/**
 * Main Dashboard Page (v3 - Dark Theme + Real-time)
 * HWK B-Grade Quality Management System
 */

import { useState, useEffect, useMemo, useRef } from 'react';
import { useLang } from '../../contexts/LangContext';
import { useToast } from '../../components/common/Toast';
import {
  subscribeTodayBGrade,
  subscribeTodayScans,
  getBGradeEntries,
  getDailyScans,
} from '../../services/firestore';
import KPICard from '../../components/common/KPICard';
import EmptyState from '../../components/common/EmptyState';
import {
  BUILDINGS,
  BUILDING_COLORS,
  CTQ_COLORS,
  KPI_TARGET,
} from '../../data/constants';
import { DEFECTS } from '../../data/defects';
import {
  LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid,
  Tooltip, Legend, ResponsiveContainer, ReferenceLine, Cell,
} from 'recharts';
import {
  format, startOfMonth, endOfMonth, startOfWeek, endOfWeek,
  subDays, subWeeks, subMonths, startOfDay, endOfDay,
  getISOWeek, getYear,
} from 'date-fns';
import { AlertTriangle } from 'lucide-react';

// ── helpers ──────────────────────────────────────────────────
function toDate(v) {
  if (!v) return null;
  if (v.toDate) return v.toDate();          // Firestore Timestamp
  if (v instanceof Date) return v;
  return new Date(v);
}

function pct(num, den) {
  return den > 0 ? (num / den) * 100 : 0;
}

// ── Skeleton loader ──────────────────────────────────────────
function SkeletonCard() {
  return (
    <div className="bg-gray-800 rounded-xl p-5 border border-gray-700 animate-pulse">
      <div className="h-3 bg-gray-700 rounded w-24 mb-3" />
      <div className="h-8 bg-gray-700 rounded w-20 mb-2" />
      <div className="h-3 bg-gray-700 rounded w-32" />
    </div>
  );
}

function SkeletonChart({ height = 300 }) {
  return (
    <div className="bg-gray-800 rounded-xl p-5 border border-gray-700 animate-pulse">
      <div className="h-4 bg-gray-700 rounded w-40 mb-4" />
      <div className="bg-gray-700 rounded" style={{ height }} />
    </div>
  );
}

// ── Dark tooltip ─────────────────────────────────────────────
function DarkTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  return (
    <div className="bg-gray-900 border border-gray-600 rounded-lg p-3 shadow-xl">
      <p className="text-xs text-gray-300 font-semibold mb-1">{label}</p>
      {payload.map((p, i) => (
        <div key={i} className="flex items-center gap-2 text-xs">
          <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: p.color }} />
          <span className="text-gray-400">{p.name}:</span>
          <span className="text-white font-medium">
            {typeof p.value === 'number' ? `${p.value.toFixed(3)}%` : p.value}
          </span>
        </div>
      ))}
    </div>
  );
}

function BarTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  return (
    <div className="bg-gray-900 border border-gray-600 rounded-lg p-3 shadow-xl">
      <p className="text-xs text-gray-300 font-semibold mb-1">{label}</p>
      {payload.map((p, i) => (
        <div key={i} className="flex items-center gap-2 text-xs">
          <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: p.color || p.fill }} />
          <span className="text-gray-400">{p.name}:</span>
          <span className="text-white font-medium">{p.value}</span>
        </div>
      ))}
    </div>
  );
}

// ══════════════════════════════════════════════════════════════
// Dashboard Component
// ══════════════════════════════════════════════════════════════
export default function Dashboard() {
  const { t } = useLang();
  const toast = useToast();

  // ── state ────────────────────────────────────────────────
  const [loading, setLoading] = useState(true);
  const [todayBGradeEntries, setTodayBGradeEntries] = useState([]);
  const [todayScans, setTodayScans] = useState([]);
  const [weekEntries, setWeekEntries] = useState([]);
  const [weekScans, setWeekScans] = useState([]);
  const [monthEntries, setMonthEntries] = useState([]);
  const [monthScans, setMonthScans] = useState([]);
  const [last30Entries, setLast30Entries] = useState([]);
  const [last30Scans, setLast30Scans] = useState([]);
  const [weeklyEntries, setWeeklyEntries] = useState([]);
  const [weeklyScans, setWeeklyScans] = useState([]);
  const [yearEntries, setYearEntries] = useState([]);
  const [yearScans, setYearScans] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const prevAlertsRef = useRef([]);

  const today = useMemo(() => new Date(), []);
  const monthStart = useMemo(() => startOfMonth(today), [today]);
  const monthEnd = useMemo(() => endOfMonth(today), [today]);
  const weekStart = useMemo(() => startOfWeek(today, { weekStartsOn: 1 }), [today]);
  const weekEnd = useMemo(() => endOfWeek(today, { weekStartsOn: 1 }), [today]);

  // ── 1. Real-time subscriptions for today ─────────────────
  useEffect(() => {
    const unsubBGrade = subscribeTodayBGrade((docs) => {
      setTodayBGradeEntries(docs);
    });
    const unsubScans = subscribeTodayScans((docs) => {
      setTodayScans(docs);
    });
    return () => { unsubBGrade(); unsubScans(); };
  }, []);

  // ── 2. Compute alerts from real-time today data ──────────
  useEffect(() => {
    const newAlerts = [];
    BUILDINGS.forEach((building) => {
      const bgradeQty = todayBGradeEntries
        .filter((e) => e.building === building)
        .reduce((s, e) => s + (e.quantity || 0), 0);
      const scanQty = todayScans
        .filter((s) => s.building === building)
        .reduce((s, e) => s + (e.scanQty || 0), 0);
      if (scanQty > 0) {
        const ratio = bgradeQty / scanQty;
        if (ratio > KPI_TARGET) {
          newAlerts.push({
            building,
            pct: (ratio * 100).toFixed(3),
            bgradeQty,
            scanQty,
          });
        }
      }
    });

    // toast for new alerts
    const prevBuildings = prevAlertsRef.current.map((a) => a.building);
    newAlerts.forEach((a) => {
      if (!prevBuildings.includes(a.building)) {
        toast.error(`${a.building}: B-Grade ${a.pct}% — Exceeds 0.10% target`);
      }
    });
    prevAlertsRef.current = newAlerts;
    setAlerts(newAlerts);
  }, [todayBGradeEntries, todayScans]);

  // ── 3. Browser tab title with alert count ────────────────
  useEffect(() => {
    if (alerts.length > 0) {
      document.title = `(${alerts.length}) HWK B-Grade Dashboard`;
    } else {
      document.title = 'HWK B-Grade Dashboard';
    }
    return () => { document.title = 'HWK B-Grade Dashboard'; };
  }, [alerts]);

  // ── 4. Load week / month / 30-day / weekly / yearly data on mount ──
  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        const thirtyDaysAgo = subDays(today, 30);
        const eightWeeksAgo = subWeeks(today, 8);
        const yearStart = new Date(today.getFullYear(), 0, 1);
        const yearEnd = new Date(today.getFullYear(), 11, 31, 23, 59, 59, 999);

        const [
          wEntries, wScans,
          mEntries, mScans,
          d30Entries, d30Scans,
          w8Entries, w8Scans,
          yEntries, yScans,
        ] = await Promise.all([
          getBGradeEntries({ startDate: weekStart, endDate: weekEnd }),
          getDailyScans({ startDate: weekStart, endDate: weekEnd }),
          getBGradeEntries({ startDate: monthStart, endDate: monthEnd }),
          getDailyScans({ startDate: monthStart, endDate: monthEnd }),
          getBGradeEntries({ startDate: thirtyDaysAgo, endDate: today }),
          getDailyScans({ startDate: thirtyDaysAgo, endDate: today }),
          getBGradeEntries({ startDate: eightWeeksAgo, endDate: today }),
          getDailyScans({ startDate: eightWeeksAgo, endDate: today }),
          getBGradeEntries({ startDate: yearStart, endDate: yearEnd }),
          getDailyScans({ startDate: yearStart, endDate: yearEnd }),
        ]);

        setWeekEntries(wEntries);
        setWeekScans(wScans);
        setMonthEntries(mEntries);
        setMonthScans(mScans);
        setLast30Entries(d30Entries);
        setLast30Scans(d30Scans);
        setWeeklyEntries(w8Entries);
        setWeeklyScans(w8Scans);
        setYearEntries(yEntries);
        setYearScans(yScans);
      } catch (err) {
        console.error('Dashboard load error:', err);
        toast.error('Failed to load dashboard data');
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  // ══════════════════════════════════════════════════════════
  // KPI calculations
  // ══════════════════════════════════════════════════════════
  const todayBGradeCount = useMemo(
    () => todayBGradeEntries.reduce((s, e) => s + (e.quantity || 0), 0),
    [todayBGradeEntries],
  );

  const weekPct = useMemo(() => {
    const bg = weekEntries.reduce((s, e) => s + (e.quantity || 0), 0);
    const sc = weekScans.reduce((s, e) => s + (e.scanQty || 0), 0);
    return pct(bg, sc);
  }, [weekEntries, weekScans]);

  const monthPct = useMemo(() => {
    const bg = monthEntries.reduce((s, e) => s + (e.quantity || 0), 0);
    const sc = monthScans.reduce((s, e) => s + (e.scanQty || 0), 0);
    return pct(bg, sc);
  }, [monthEntries, monthScans]);

  const mtdFobCost = useMemo(
    () => monthEntries.reduce((s, e) => s + (e.totalFobCost || 0), 0),
    [monthEntries],
  );

  // ══════════════════════════════════════════════════════════
  // Chart 1: Daily % Trend (last 30 days)
  // ══════════════════════════════════════════════════════════
  const dailyTrendData = useMemo(() => {
    const data = [];
    for (let i = 29; i >= 0; i--) {
      const d = subDays(today, i);
      const dateStr = format(d, 'yyyy-MM-dd');
      const label = format(d, 'MM/dd');
      const point = { date: label };

      BUILDINGS.forEach((b) => {
        const bg = last30Entries
          .filter((e) => {
            const ed = toDate(e.date);
            return ed && format(ed, 'yyyy-MM-dd') === dateStr && e.building === b;
          })
          .reduce((s, e) => s + (e.quantity || 0), 0);
        const sc = last30Scans
          .filter((e) => {
            const ed = toDate(e.date);
            return ed && format(ed, 'yyyy-MM-dd') === dateStr && e.building === b;
          })
          .reduce((s, e) => s + (e.scanQty || 0), 0);
        point[b] = parseFloat(pct(bg, sc).toFixed(3));
      });
      data.push(point);
    }
    return data;
  }, [last30Entries, last30Scans, today]);

  // ══════════════════════════════════════════════════════════
  // Chart 2: Weekly B-Grade by Building (last 8 weeks)
  // ══════════════════════════════════════════════════════════
  const weeklyBarData = useMemo(() => {
    const weeks = [];
    for (let i = 7; i >= 0; i--) {
      const wDate = subWeeks(today, i);
      const wNum = getISOWeek(wDate);
      const yr = getYear(wDate);
      const wLabel = `W${String(wNum).padStart(2, '0')}`;
      const ws = startOfWeek(wDate, { weekStartsOn: 1 });
      const we = endOfWeek(wDate, { weekStartsOn: 1 });

      const point = { week: wLabel };
      BUILDINGS.forEach((b) => {
        point[b] = weeklyEntries
          .filter((e) => {
            const ed = toDate(e.date);
            return ed && ed >= ws && ed <= we && e.building === b;
          })
          .reduce((s, e) => s + (e.quantity || 0), 0);
      });
      weeks.push(point);
    }
    return weeks;
  }, [weeklyEntries, today]);

  // ══════════════════════════════════════════════════════════
  // Chart 3: Monthly cumulative (1-12 months)
  // ══════════════════════════════════════════════════════════
  const monthlyData = useMemo(() => {
    const currentMonth = today.getMonth();
    const data = [];
    for (let m = 0; m <= currentMonth; m++) {
      const ms = new Date(today.getFullYear(), m, 1);
      const me = endOfMonth(ms);
      const label = format(ms, 'MMM');

      const bg = yearEntries
        .filter((e) => {
          const ed = toDate(e.date);
          return ed && ed >= ms && ed <= me;
        })
        .reduce((s, e) => s + (e.quantity || 0), 0);
      const sc = yearScans
        .filter((e) => {
          const ed = toDate(e.date);
          return ed && ed >= ms && ed <= me;
        })
        .reduce((s, e) => s + (e.scanQty || 0), 0);

      data.push({
        month: label,
        bgrade: bg,
        scans: sc,
        pct: parseFloat(pct(bg, sc).toFixed(3)),
      });
    }
    return data;
  }, [yearEntries, yearScans, today]);

  // ══════════════════════════════════════════════════════════
  // Chart 4: Top 10 Defects (this month)
  // ══════════════════════════════════════════════════════════
  const topDefectsData = useMemo(() => {
    const countMap = {};
    monthEntries.forEach((e) => {
      const name = e.defectNameEn || 'Unknown';
      const ctq = e.ctq || '';
      if (!countMap[name]) countMap[name] = { name, qty: 0, ctq };
      countMap[name].qty += e.quantity || 0;
    });
    return Object.values(countMap)
      .sort((a, b) => b.qty - a.qty)
      .slice(0, 10);
  }, [monthEntries]);

  // ══════════════════════════════════════════════════════════
  // Chart 5: Building Top Defects (2x2 grid)
  // ══════════════════════════════════════════════════════════
  const buildingDefectsData = useMemo(() => {
    const result = {};
    BUILDINGS.forEach((b) => {
      const countMap = {};
      monthEntries
        .filter((e) => e.building === b)
        .forEach((e) => {
          const name = e.defectNameEn || 'Unknown';
          const ctq = e.ctq || '';
          if (!countMap[name]) countMap[name] = { name, qty: 0, ctq };
          countMap[name].qty += e.quantity || 0;
        });
      result[b] = Object.values(countMap)
        .sort((a, c) => c.qty - a.qty)
        .slice(0, 5);
    });
    return result;
  }, [monthEntries]);

  const hasData = monthEntries.length > 0 || last30Entries.length > 0 || todayBGradeEntries.length > 0;

  // ══════════════════════════════════════════════════════════
  // RENDER
  // ══════════════════════════════════════════════════════════

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 p-6 space-y-6">
        {/* skeleton KPI cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {[...Array(4)].map((_, i) => <SkeletonCard key={i} />)}
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <SkeletonChart />
          <SkeletonChart />
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <SkeletonChart />
          <SkeletonChart />
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-900 p-6 space-y-6">

      {/* ── Alert Banner ────────────────────────────────────── */}
      {alerts.length > 0 && (
        <div className="bg-red-900/60 border border-red-500 rounded-xl p-4 flex items-start gap-3">
          <AlertTriangle className="text-red-400 flex-shrink-0 mt-0.5" size={22} />
          <div>
            <p className="text-red-300 font-semibold text-sm mb-1">
              KPI Target Exceeded (0.10%)
            </p>
            <div className="flex flex-wrap gap-3">
              {alerts.map((a) => (
                <span
                  key={a.building}
                  className="inline-flex items-center gap-1.5 bg-red-800/60 text-red-200 text-xs font-medium px-3 py-1 rounded-full"
                >
                  <span
                    className="w-2 h-2 rounded-full"
                    style={{ backgroundColor: BUILDING_COLORS[a.building] }}
                  />
                  {a.building}: {a.pct}%
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* ── KPI Cards ───────────────────────────────────────── */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <KPICard
          title={t('todayBGrade')}
          value={todayBGradeCount}
          unit={t('pairs')}
        />
        <KPICard
          title={t('weekPct')}
          value={weekPct.toFixed(3)}
          unit="%"
          target="0.100"
          isAlert={weekPct > KPI_TARGET * 100}
        />
        <KPICard
          title={t('monthPct')}
          value={monthPct.toFixed(3)}
          unit="%"
          target="0.100"
          isAlert={monthPct > KPI_TARGET * 100}
        />
        <KPICard
          title={t('fobCost')}
          value={`$${mtdFobCost.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`}
        />
      </div>

      {/* ── Empty state ─────────────────────────────────────── */}
      {!hasData ? (
        <EmptyState
          message={t('noData')}
          actionLabel={t('enterBGrade')}
          actionLink="/entry"
        />
      ) : (
        <>
          {/* ── Row 1: Daily Trend + Weekly Building ─────────── */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

            {/* Chart 1: Daily % Trend */}
            <div className="bg-gray-800 rounded-xl p-5 border border-gray-700">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-white font-semibold">Daily % Trend (30 days)</h3>
                <span className="text-xs text-gray-500">Target: 0.10%</span>
              </div>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={dailyTrendData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis
                    dataKey="date"
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={{ stroke: '#4b5563' }}
                  />
                  <YAxis
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={false}
                    tickFormatter={(v) => `${v}%`}
                  />
                  <Tooltip content={<DarkTooltip />} />
                  <Legend
                    wrapperStyle={{ fontSize: 11, color: '#9ca3af' }}
                  />
                  <ReferenceLine
                    y={0.10}
                    stroke="#ef4444"
                    strokeDasharray="5 5"
                    strokeWidth={2}
                    label={{
                      value: '0.10%',
                      fill: '#ef4444',
                      fontSize: 10,
                      position: 'right',
                    }}
                  />
                  {BUILDINGS.map((b) => (
                    <Line
                      key={b}
                      type="monotone"
                      dataKey={b}
                      stroke={BUILDING_COLORS[b]}
                      strokeWidth={2}
                      dot={false}
                      activeDot={{ r: 4, strokeWidth: 0 }}
                    />
                  ))}
                </LineChart>
              </ResponsiveContainer>
            </div>

            {/* Chart 2: Weekly B-Grade by Building */}
            <div className="bg-gray-800 rounded-xl p-5 border border-gray-700">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-white font-semibold">Weekly B-Grade by Building</h3>
                <span className="text-xs text-gray-500">Last 8 weeks</span>
              </div>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={weeklyBarData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis
                    dataKey="week"
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={{ stroke: '#4b5563' }}
                  />
                  <YAxis
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={false}
                  />
                  <Tooltip content={<BarTooltip />} />
                  <Legend wrapperStyle={{ fontSize: 11, color: '#9ca3af' }} />
                  {BUILDINGS.map((b) => (
                    <Bar key={b} dataKey={b} fill={BUILDING_COLORS[b]} radius={[2, 2, 0, 0]} />
                  ))}
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* ── Row 2: Monthly Cumulative + Top 10 Defects ──── */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

            {/* Chart 3: Monthly Cumulative */}
            <div className="bg-gray-800 rounded-xl p-5 border border-gray-700">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-white font-semibold">Monthly B-Grade (YTD)</h3>
                <span className="text-xs text-gray-500">{today.getFullYear()}</span>
              </div>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={monthlyData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis
                    dataKey="month"
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={{ stroke: '#4b5563' }}
                  />
                  <YAxis
                    yAxisId="left"
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={false}
                  />
                  <YAxis
                    yAxisId="right"
                    orientation="right"
                    tick={{ fontSize: 10, fill: '#9ca3af' }}
                    tickLine={false}
                    axisLine={false}
                    tickFormatter={(v) => `${v}%`}
                  />
                  <Tooltip content={<BarTooltip />} />
                  <Legend wrapperStyle={{ fontSize: 11, color: '#9ca3af' }} />
                  <Bar
                    yAxisId="left"
                    dataKey="bgrade"
                    name="B-Grade Qty"
                    fill="#3b82f6"
                    radius={[3, 3, 0, 0]}
                  />
                  <Line
                    yAxisId="right"
                    type="monotone"
                    dataKey="pct"
                    name="B-Grade %"
                    stroke="#f59e0b"
                    strokeWidth={2}
                    dot={{ r: 3, fill: '#f59e0b' }}
                  />
                  <ReferenceLine
                    yAxisId="right"
                    y={0.10}
                    stroke="#ef4444"
                    strokeDasharray="5 5"
                    strokeWidth={1.5}
                  />
                </BarChart>
              </ResponsiveContainer>
            </div>

            {/* Chart 4: Top 10 Defects (Horizontal Bar) */}
            <div className="bg-gray-800 rounded-xl p-5 border border-gray-700">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-white font-semibold">Top 10 Defects (This Month)</h3>
                <span className="text-xs text-gray-500">{format(today, 'MMM yyyy')}</span>
              </div>
              {topDefectsData.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart
                    data={topDefectsData}
                    layout="vertical"
                    margin={{ left: 10, right: 10 }}
                  >
                    <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="#374151" />
                    <XAxis
                      type="number"
                      tick={{ fontSize: 10, fill: '#9ca3af' }}
                      tickLine={false}
                      axisLine={{ stroke: '#4b5563' }}
                    />
                    <YAxis
                      type="category"
                      dataKey="name"
                      tick={{ fontSize: 8, fill: '#9ca3af' }}
                      width={140}
                      tickFormatter={(v) => (v.length > 22 ? v.substring(0, 22) + '...' : v)}
                    />
                    <Tooltip
                      content={<BarTooltip />}
                    />
                    <Bar dataKey="qty" name="Qty" radius={[0, 4, 4, 0]}>
                      {topDefectsData.map((entry, i) => (
                        <Cell
                          key={i}
                          fill={CTQ_COLORS[entry.ctq] || '#6b7280'}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              ) : (
                <div className="flex items-center justify-center h-[300px] text-gray-500 text-sm">
                  No defect data this month
                </div>
              )}
            </div>
          </div>

          {/* ── Row 3: Building Top Defects (2x2 grid) ──────── */}
          <div className="bg-gray-800 rounded-xl p-5 border border-gray-700">
            <h3 className="text-white font-semibold mb-4">Building Top Defects (This Month)</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {BUILDINGS.map((b) => {
                const bData = buildingDefectsData[b] || [];
                return (
                  <div
                    key={b}
                    className="bg-gray-900 rounded-lg p-4 border border-gray-700"
                  >
                    <div className="flex items-center gap-2 mb-3">
                      <span
                        className="w-3 h-3 rounded-full"
                        style={{ backgroundColor: BUILDING_COLORS[b] }}
                      />
                      <span className="text-white text-sm font-semibold">{b}</span>
                    </div>
                    {bData.length > 0 ? (
                      <ResponsiveContainer width="100%" height={160}>
                        <BarChart
                          data={bData}
                          layout="vertical"
                          margin={{ left: 0, right: 5 }}
                        >
                          <CartesianGrid
                            strokeDasharray="3 3"
                            horizontal={false}
                            stroke="#374151"
                          />
                          <XAxis
                            type="number"
                            tick={{ fontSize: 9, fill: '#9ca3af' }}
                            tickLine={false}
                            axisLine={false}
                          />
                          <YAxis
                            type="category"
                            dataKey="name"
                            tick={{ fontSize: 8, fill: '#9ca3af' }}
                            width={110}
                            tickFormatter={(v) =>
                              v.length > 18 ? v.substring(0, 18) + '...' : v
                            }
                          />
                          <Tooltip content={<BarTooltip />} />
                          <Bar dataKey="qty" name="Qty" radius={[0, 3, 3, 0]}>
                            {bData.map((entry, i) => (
                              <Cell
                                key={i}
                                fill={CTQ_COLORS[entry.ctq] || '#6b7280'}
                              />
                            ))}
                          </Bar>
                        </BarChart>
                      </ResponsiveContainer>
                    ) : (
                      <div className="flex items-center justify-center h-[160px] text-gray-600 text-xs">
                        No data
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </>
      )}
    </div>
  );
}
