import { useEffect, useState } from "react";
import Icon from "../components/Icon.jsx";
import StatCard from "../components/StatCard.jsx";
import { getDocumentStats } from "../services/api.js";

export default function DashboardPage({ status, onNavigate }) {
  const [stats, setStats] = useState(null);
  const [statsError, setStatsError] = useState("");

  useEffect(() => {
    let active = true;
    getDocumentStats().then((result) => {
      if (active) setStats(result);
    }).catch((error) => {
      if (active) setStatsError(error.message);
    });
    return () => { active = false; };
  }, []);

  return (
    <div className="page-content dashboard-page">
      <section className="welcome-banner">
        <div className="welcome-copy">
          <div className="eyebrow"><span className="eyebrow-dot" /> YOUR AI WORKSPACE</div>
          <h2>Knowledge, at your fingertips.</h2>
          <p>Upload your documents, then ask questions and get answers grounded in your own knowledge.</p>
          <button className="button button-light" onClick={() => onNavigate("chat")}>Start a conversation <Icon name="arrow" size={16} /></button>
        </div>
        <div className="welcome-art" aria-hidden="true">
          <div className="orbit orbit-one" /><div className="orbit orbit-two" />
          <div className="art-card art-card-back"><span /><i /><i /></div>
          <div className="art-card art-card-front"><Icon name="sparkle" size={22} /><span /><span /></div>
        </div>
      </section>

      <div className="section-heading">
        <div><h2>Workspace overview</h2><p>Live metrics from your connected backend</p></div>
        <span className="refresh-label"><Icon name="pulse" size={15} /> Live data</span>
      </div>
      <section className="stats-grid" aria-label="Workspace statistics">
        <StatCard label="Total documents" value="—" detail="Document count isn’t exposed by the API" icon="documents" tone="blue" />
        <StatCard label="Indexed chunks" value={stats ? Number(stats.total_chunks).toLocaleString() : "—"} detail={stats ? `Stored in ${stats.collection}` : statsError ? "Unable to load statistics" : "Loading backend statistics"} icon="layers" tone="violet" />
        <StatCard label="Backend status" value={status.state === "connected" ? "Online" : status.state === "checking" ? "Checking" : "Offline"} detail={status.state === "connected" ? "API is responding" : status.state === "disconnected" ? "Check that the API is running" : "Contacting your API"} icon="pulse" tone={status.state === "connected" ? "green" : "amber"} />
      </section>
      {statsError && <div className="notice notice-error stats-error" role="alert">{statsError}</div>}

      <div className="section-heading quick-heading"><div><h2>Quick actions</h2><p>Pick up where you left off</p></div></div>
      <section className="quick-actions">
        <button className="action-card" onClick={() => onNavigate("documents")}>
          <span className="action-icon action-icon-blue"><Icon name="upload" size={20} /></span>
          <span className="action-copy"><strong>Upload a document</strong><small>Add PDFs to your searchable knowledge base</small></span>
          <Icon name="arrow" size={18} className="action-arrow" />
        </button>
        <button className="action-card" onClick={() => onNavigate("chat")}>
          <span className="action-icon action-icon-purple"><Icon name="chat" size={20} /></span>
          <span className="action-copy"><strong>Ask your documents</strong><small>Get answers with relevant source references</small></span>
          <Icon name="arrow" size={18} className="action-arrow" />
        </button>
      </section>
      <div className="api-note"><Icon name="clock" size={16} /><span>Document totals are not available in the current API. Indexed chunk totals are shown directly from the backend.</span></div>
    </div>
  );
}
