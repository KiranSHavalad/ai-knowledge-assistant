import Icon from "./Icon.jsx";

export default function StatCard({ label, value, detail, icon, tone = "blue" }) {
  return (
    <article className="stat-card">
      <div className={`stat-icon stat-icon-${tone}`}><Icon name={icon} size={20} /></div>
      <div className="stat-label">{label}</div>
      <div className={`stat-value${value === "—" ? " stat-value-muted" : ""}`}>{value}</div>
      <div className="stat-detail">{detail}</div>
    </article>
  );
}
