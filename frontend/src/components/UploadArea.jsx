import { useRef, useState } from "react";
import Icon from "./Icon.jsx";
import { uploadDocument } from "../services/api.js";

const MAX_FILE_SIZE = 10 * 1024 * 1024;

export default function UploadArea({ onUploaded }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const [file, setFile] = useState(null);
  const [progress, setProgress] = useState(0);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState(null);

  const selectFile = (selectedFile) => {
    setMessage(null);
    setProgress(0);
    if (!selectedFile) return;
    if (!selectedFile.name.toLowerCase().endsWith(".pdf") || selectedFile.type && selectedFile.type !== "application/pdf") {
      setFile(null);
      setMessage({ type: "error", text: "Choose a PDF file to upload." });
      return;
    }
    if (selectedFile.size > MAX_FILE_SIZE) {
      setFile(null);
      setMessage({ type: "error", text: "This PDF exceeds the 10 MB upload limit." });
      return;
    }
    setFile(selectedFile);
  };

  const handleUpload = async () => {
    if (!file || busy) return;
    setBusy(true);
    setProgress(0);
    setMessage(null);
    try {
      const result = await uploadDocument(file, setProgress);
      setMessage({
        type: "success",
        text: `${result.filename} was indexed successfully (${result.stored_chunks} chunks stored).`,
      });
      setFile(null);
      if (inputRef.current) inputRef.current.value = "";
      onUploaded(result);
    } catch (error) {
      setMessage({ type: "error", text: error.message });
    } finally {
      setBusy(false);
    }
  };

  return (
    <section className="upload-section">
      <div
        className={`upload-dropzone${dragging ? " is-dragging" : ""}${busy ? " is-uploading" : ""}`}
        onDragOver={(event) => { event.preventDefault(); if (!busy) setDragging(true); }}
        onDragLeave={(event) => { if (!event.currentTarget.contains(event.relatedTarget)) setDragging(false); }}
        onDrop={(event) => {
          event.preventDefault();
          setDragging(false);
          if (!busy) selectFile(event.dataTransfer.files[0]);
        }}
      >
        <input
          ref={inputRef}
          type="file"
          accept="application/pdf,.pdf"
          className="visually-hidden"
          aria-label="Choose a PDF file"
          onChange={(event) => {
            selectFile(event.target.files[0]);
            event.target.value = "";
          }}
          disabled={busy}
        />
        <div className="upload-icon"><Icon name="upload" size={23} /></div>
        <div className="upload-title">{file ? file.name : "Drop your PDF here"}</div>
        <p className="upload-hint">{file ? `${(file.size / (1024 * 1024)).toFixed(2)} MB · Ready to upload` : "or choose a file from your device"}</p>
        <button className="button button-secondary" type="button" onClick={() => inputRef.current?.click()} disabled={busy}>
          Browse files
        </button>
        <div className="upload-limit">PDF only · Up to 10 MB</div>
        {busy && (
          <div className="progress-wrap" aria-live="polite">
            <div className="progress-heading"><span>Uploading {file?.name}</span><span>{progress}%</span></div>
            <div className="progress-track"><div className="progress-value" style={{ width: `${progress}%` }} /></div>
            {progress === 100 && <div className="progress-note">Processing and indexing document…</div>}
          </div>
        )}
      </div>
      {file && !busy && (
        <div className="upload-selected">
          <span><Icon name="file" size={17} /> {file.name}</span>
          <button type="button" className="button button-primary button-small" onClick={handleUpload}>Upload PDF</button>
        </div>
      )}
      {message && <div className={`notice notice-${message.type}`} role={message.type === "error" ? "alert" : "status"}>{message.text}</div>}
    </section>
  );
}
