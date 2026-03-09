import { useState, useEffect } from "react";
import { useLang } from "../../contexts/LangContext";
import { Menu, LogOut } from "lucide-react";
import { auth } from "../../services/firebase";
import { signOut } from "firebase/auth";
import { useNavigate } from "react-router-dom";

const LANGS = [
  { code: "en", flag: "\ud83c\uddfa\ud83c\uddf8", label: "EN" },
  { code: "vi", flag: "\ud83c\uddfb\ud83c\uddf3", label: "VI" },
  { code: "kr", flag: "\ud83c\uddf0\ud83c\uddf7", label: "KR" },
];

export default function Header({ onMenuClick }) {
  const { lang, changeLang, t } = useLang();
  const [time, setTime] = useState("");
  const navigate = useNavigate();
  const user = auth.currentUser;

  useEffect(() => {
    const tick = () => {
      setTime(new Date().toLocaleTimeString("en-GB", { timeZone: "Asia/Ho_Chi_Minh", hour12: false }));
    };
    tick();
    const id = setInterval(tick, 1000);
    return () => clearInterval(id);
  }, []);

  const handleLogout = async () => {
    await signOut(auth);
    navigate("/login");
  };

  return (
    <header className="bg-gray-900 border-b border-gray-700 px-4 py-3">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <button onClick={onMenuClick} className="lg:hidden text-gray-400 hover:text-white">
            <Menu size={24} />
          </button>
          <span className="font-bold text-green-400 text-sm tracking-wider">HWK B-GRADE</span>
        </div>

        <span className="font-mono text-white text-sm hidden md:block">{time}</span>

        <div className="flex items-center gap-3">
          <div className="flex gap-1">
            {LANGS.map((l) => (
              <button
                key={l.code}
                onClick={() => changeLang(l.code)}
                className={`px-2 py-1 text-xs rounded transition-colors ${
                  lang === l.code
                    ? "bg-green-600 text-white"
                    : "text-gray-400 hover:text-white hover:bg-gray-700"
                }`}
              >
                {l.flag} {l.label}
              </button>
            ))}
          </div>

          {user && (
            <span className="text-xs text-gray-400 hidden sm:inline">{user.email}</span>
          )}
          <button
            onClick={handleLogout}
            className="p-2 text-gray-400 hover:text-red-400 transition-colors"
            title={t("logout")}
          >
            <LogOut size={18} />
          </button>
        </div>
      </div>
    </header>
  );
}
