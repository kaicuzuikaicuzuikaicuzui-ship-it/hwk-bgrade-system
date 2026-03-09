import { AlertTriangle, TrendingUp, TrendingDown } from "lucide-react";

export default function KPICard({ title, value, unit, target, prevValue, color = "green", isAlert = false }) {
  const numVal = parseFloat(value) || 0;
  const prevNum = parseFloat(prevValue);
  const hasTrend = !isNaN(prevNum) && prevNum !== numVal;
  const trendUp = numVal > prevNum;

  return (
    <div className={`bg-gray-800 rounded-xl p-5 border ${isAlert ? "border-red-500 animate-pulse-red" : "border-gray-700"}`}>
      <div className="flex items-start justify-between">
        <div>
          <p className="text-xs text-gray-400 uppercase tracking-wide mb-1">{title}</p>
          <p className={`text-2xl font-bold ${isAlert ? "text-red-400" : "text-white"}`}>
            {value}{unit && <span className="text-sm ml-1 text-gray-400">{unit}</span>}
          </p>
          {hasTrend && (
            <div className={`flex items-center gap-1 mt-1 text-xs ${trendUp ? "text-red-400" : "text-green-400"}`}>
              {trendUp ? <TrendingUp size={14} /> : <TrendingDown size={14} />}
              <span>vs prev</span>
            </div>
          )}
        </div>
        {isAlert && <AlertTriangle size={20} className="text-red-400 animate-bounce" />}
      </div>
      {target !== undefined && (
        <div className="mt-3">
          <div className="flex justify-between text-xs text-gray-500 mb-1">
            <span>Target: {target}</span>
          </div>
          <div className="h-1.5 bg-gray-700 rounded-full overflow-hidden">
            <div
              className={`h-full rounded-full ${isAlert ? "bg-red-500" : "bg-green-500"}`}
              style={{ width: `${Math.min((numVal / (parseFloat(target) || 1)) * 100, 100)}%` }}
            />
          </div>
        </div>
      )}
    </div>
  );
}
