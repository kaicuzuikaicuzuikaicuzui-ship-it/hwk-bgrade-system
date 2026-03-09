import * as XLSX from "xlsx";
import { format } from "date-fns";

const fmtDate = (d) => {
  if (!d) return "";
  const dt = d instanceof Date ? d : d.toDate ? d.toDate() : new Date(d);
  return format(dt, "dd/MM/yyyy");
};

export function exportToExcel(data, filename = "bgrade_export") {
  if (!data || data.length === 0) return;

  const rows = data.map(e => ({
    "DATE": fmtDate(e.date),
    "MONTH": e.month || "",
    "WEEK": e.week || "",
    "BUILDING": e.building || "",
    "LINE": e.line || "",
    "MODEL": e.modelCode || "",
    "PO NO": e.poNo || "",
    "PGSC": e.pgsc || "",
    "SIZE": e.size || "",
    "QTY": e.quantity || 0,
    "DECISION": e.decision || "",
    "DEFECT": e.defectNameEn || "",
    "CTQ": e.ctq || "",
    "ISSUE PART": e.issuePart || "",
    "PIC": e.pic || "",
    "FOUND FROM": e.foundFrom || "",
    "ROOT CAUSE": e.rootCause || "",
    "FOB PRICE": e.fobPrice || 0,
    "FOB IMPACT (40%)": e.fobImpact || 0,
    "TOTAL COST": e.totalFobCost || 0,
    "REMARK": e.remark || "",
  }));

  const ws = XLSX.utils.json_to_sheet(rows);
  ws["!cols"] = [
    { wch: 12 }, { wch: 10 }, { wch: 6 }, { wch: 8 }, { wch: 10 },
    { wch: 25 }, { wch: 12 }, { wch: 12 }, { wch: 6 }, { wch: 8 },
    { wch: 15 }, { wch: 35 }, { wch: 12 }, { wch: 15 }, { wch: 12 },
    { wch: 15 }, { wch: 25 }, { wch: 10 }, { wch: 12 }, { wch: 10 },
    { wch: 30 },
  ];

  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, ws, "B GRADE DATA");
  XLSX.writeFile(wb, `${filename}_${format(new Date(), "yyyyMMdd_HHmmss")}.xlsx`);
}

export function exportScansToExcel(data, filename = "daily_scans") {
  if (!data || data.length === 0) return;

  const rows = data.map(s => ({
    "DATE": fmtDate(s.date),
    "BUILDING": s.building || "",
    "LINE": s.line || "",
    "SCAN QTY": s.scanQty || 0,
  }));

  const ws = XLSX.utils.json_to_sheet(rows);
  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, ws, "DAILY SCANS");
  XLSX.writeFile(wb, `${filename}_${format(new Date(), "yyyyMMdd_HHmmss")}.xlsx`);
}

export function exportReportToExcel(reportData, filename = "bgrade_report") {
  const wb = XLSX.utils.book_new();

  // Summary
  const summaryData = [
    ["HWK B-GRADE REPORT"],
    [""],
    ["Period", reportData.period || ""],
    ["Generated", format(new Date(), "dd/MM/yyyy HH:mm")],
    [""],
    ["SUMMARY"],
    ["Total B-Grade", reportData.totalBGrade || 0],
    ["Total Production", reportData.totalProduction || 0],
    ["B-Grade %", `${(reportData.percentage || 0).toFixed(3)}%`],
    ["FOB Cost Impact", `$${(reportData.totalFobCost || 0).toFixed(2)}`],
  ];
  XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(summaryData), "Summary");

  // By Building
  if (reportData.byBuilding) {
    const buildingData = [
      ["Building", "B-Grade", "Production", "%", "Status"],
      ...Object.entries(reportData.byBuilding).map(([b, d]) => [
        b, d.bgrade || 0, d.production || 0,
        d.production > 0 ? ((d.bgrade / d.production) * 100).toFixed(3) + "%" : "0%",
        d.production > 0 && (d.bgrade / d.production) * 100 > 0.1 ? "OVER" : "OK",
      ]),
    ];
    XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(buildingData), "By Building");
  }

  // Top Defects
  if (reportData.topDefects) {
    const defectData = [
      ["Rank", "Defect", "CTQ", "Qty", "%"],
      ...reportData.topDefects.map((d, i) => [
        i + 1, d.name, d.ctq, d.qty,
        reportData.totalBGrade > 0 ? ((d.qty / reportData.totalBGrade) * 100).toFixed(1) + "%" : "0%",
      ]),
    ];
    XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(defectData), "Top Defects");
  }

  // Detail
  if (reportData.entries) {
    const detailRows = reportData.entries.map(e => ({
      "DATE": fmtDate(e.date),
      "BUILDING": e.building || "",
      "LINE": e.line || "",
      "MODEL": e.modelCode || "",
      "DEFECT": e.defectNameEn || "",
      "QTY": e.quantity || 0,
      "DECISION": e.decision || "",
      "COST": e.totalFobCost || 0,
    }));
    XLSX.utils.book_append_sheet(wb, XLSX.utils.json_to_sheet(detailRows), "Detail");
  }

  XLSX.writeFile(wb, `${filename}_${format(new Date(), "yyyyMMdd_HHmmss")}.xlsx`);
}

export default exportToExcel;
