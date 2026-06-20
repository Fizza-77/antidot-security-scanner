import { useState, useCallback } from "react";

export function useToast() {
  const [toasts, setToasts] = useState([]);

  const show = useCallback((message, type = "info") => {
    const id = Date.now();
    setToasts((t) => [...t, { id, message, type }]);
    setTimeout(() => setToasts((t) => t.filter((x) => x.id !== id)), 3500);
  }, []);

  return { toasts, show };
}

export function ToastContainer({ toasts }) {
  if (!toasts.length) return null;
  const colors = {
    info: "border-blue-500/30 bg-blue-500/10 text-blue-300",
    success: "border-green-500/30 bg-green-500/10 text-green-300",
    error: "border-red-500/30 bg-red-500/10 text-red-300",
  };
  return (
    <div className="fixed bottom-6 right-6 z-50 space-y-2">
      {toasts.map((t) => (
        <div
          key={t.id}
          className={`px-4 py-3 rounded-lg border backdrop-blur-xl shadow-lg text-sm font-medium animate-slide-in ${colors[t.type] || colors.info}`}
        >
          {t.message}
        </div>
      ))}
    </div>
  );
}
