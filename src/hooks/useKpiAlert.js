import { useState, useEffect } from "react";
import { BUILDINGS, KPI_TARGET } from "../data/constants";

export function useKpiAlert(todayEntries, todayScans) {
  const [alerts, setAlerts] = useState([]);

  useEffect(() => {
    const newAlerts = [];
    BUILDINGS.forEach(building => {
      const bgradeQty = todayEntries
        .filter(e => e.building === building)
        .reduce((sum, e) => sum + (e.quantity || 0), 0);
      const scanQty = todayScans
        .filter(s => s.building === building)
        .reduce((sum, s) => sum + (s.scanQty || 0), 0);

      if (scanQty > 0) {
        const pct = bgradeQty / scanQty;
        if (pct > KPI_TARGET) {
          newAlerts.push({
            building,
            percentage: (pct * 100).toFixed(3),
            bgradeQty,
            scanQty,
          });
        }
      }
    });
    setAlerts(newAlerts);
  }, [todayEntries, todayScans]);

  return alerts;
}
