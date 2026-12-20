import Icon from "./Icon.jsx";

const navigation = [
  { id: "dashboard", label: "Dashboard", icon: "dashboard" },
  { id: "documents", label: "Documents", icon: "documents" },
  { id: "chat", label: "AI Chat", icon: "chat" },
];

export default function Sidebar({ activePage, onNavigate, open, onClose }) {
  return (
    <>
      {open && <button className="sidebar-backdrop" aria-label="Close navigation" onClick={onClose} />}
      <aside className={`sidebar${open ? " sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark"><Icon name="sparkle" size={22} /></div>
          <div className="brand-copy"><strong>Knowbase</strong><span>AI Knowledge Assistant</span></div>
          <button className="icon-button mobile-close" aria-label="Close navigation" onClick={onClose}>×</button>
        </div>

        <div className="nav-section-label">WORKSPACE</div>
        <nav className="primary-nav" aria-label="Main navigation">
          {navigation.map((item) => (
            <button
              key={item.id}
              className={`nav-link${activePage === item.id ? " active" : ""}`}
              onClick={() => onNavigate(item.id)}
              aria-current={activePage === item.id ? "page" : undefined}
            >
              <Icon name={item.icon} size={19} />
              <span>{item.label}</span>
            </button>
          ))}
        </nav>

        <div className="sidebar-spacer" />
        <div className="sidebar-note">
          <div className="sidebar-note-icon"><Icon name="sparkle" size={17} /></div>
          <strong>Your knowledge, connected.</strong>
          <p>Ask questions and get grounded answers from your documents.</p>
        </div>
        <button
          className={`nav-link settings-link${activePage === "settings" ? " active" : ""}`}
          onClick={() => onNavigate("settings")}
          aria-current={activePage === "settings" ? "page" : undefined}
        >
          <Icon name="settings" size={19} />
          <span>Settings</span>
        </button>
        <div className="sidebar-footer">Private workspace <span className="privacy-dot" /></div>
      </aside>
    </>
  );
}
