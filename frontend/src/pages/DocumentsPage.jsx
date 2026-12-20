import { useEffect, useState } from "react";
import Icon from "../components/Icon.jsx";
import StatCard from "../components/StatCard.jsx";
import UploadArea from "../components/UploadArea.jsx";
import { getDocumentStats } from "../services/api.js";

export default function DocumentsPage() {
  const [stats, setStats] = useState(null);
  const [statsError, setStatsError] = useState("");
  const [uploads, setUploads] = useState([]);
  const [refreshKey, setRefreshKey] = useState(0);

  useEffect(() => {
    let active = true;
    setStatsError("");
    getDocumentStats().then((result) => {
      if (active) setStats(result);
    }).catch((error) => {
      if (active) setStatsError(error.message);
    });
    return () => { active = false; };
  }, [refreshKey]);

  const recordUpload = (upload) => {
    setUploads((current) => [upload, ...current]);
    setRefreshKey((current) => current + 1);
  };

  return (
    <div className="page-content documents-page">
      <div className="section-heading page-section-heading">
        <div><h2>Add to your knowledge base</h2><p>Upload a PDF and it will be processed into searchable knowledge.</p></div>
      </div>
      <div className="documents-layout">
        <div className="documents-main">
          <div className="panel upload-panel">
            <div className="panel-heading"><div className="panel-heading-icon"><Icon name="upload" size={18} /></div><div><h3>Upload a PDF</h3><p>Your document is processed and indexed by the assistant.</p></div></div>
            <UploadArea onUploaded={recordUpload} />
          </div>
          <div className="panel uploads-panel">
            <div className="panel-heading uploads-heading"><div><h3>Uploaded this session</h3><p>Documents successfully processed in this browser session.</p></div><span className="session-badge">{uploads.length}</span></div>
            {uploads.length ? (
              <div className="uploaded-list">
                {uploads.map((upload, index) => (
                  <div className="uploaded-item" key={`${upload.document_id}-${index}`}>
                    <div className="uploaded-file-icon"><Icon name="file" size={19} /></div>
                    <div className="uploaded-file-info"><strong>{upload.filename}</strong><span>{upload.total_pages} {upload.total_pages === 1 ? "page" : "pages"} · {upload.stored_chunks} chunks indexed</span></div>
                    <span className="upload-complete"><Icon name="check" size={15} /> Indexed</span>
                  </div>
                ))}
              </div>
            ) : (
              <div className="empty-documents"><div className="empty-documents-icon"><Icon name="documents" size={21} /></div><strong>No uploads in this session</strong><span>Your successful uploads will appear here.</span></div>
            )}
          </div>
        </div>
        <aside className="documents-aside">
          <div className="panel storage-panel">
            <div className="panel-heading"><div><h3>Knowledge base</h3><p>Live statistics from the backend</p></div></div>
            <div className="storage-metric"><span>Total indexed chunks</span><strong>{stats ? Number(stats.total_chunks).toLocaleString() : "—"}</strong></div>
            <div className="collection-row"><span>Collection</span><code>{stats?.collection || "—"}</code></div>
            {statsError && <div className="inline-error" role="alert">{statsError}</div>}
            <div className="storage-footnote">The API does not expose a document list or total document count. This view shows actual indexed chunks and uploads made during this session.</div>
          </div>
          <div className="tip-card"><div className="tip-icon"><Icon name="sparkle" size={18} /></div><strong>Better answers start with good documents</strong><p>Upload text-based PDFs for the best search and citation results.</p></div>
        </aside>
      </div>
    </div>
  );
}
