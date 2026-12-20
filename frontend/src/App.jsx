import { useState } from "react";
import Header from "./components/Header.jsx";
import Sidebar from "./components/Sidebar.jsx";
import ChatPage from "./pages/ChatPage.jsx";
import DashboardPage from "./pages/DashboardPage.jsx";
import DocumentsPage from "./pages/DocumentsPage.jsx";
import SettingsPage from "./pages/SettingsPage.jsx";
import useBackendStatus from "./hooks/useBackendStatus.js";

export default function App() {
  const [activePage, setActivePage] = useState("dashboard");
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const status = useBackendStatus();

  const navigate = (page) => {
    setActivePage(page);
    setSidebarOpen(false);
  };

  return (
    <div className="app-shell">
      <Sidebar activePage={activePage} onNavigate={navigate} open={sidebarOpen} onClose={() => setSidebarOpen(false)} />
      <div className="app-main">
        <Header activePage={activePage} status={status} onMenuClick={() => setSidebarOpen(true)} />
        <main className={activePage === "chat" ? "main-content main-chat" : "main-content"}>
          {activePage === "dashboard" && <DashboardPage status={status} onNavigate={navigate} />}
          {activePage === "documents" && <DocumentsPage />}
          {activePage === "chat" && <ChatPage />}
          {activePage === "settings" && <SettingsPage status={status} />}
        </main>
      </div>
    </div>
  );
}
