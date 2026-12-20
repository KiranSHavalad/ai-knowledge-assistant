import Icon from "./Icon.jsx";

const titles = {
  dashboard: ["Dashboard", "Your knowledge workspace at a glance"],
  documents: ["Documents", "Manage the knowledge available to your assistant"],
  chat: ["AI Chat", "Ask questions grounded in your documents"],
  settings: ["Settings", "View your connected AI services"],
};

export default function Header({ activePage, status, onMenuClick }) {
  const [title, subtitle] = titles[activePage];
  return (
    <header className="topbar">
      <button className="icon-button menu-button" aria-label="Open navigation" onClick={onMenuClick}>
        <span className="menu-lines"><i /><i /><i /></span>
      </button>
      <div className="page-heading">
        <h1>{title}</h1>
        <p>{subtitle}</p>
      </div>
      <div className={`connection-pill connection-${status.state}`} role="status">
        <span className="connection-indicator" />
        <span>{status.state === "connected" ? "Backend connected" : status.state === "checking" ? "Checking backend" : "Backend offline"}</span>
      </div>
      <div className="profile-avatar" aria-label="AI Knowledge Assistant workspace">K</div>
      <Icon name="arrow" size={15} className="profile-chevron" />
    </header>
  );
}
