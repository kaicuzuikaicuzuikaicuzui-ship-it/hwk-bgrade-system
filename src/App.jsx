import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { useEffect, useState } from "react";
import { onAuthStateChanged } from "firebase/auth";
import { auth } from "./services/firebase";
import { LangProvider } from "./contexts/LangContext";
import { ToastProvider } from "./components/common/Toast";
import Layout from "./components/layout/Layout";
import Login from "./pages/auth/Login";
import Dashboard from "./pages/dashboard/Dashboard";
import BGradeEntry from "./pages/entry/BGradeEntry";
import ScanEntry from "./pages/entry/ScanEntry";
import DailyReport from "./pages/reports/DailyReport";
import CostReport from "./pages/reports/CostReport";
import RepackingTracker from "./pages/reports/RepackingTracker";
import ReportGenerator from "./pages/reports/ReportGenerator";
import ParetoAnalysis from "./pages/analytics/ParetoAnalysis";
import ModelPerformance from "./pages/analytics/ModelPerformance";
import LineHeatmap from "./pages/analytics/LineHeatmap";
import ModelManagement from "./pages/admin/ModelManagement";

function ProtectedRoute({ user, children }) {
  if (!user) return <Navigate to="/login" replace />;
  return children;
}

export default function App() {
  const [user, setUser] = useState(undefined);
  useEffect(() => onAuthStateChanged(auth, setUser), []);
  if (user === undefined) return <div className="flex items-center justify-center h-screen bg-gray-900 text-white">Loading...</div>;

  return (
    <LangProvider>
      <ToastProvider>
        <BrowserRouter>
          <Routes>
            <Route path="/login" element={user ? <Navigate to="/dashboard" /> : <Login />} />
            <Route path="/" element={<ProtectedRoute user={user}><Layout /></ProtectedRoute>}>
              <Route index element={<Navigate to="/dashboard" />} />
              <Route path="dashboard" element={<Dashboard />} />
              <Route path="entry" element={<BGradeEntry />} />
              <Route path="scan-entry" element={<ScanEntry />} />
              <Route path="report/daily" element={<DailyReport />} />
              <Route path="report/cost" element={<CostReport />} />
              <Route path="repacking" element={<RepackingTracker />} />
              <Route path="reports/generate" element={<ReportGenerator />} />
              <Route path="analytics/pareto" element={<ParetoAnalysis />} />
              <Route path="analytics/models" element={<ModelPerformance />} />
              <Route path="analytics/heatmap" element={<LineHeatmap />} />
              <Route path="admin/models" element={<ModelManagement />} />
            </Route>
          </Routes>
        </BrowserRouter>
      </ToastProvider>
    </LangProvider>
  );
}
