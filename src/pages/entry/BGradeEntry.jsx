import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { saveBGradeEntries, getModels } from "../../services/firestore";
import { BUILDINGS, LINES, DECISIONS, ISSUE_PARTS, ROOT_CAUSES, FOUND_FROM, FOB_BGRADE_RATE } from "../../data/constants";
import { DEFECTS } from "../../data/defects";
import SearchableSelect from "../../components/common/SearchableSelect";
import { Plus, Trash2, Save } from "lucide-react";
import { format } from "date-fns";

const emptyRow = () => ({
  id: Date.now() + Math.random(),
  modelCode: "", poNo: "", pgsc: "", size: "", quantity: 1,
  defectNo: "", decision: "", issuePart: "", pic: "", foundFrom: "",
  rootCause: "", fobPrice: 0, remark: "",
});

export default function BGradeEntry() {
  const { t, lang } = useLang();
  const toast = useToast();
  const [date, setDate] = useState(format(new Date(), "yyyy-MM-dd"));
  const [building, setBuilding] = useState("");
  const [line, setLine] = useState("");
  const [rows, setRows] = useState([emptyRow()]);
  const [models, setModels] = useState([]);
  const [saving, setSaving] = useState(false);

  useEffect(() => { getModels(true).then(setModels).catch(() => {}); }, []);

  const lines = building ? LINES[building] || [] : [];

  const defectOptions = DEFECTS.map(d => ({
    value: String(d.no),
    label: `${d.no}. ${lang === "kr" ? d.kr : lang === "vi" ? d.vi : d.en}`,
    ctq: d.ctq,
  }));

  const modelOptions = models.map(m => ({
    value: m.modelCode,
    label: m.modelCode,
    fobPrice: m.fobPrice,
  }));

  const updateRow = (idx, field, value) => {
    setRows(prev => prev.map((r, i) => {
      if (i !== idx) return r;
      const updated = { ...r, [field]: value };
      if (field === "modelCode") {
        const model = models.find(m => m.modelCode === value);
        if (model) updated.fobPrice = model.fobPrice || 0;
      }
      if (field === "defectNo") {
        const defect = DEFECTS.find(d => d.no === Number(value));
        if (defect) updated.ctq = defect.ctq;
      }
      return updated;
    }));
  };

  const removeRow = (idx) => {
    if (rows.length === 1) return;
    setRows(prev => prev.filter((_, i) => i !== idx));
  };

  const addRow = () => setRows(prev => [...prev, emptyRow()]);

  const calcFobImpact = (row) => ((row.fobPrice || 0) * FOB_BGRADE_RATE * (row.quantity || 0)).toFixed(2);

  const handleSave = async () => {
    if (!building || !line) { toast.error("Select building and line"); return; }
    const validRows = rows.filter(r => r.modelCode && r.defectNo && r.quantity > 0);
    if (validRows.length === 0) { toast.error("Add at least one valid entry"); return; }

    setSaving(true);
    try {
      const entries = validRows.map(r => ({
        date: new Date(date),
        building, line,
        modelCode: r.modelCode, poNo: r.poNo, pgsc: r.pgsc,
        size: parseFloat(r.size) || 0,
        quantity: parseInt(r.quantity) || 0,
        defectNo: parseInt(r.defectNo),
        decision: r.decision, issuePart: r.issuePart,
        pic: r.pic, foundFrom: r.foundFrom, rootCause: r.rootCause,
        fobPrice: parseFloat(r.fobPrice) || 0,
        remark: r.remark,
      }));
      await saveBGradeEntries(entries);
      const totalQty = entries.reduce((s, e) => s + e.quantity, 0);
      toast.success(`${entries.length} entries saved (${totalQty} ${t("pairs")})`);
      setRows([emptyRow()]);
    } catch (err) {
      toast.error(t("saveError"));
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-bold text-white">{t("entry")}</h2>

      {/* Header fields */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 bg-gray-800 rounded-xl p-4 border border-gray-700">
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
      </div>

      {/* Entry rows - mobile card / desktop table */}
      <div className="space-y-3">
        {rows.map((row, idx) => (
          <div key={row.id} className="bg-gray-800 rounded-xl p-4 border border-gray-700">
            <div className="flex justify-between items-center mb-3">
              <span className="text-xs text-gray-400">#{idx + 1}</span>
              <button onClick={() => removeRow(idx)} className="text-red-400 hover:text-red-300" disabled={rows.length === 1}>
                <Trash2 size={16} />
              </button>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("model")}</label>
                <SearchableSelect options={modelOptions} value={row.modelCode} onChange={v => updateRow(idx, "modelCode", v)} placeholder="Model" displayKey="label" valueKey="value" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("poNo")}</label>
                <input value={row.poNo} onChange={e => updateRow(idx, "poNo", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("pgsc")}</label>
                <input value={row.pgsc} onChange={e => updateRow(idx, "pgsc", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("size")}</label>
                <input type="number" step="0.5" min="1" max="15" value={row.size} onChange={e => updateRow(idx, "size", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("qty")}</label>
                <input type="number" min="1" value={row.quantity} onChange={e => updateRow(idx, "quantity", parseInt(e.target.value) || 0)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("defect")}</label>
                <SearchableSelect options={defectOptions} value={row.defectNo} onChange={v => updateRow(idx, "defectNo", v)} placeholder="Defect" groupBy="ctq" displayKey="label" valueKey="value" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("ctq")}</label>
                <input value={row.ctq || (row.defectNo ? DEFECTS.find(d => d.no === Number(row.defectNo))?.ctq || "" : "")} readOnly
                  className="w-full px-2 py-2 bg-gray-600 border border-gray-600 rounded-lg text-gray-300 text-sm" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("decision")}</label>
                <select value={row.decision} onChange={e => updateRow(idx, "decision", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                  <option value="">--</option>
                  {DECISIONS.map(d => <option key={d} value={d}>{d}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("issuePart")}</label>
                <select value={row.issuePart} onChange={e => updateRow(idx, "issuePart", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                  <option value="">--</option>
                  {ISSUE_PARTS.map(p => <option key={p} value={p}>{p}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("pic")}</label>
                <input value={row.pic} onChange={e => updateRow(idx, "pic", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("foundFrom")}</label>
                <select value={row.foundFrom} onChange={e => updateRow(idx, "foundFrom", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                  <option value="">--</option>
                  {FOUND_FROM.map(f => <option key={f} value={f}>{f}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("rootCause")}</label>
                <select value={row.rootCause} onChange={e => updateRow(idx, "rootCause", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500">
                  <option value="">--</option>
                  {ROOT_CAUSES.map(r => <option key={r} value={r}>{r}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("fobPrice")} ($)</label>
                <input type="number" step="0.01" value={row.fobPrice} onChange={e => updateRow(idx, "fobPrice", parseFloat(e.target.value) || 0)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("fobImpact")} ($)</label>
                <input value={calcFobImpact(row)} readOnly
                  className="w-full px-2 py-2 bg-gray-600 border border-gray-600 rounded-lg text-gray-300 text-sm" />
              </div>
              <div className="col-span-2 sm:col-span-1">
                <label className="block text-xs text-gray-400 mb-1">{t("remark")}</label>
                <input value={row.remark} onChange={e => updateRow(idx, "remark", e.target.value)}
                  className="w-full px-2 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="flex gap-3">
        <button onClick={addRow} className="flex items-center gap-2 px-4 py-2 bg-gray-700 text-gray-300 rounded-lg hover:bg-gray-600 transition-colors">
          <Plus size={18} /> {t("addRow")}
        </button>
        <button onClick={handleSave} disabled={saving}
          className="flex items-center gap-2 px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors disabled:opacity-50">
          <Save size={18} /> {saving ? t("loading") : t("save")}
        </button>
      </div>
    </div>
  );
}
