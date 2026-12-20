import Icon from "../components/Icon.jsx";
import { getApiBaseUrl } from "../services/api.js";

function ServiceRow({ label, value, detail, icon, online }) {
  return (
    <div className="service-row">
      <div className="service-icon"><Icon name={icon} size={19} /></div>
      <div className="service-copy"><strong>{label}</strong><span>{detail}</span></div>
      {online !== undefined && <span className={`service-status${online ? " service-online" : ""}`}><i />{online ? "Connected" : "Not confirmed"}</span>}
      <div className="service-value">{value}</div>
    </div>
  );
}

export default function SettingsPage({ status }) {
  return (
    <div className="page-content settings-page">
      <section className="panel settings-intro">
        <div className="settings-intro-icon"><Icon name="settings" size={22} /></div>
        <div><h2>Connected services</h2><p>These details reflect the current backend configuration. Change service settings in your backend environment.</p></div>
      </section>
      <section className="panel services-panel">
        <div className="panel-heading"><div><h3>AI infrastructure</h3><p>Service configuration reported by or used by the backend</p></div></div>
        <div className="service-list">
          <ServiceRow label="FastAPI backend" detail="API base URL" value={getApiBaseUrl()} icon="pulse" online={status.state === "connected"} />
          <ServiceRow label="Large language model" detail="Answer generation" value={status.health?.model || "qwen2.5:0.5b"} icon="sparkle" />
          <ServiceRow label="Embedding model" detail="Document and question embeddings" value="all-minilm" icon="layers" />
          <ServiceRow label="Vector database" detail="Document chunk storage and retrieval" value="ChromaDB" icon="documents" />
        </div>
      </section>
      <div className="settings-note"><Icon name="clock" size={16} /><span>Configuration is read-only here. To change models or storage settings, update the backend configuration and restart the API.</span></div>
    </div>
  );
}
