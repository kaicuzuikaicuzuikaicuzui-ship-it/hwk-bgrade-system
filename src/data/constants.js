export const BUILDINGS = ["RG A", "RG B", "RG C", "RG D"];

export const LINES = {
  "RG A": ["ASC 01-1","ASC 01-2","ASC 02-1","ASC 02-2","ASC 03-1","ASC 03-2"],
  "RG B": ["ASC 04-1","ASC 04-2","ASC 05-1","ASC 05-2","ASC 06-1","ASC 06-2"],
  "RG C": ["ASC 07-1","ASC 07-2","ASC 08-1","ASC 08-2","ASC 09-1","ASC 09-2"],
  "RG D": ["ASC 10-1","ASC 10-2","ASC 11-1","ASC 11-2"],
};

export const DECISIONS = ["CAN NOT REPAIR","CAN REPAIR","AQL","REPACKING"];
export const ISSUE_PARTS = ["UPPER","BOTTOM","INSOLE","LACE","TONGUE","WHOLE SHOE"];
export const ROOT_CAUSES = ["OPERATOR ERROR","MATERIAL DEFECT","MACHINE ISSUE","DESIGN ISSUE","PROCESS GAP"];
export const SEASONS = ["SS25","FW25","SS26","FW26"];
export const FOUND_FROM = ["LINE INSPECTION","AQL","FINAL CHECK","CUSTOMER RETURN"];

export const KPI_TARGET = 0.001;          // 0.10%
export const FOB_BGRADE_RATE = 0.40;      // 40%

export const CTQ_COLORS = {
  Durability: "#ef4444",
  Appearance: "#f97316",
  COLOR:      "#eab308",
};

export const BUILDING_COLORS = {
  "RG A": "#3b82f6",
  "RG B": "#10b981",
  "RG C": "#f59e0b",
  "RG D": "#8b5cf6",
};
