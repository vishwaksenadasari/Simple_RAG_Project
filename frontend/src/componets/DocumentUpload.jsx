import { useRef, useState } from "react";
import { uploadDocument } from "../api";

const MAX_FILE_SIZE = 20 * 1024 * 1024;

function DocumentUpload({ document, onUploaded }) {
  const [file, setFile] = useState(null);
  const [error, setError] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const fileInput = useRef(null);

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");

    if (!file) {
      setError("Choose a PDF file first.");
      return;
    }
    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setError("Only PDF files are supported.");
      return;
    }
    if (file.size > MAX_FILE_SIZE) {
      setError("The PDF must be 20 MB or smaller.");
      return;
    }

    setIsUploading(true);
    try {
      const uploadedDocument = await uploadDocument(file);
      onUploaded(uploadedDocument);
      setFile(null);
      if (fileInput.current) {
        fileInput.current.value = "";
      }
    } catch (uploadError) {
      setError(uploadError.message);
    } finally {
      setIsUploading(false);
    }
  }

  return (
    <section className="upload-section" aria-labelledby="upload-heading">
      <div>
        <h2 id="upload-heading">Upload a document</h2>
        <p className="muted">Choose a PDF to index before chatting with it.</p>
      </div>

      <form className="upload-form" onSubmit={handleSubmit}>
        <label className="file-picker">
          <span className="visually-hidden">Choose a PDF document</span>
          <input
            ref={fileInput}
            type="file"
            accept=".pdf,application/pdf"
            onChange={(event) => {
              setFile(event.target.files?.[0] ?? null);
              setError("");
            }}
            disabled={isUploading}
          />
        </label>
        <button type="submit" disabled={!file || isUploading}>
          {isUploading ? "Uploading and indexing…" : "Upload PDF"}
        </button>
      </form>

      <p className="muted file-hint">PDF only · Maximum size: 20 MB</p>
      {error && (
        <p className="error-message" role="alert">
          {error}
        </p>
      )}
      {document && (
        <p className="success-message" role="status">
          Indexed <strong>{document.document_name}</strong> ({document.total_pages}{" "}
          pages, {document.total_chunks} chunks).
        </p>
      )}
    </section>
  );
}

export default DocumentUpload