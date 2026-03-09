import { Database } from "lucide-react";
import { Link } from "react-router-dom";

export default function EmptyState({ message = "No data found", actionLabel, onAction, actionLink }) {
  return (
    <div className="flex flex-col items-center justify-center py-16 text-center">
      <div className="w-16 h-16 rounded-full bg-gray-700 flex items-center justify-center mb-4">
        <Database size={32} className="text-gray-500" />
      </div>
      <p className="text-gray-400 mb-4">{message}</p>
      {actionLabel && actionLink && (
        <Link to={actionLink} className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors">
          {actionLabel}
        </Link>
      )}
      {actionLabel && onAction && (
        <button onClick={onAction} className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors">
          {actionLabel}
        </button>
      )}
    </div>
  );
}
