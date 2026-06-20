import { Outlet } from "react-router-dom";
import Sidebar from "./Sidebar";
import TopBar from "./TopBar";
import { useScanResults, useUploadScan } from "../hooks/useScan";
import { ToastContainer, useToast } from "../components/ui/Toast";

export default function AppLayout() {
  const { data } = useScanResults();
  const upload = useUploadScan();
  const { toasts, show } = useToast();

  const handleUpload = async (files) => {
    try {
      const result = await upload.mutateAsync(files);
      show(`Scan complete — ${result.summary?.total ?? 0} finding(s)`, "success");
    } catch (err) {
      show(err?.response?.data?.detail || "Upload failed. Is the API running?", "error");
    }
  };

  return (
    <div className="min-h-screen bg-antidot-bg">
      <Sidebar />
      <div className="ml-60 flex flex-col min-h-screen">
        <TopBar
          projectName={data?.project_name || "No project"}
          onUpload={handleUpload}
          uploading={upload.isPending}
        />
        <main className="flex-1 p-6 animate-fade-in">
          <Outlet context={{ showToast: show }} />
        </main>
      </div>
      <ToastContainer toasts={toasts} />
    </div>
  );
}
