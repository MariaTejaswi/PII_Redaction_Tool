import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const handleFileChange = (event) => {
    const selectedFile = event.target.files[0];

    if (!selectedFile) return;

    if (!selectedFile.name.toLowerCase().endsWith(".docx")) {
      setMessage("Please upload a DOCX file only.");
      setFile(null);
      return;
    }

    setFile(selectedFile);
    setMessage("");
  };

  const handleRedact = async () => {
    if (!file) {
      setMessage("Please select a DOCX file first.");
      return;
    }

    setLoading(true);
    setMessage("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        "http://localhost:5000/redact",
        {
          method: "POST",
          body: formData
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(
          errorData.error || "Redaction failed"
        );
      }

      const blob = await response.blob();

      const url = window.URL.createObjectURL(blob);

      const link = document.createElement("a");
      link.href = url;
      link.download = "Redacted_Document.docx";

      document.body.appendChild(link);
      link.click();

      link.remove();
      window.URL.revokeObjectURL(url);

      setMessage("Redaction completed successfully!");

    } catch (error) {

      setMessage(
        error.message || "Something went wrong."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">

      <div className="card">

        <div className="icon">🔒</div>

        <h1>PII Redaction Tool</h1>

        <p className="subtitle">
          Upload a DOCX file and automatically replace
          personally identifiable information with
          realistic fake alternatives.
        </p>

        <label className="upload-box">

          <input
            type="file"
            accept=".docx"
            onChange={handleFileChange}
          />

          <span>
            {file
              ? `📄 ${file.name}`
              : "Click to choose a DOCX file"}
          </span>

        </label>

        <button
          onClick={handleRedact}
          disabled={loading || !file}
        >
          {loading
            ? "Redacting..."
            : "Redact PII"}
        </button>

        {message && (
          <p
            className={
              message.includes("successfully")
                ? "success"
                : "error"
            }
          >
            {message}
          </p>
        )}

        <div className="info">
          <h3>PII Types Supported</h3>

          <div className="tags">
            <span>Names</span>
            <span>Emails</span>
            <span>Phones</span>
            <span>Companies</span>
            <span>Addresses</span>
            <span>DOB</span>
            <span>IP Addresses</span>
            <span>SSN</span>
            <span>Credit Cards</span>
          </div>
        </div>

      </div>

    </div>
  );
}

export default App;