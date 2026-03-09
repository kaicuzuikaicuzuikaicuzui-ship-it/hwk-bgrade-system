import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { useToast } from "../../components/common/Toast";
import { getModels, saveModel, updateModel, toggleModelActive } from "../../services/firestore";
import { SEASONS } from "../../data/constants";
import EmptyState from "../../components/common/EmptyState";
import { Plus, Edit2, Trash2, Search, X, Check, Package } from "lucide-react";
import LoadingSpinner from "../../components/common/LoadingSpinner";

export default function ModelManagement() {
  const { t } = useLang();
  const toast = useToast();
  const [models, setModels] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");
  const [showModal, setShowModal] = useState(false);
  const [editingModel, setEditingModel] = useState(null);
  const [deleteModal, setDeleteModal] = useState({ open: false, model: null });
  const [formData, setFormData] = useState({ modelCode: "", season: "SS26", fobPrice: "", isActive: true });
  const [saving, setSaving] = useState(false);

  useEffect(() => { loadModels(); }, []);

  const loadModels = async () => {
    setLoading(true);
    try {
      const data = await getModels(false); // get all models
      setModels(data);
    } catch {
      toast.error("Failed to load models");
    } finally {
      setLoading(false);
    }
  };

  const handleOpenModal = (model = null) => {
    if (model) {
      setEditingModel(model);
      setFormData({
        modelCode: model.modelCode || "",
        season: model.season || "SS26",
        fobPrice: model.fobPrice || "",
        isActive: model.isActive !== false,
      });
    } else {
      setEditingModel(null);
      setFormData({ modelCode: "", season: "SS26", fobPrice: "", isActive: true });
    }
    setShowModal(true);
  };

  const handleCloseModal = () => {
    setShowModal(false);
    setEditingModel(null);
    setFormData({ modelCode: "", season: "SS26", fobPrice: "", isActive: true });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.modelCode.trim()) { toast.error("Model code required"); return; }
    if (!formData.fobPrice || parseFloat(formData.fobPrice) <= 0) { toast.error("FOB price must be > 0"); return; }

    setSaving(true);
    try {
      const data = {
        modelCode: formData.modelCode.trim(),
        season: formData.season,
        fobPrice: parseFloat(formData.fobPrice),
        isActive: formData.isActive,
      };
      if (editingModel) {
        await updateModel(editingModel.id, data);
        toast.success("Model updated");
      } else {
        await saveModel(data);
        toast.success("Model created");
      }
      handleCloseModal();
      loadModels();
    } catch {
      toast.error(t("saveError"));
    } finally {
      setSaving(false);
    }
  };

  const handleDeactivate = async () => {
    if (!deleteModal.model) return;
    try {
      await toggleModelActive(deleteModal.model.id, false);
      toast.success("Model deactivated");
      setDeleteModal({ open: false, model: null });
      loadModels();
    } catch {
      toast.error("Failed to deactivate");
    }
  };

  const filtered = models.filter(m =>
    m.modelCode?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    m.season?.toLowerCase().includes(searchTerm.toLowerCase())
  );
  const activeModels = filtered.filter(m => m.isActive !== false);
  const inactiveModels = filtered.filter(m => m.isActive === false);

  const inputClass = "w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500";

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-xl font-bold text-white">{t("modelMgmt")}</h2>
        <button onClick={() => handleOpenModal()}
          className="flex items-center gap-2 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 text-sm">
          <Plus size={16} /> {t("addModel")}
        </button>
      </div>

      {/* Search */}
      <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
        <div className="relative">
          <Search size={18} className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input type="text" value={searchTerm} onChange={e => setSearchTerm(e.target.value)} placeholder={t("search")}
            className="w-full pl-10 pr-10 px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white text-sm outline-none focus:border-green-500" />
          {searchTerm && (
            <button onClick={() => setSearchTerm("")} className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-200">
              <X size={16} />
            </button>
          )}
        </div>
      </div>

      {loading ? (
        <div className="py-12"><LoadingSpinner size="lg" /></div>
      ) : models.length === 0 ? (
        <EmptyState />
      ) : (
        <>
          {/* Active Models */}
          <div className="bg-gray-800 rounded-xl border border-gray-700">
            <div className="p-4 border-b border-gray-700 flex items-center gap-2">
              <Check size={18} className="text-green-400" />
              <h3 className="text-sm font-semibold text-white">{t("active")} ({activeModels.length})</h3>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-gray-700">
                    <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("model")}</th>
                    <th className="px-4 py-3 text-left text-gray-400 font-semibold">{t("season")}</th>
                    <th className="px-4 py-3 text-right text-gray-400 font-semibold">{t("fobPrice")} ($)</th>
                    <th className="px-4 py-3 text-center text-gray-400 font-semibold">{t("status")}</th>
                    <th className="px-4 py-3 text-center text-gray-400 font-semibold">{t("actions")}</th>
                  </tr>
                </thead>
                <tbody>
                  {activeModels.map(m => (
                    <tr key={m.id} className="border-b border-gray-700 hover:bg-gray-750">
                      <td className="px-4 py-3">
                        <div className="flex items-center gap-2">
                          <Package size={14} className="text-gray-500" />
                          <span className="font-medium text-white">{m.modelCode}</span>
                        </div>
                      </td>
                      <td className="px-4 py-3">
                        <span className="px-2 py-0.5 bg-blue-900/50 text-blue-400 rounded text-xs">{m.season}</span>
                      </td>
                      <td className="px-4 py-3 text-right text-white font-medium">${m.fobPrice?.toFixed(2) || "0.00"}</td>
                      <td className="px-4 py-3 text-center">
                        <span className="px-2 py-0.5 bg-green-900/50 text-green-400 rounded-full text-xs font-medium">{t("active")}</span>
                      </td>
                      <td className="px-4 py-3">
                        <div className="flex items-center justify-center gap-2">
                          <button onClick={() => handleOpenModal(m)} className="p-1.5 text-blue-400 hover:bg-blue-900/30 rounded"><Edit2 size={14} /></button>
                          <button onClick={() => setDeleteModal({ open: true, model: m })} className="p-1.5 text-red-400 hover:bg-red-900/30 rounded"><Trash2 size={14} /></button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Inactive */}
          {inactiveModels.length > 0 && (
            <div className="bg-gray-800 rounded-xl border border-gray-700 opacity-75">
              <div className="p-4 border-b border-gray-700 flex items-center gap-2">
                <X size={18} className="text-gray-500" />
                <h3 className="text-sm font-semibold text-gray-400">{t("inactive")} ({inactiveModels.length})</h3>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-sm">
                  <thead>
                    <tr className="border-b border-gray-700">
                      <th className="px-4 py-3 text-left text-gray-500 font-semibold">{t("model")}</th>
                      <th className="px-4 py-3 text-left text-gray-500 font-semibold">{t("season")}</th>
                      <th className="px-4 py-3 text-right text-gray-500 font-semibold">{t("fobPrice")} ($)</th>
                      <th className="px-4 py-3 text-center text-gray-500 font-semibold">{t("actions")}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {inactiveModels.map(m => (
                      <tr key={m.id} className="border-b border-gray-700">
                        <td className="px-4 py-3 text-gray-500">{m.modelCode}</td>
                        <td className="px-4 py-3 text-gray-500">{m.season}</td>
                        <td className="px-4 py-3 text-right text-gray-500">${m.fobPrice?.toFixed(2) || "0.00"}</td>
                        <td className="px-4 py-3 text-center">
                          <button onClick={() => { toggleModelActive(m.id, true).then(loadModels); toast.success("Reactivated"); }}
                            className="text-xs text-green-400 hover:underline">Reactivate</button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </>
      )}

      {/* Add/Edit Modal */}
      {showModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          <div className="absolute inset-0 bg-black/60" onClick={handleCloseModal} />
          <div className="relative bg-gray-800 rounded-xl shadow-xl w-full max-w-md mx-4 p-6 border border-gray-700">
            <h2 className="text-lg font-semibold text-white mb-4">
              {editingModel ? "Edit Model" : "Add New Model"}
            </h2>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("model")} *</label>
                <input type="text" value={formData.modelCode} onChange={e => setFormData({ ...formData, modelCode: e.target.value })}
                  className={inputClass} placeholder="e.g., TENSAUR SPORT LITE K" required />
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("season")}</label>
                <select value={formData.season} onChange={e => setFormData({ ...formData, season: e.target.value })} className={inputClass}>
                  {SEASONS.map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-xs text-gray-400 mb-1">{t("fobPrice")} (USD) *</label>
                <input type="number" step="0.01" min="0" value={formData.fobPrice}
                  onChange={e => setFormData({ ...formData, fobPrice: e.target.value })}
                  className={inputClass} placeholder="0.00" required />
              </div>
              <div className="flex items-center gap-2">
                <input type="checkbox" id="isActive" checked={formData.isActive}
                  onChange={e => setFormData({ ...formData, isActive: e.target.checked })}
                  className="w-4 h-4 accent-green-500" />
                <label htmlFor="isActive" className="text-sm text-gray-300">{t("active")}</label>
              </div>
              <div className="flex gap-3 pt-2">
                <button type="button" onClick={handleCloseModal}
                  className="flex-1 px-4 py-2 bg-gray-700 text-gray-300 rounded-lg hover:bg-gray-600 text-sm">{t("cancel")}</button>
                <button type="submit" disabled={saving}
                  className="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 text-sm disabled:opacity-50">
                  {saving ? t("loading") : editingModel ? "Update" : "Create"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Delete Confirmation */}
      {deleteModal.open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          <div className="absolute inset-0 bg-black/60" onClick={() => setDeleteModal({ open: false, model: null })} />
          <div className="relative bg-gray-800 rounded-xl shadow-xl w-full max-w-sm mx-4 p-6 border border-gray-700">
            <h3 className="text-lg font-semibold text-white mb-2">Deactivate Model</h3>
            <p className="text-sm text-gray-400 mb-4">
              Deactivate &quot;{deleteModal.model?.modelCode}&quot;? It will no longer appear in entry forms.
            </p>
            <div className="flex gap-3">
              <button onClick={() => setDeleteModal({ open: false, model: null })}
                className="flex-1 px-4 py-2 bg-gray-700 text-gray-300 rounded-lg hover:bg-gray-600 text-sm">{t("cancel")}</button>
              <button onClick={handleDeactivate}
                className="flex-1 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 text-sm">{t("confirm")}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
