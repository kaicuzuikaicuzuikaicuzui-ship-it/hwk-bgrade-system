import { useState, useRef, useEffect } from "react";
import { ChevronDown, Search } from "lucide-react";

export default function SearchableSelect({ options, value, onChange, placeholder = "Select...", groupBy, displayKey = "label", valueKey = "value" }) {
  const [open, setOpen] = useState(false);
  const [search, setSearch] = useState("");
  const ref = useRef(null);

  useEffect(() => {
    const handler = (e) => { if (ref.current && !ref.current.contains(e.target)) setOpen(false); };
    document.addEventListener("mousedown", handler);
    return () => document.removeEventListener("mousedown", handler);
  }, []);

  const filtered = options.filter(opt => {
    const label = typeof opt === "string" ? opt : opt[displayKey] || "";
    return label.toLowerCase().includes(search.toLowerCase());
  });

  const grouped = groupBy
    ? filtered.reduce((acc, opt) => {
        const group = opt[groupBy] || "Other";
        if (!acc[group]) acc[group] = [];
        acc[group].push(opt);
        return acc;
      }, {})
    : null;

  const selectedLabel = (() => {
    if (!value) return "";
    const found = options.find(o => (typeof o === "string" ? o : o[valueKey]) === value);
    return found ? (typeof found === "string" ? found : found[displayKey]) : value;
  })();

  return (
    <div className="relative" ref={ref}>
      <button
        type="button"
        onClick={() => setOpen(!open)}
        className="w-full flex items-center justify-between px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-sm text-white hover:border-gray-500 transition-colors text-left"
      >
        <span className={value ? "text-white" : "text-gray-400"}>{selectedLabel || placeholder}</span>
        <ChevronDown size={16} className="text-gray-400 flex-shrink-0" />
      </button>

      {open && (
        <div className="absolute z-50 mt-1 w-full bg-gray-700 border border-gray-600 rounded-lg shadow-xl max-h-60 overflow-hidden">
          <div className="p-2 border-b border-gray-600">
            <div className="relative">
              <Search size={14} className="absolute left-2 top-1/2 -translate-y-1/2 text-gray-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                className="w-full pl-7 pr-3 py-1.5 bg-gray-800 border border-gray-600 rounded text-sm text-white placeholder-gray-500 outline-none focus:border-green-500"
                placeholder="Search..."
                autoFocus
              />
            </div>
          </div>
          <div className="overflow-y-auto max-h-48">
            {grouped ? (
              Object.entries(grouped).map(([group, items]) => (
                <div key={group}>
                  <div className="px-3 py-1 text-xs font-semibold text-gray-400 uppercase bg-gray-800">{group}</div>
                  {items.map((opt, i) => {
                    const val = typeof opt === "string" ? opt : opt[valueKey];
                    const label = typeof opt === "string" ? opt : opt[displayKey];
                    return (
                      <button
                        key={i}
                        type="button"
                        onClick={() => { onChange(val); setOpen(false); setSearch(""); }}
                        className={`w-full text-left px-3 py-2 text-sm hover:bg-gray-600 transition-colors ${val === value ? "bg-green-600/20 text-green-400" : "text-white"}`}
                      >
                        {label}
                      </button>
                    );
                  })}
                </div>
              ))
            ) : (
              filtered.map((opt, i) => {
                const val = typeof opt === "string" ? opt : opt[valueKey];
                const label = typeof opt === "string" ? opt : opt[displayKey];
                return (
                  <button
                    key={i}
                    type="button"
                    onClick={() => { onChange(val); setOpen(false); setSearch(""); }}
                    className={`w-full text-left px-3 py-2 text-sm hover:bg-gray-600 transition-colors ${val === value ? "bg-green-600/20 text-green-400" : "text-white"}`}
                  >
                    {label}
                  </button>
                );
              })
            )}
            {filtered.length === 0 && <p className="px-3 py-2 text-sm text-gray-400">No results</p>}
          </div>
        </div>
      )}
    </div>
  );
}
