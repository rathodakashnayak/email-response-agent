"use client";

import { useEffect, useState } from "react";
import { api, type EmailDetail } from "@/lib/api";
import { type SuggestResponse } from "@/lib/api";
import SuggestionPanel from "./SuggestionPanel";

type Tone = "formal" | "casual" | "concise" | "empathetic";

type Props = {
  emailId: string | null;
};

function formatDateTime(iso: string): string {
  return new Date(iso).toLocaleString("en-US", {
    weekday: "short",
    month: "short",
    day: "numeric",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function getInitials(name: string): string {
  return name
    .split(" ")
    .map((n) => n[0])
    .join("")
    .slice(0, 2)
    .toUpperCase();
}

export default function EmailViewer({ emailId }: Props) {
  const [email, setEmail] = useState<EmailDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [showPanel, setShowPanel] = useState(true);

  useEffect(() => {
    if (!emailId) {
      setEmail(null);
      return;
    }
    setLoading(true);
    api.getEmail(emailId)
      .then(setEmail)
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [emailId]);

  const handleGenerate = async (tone: Tone): Promise<SuggestResponse> => {
    if (!emailId) throw new Error("No email selected");
    return api.suggest(emailId, tone);
  };

  if (!emailId) {
    return (
      <div className="main-content">
        <div className="email-viewer" style={{ justifyContent: "center", alignItems: "center" }}>
          <div className="empty-state">
            <div className="empty-state-icon">📮</div>
            <h2 className="empty-state-title">Select an email to get started</h2>
            <p className="empty-state-sub">
              Pick an email from your inbox and let AI craft the perfect reply.
            </p>
          </div>
        </div>
        <SuggestionPanel emailId={null} onGenerate={handleGenerate} />
      </div>
    );
  }

  if (loading) {
    return (
      <div className="main-content">
        <div className="email-viewer" style={{ justifyContent: "center", alignItems: "center" }}>
          <div className="loading-wrap">
            <div className="spinner" />
            <p className="loading-text">Loading email...</p>
          </div>
        </div>
        <SuggestionPanel emailId={emailId} onGenerate={handleGenerate} />
      </div>
    );
  }

  if (!email) return null;

  return (
    <div className="main-content">
      {/* Email Viewer */}
      <div className="email-viewer">
        {/* Header */}
        <div className="viewer-header">
          <div className="viewer-header-top">
            <h1 className="viewer-subject">{email.subject}</h1>
            <div className="viewer-actions">
              <button
                id="toggle-panel-btn"
                className="action-btn"
                onClick={() => setShowPanel(!showPanel)}
                title={showPanel ? "Hide AI Panel" : "Show AI Panel"}
              >
                {showPanel ? "◀ Hide AI" : "▶ AI Panel"}
              </button>
            </div>
          </div>

          <div className="viewer-meta">
            <div className="viewer-avatar">{getInitials(email.from_name)}</div>
            <div className="viewer-from-info">
              <div className="viewer-from-name">{email.from_name}</div>
              <div className="viewer-from-email">{email.from_email}</div>
            </div>
            <div className="viewer-timestamp">{formatDateTime(email.timestamp)}</div>
            <div className="category-tag">
              {email.category_icon} {email.category.replace("_", " ")}
            </div>
          </div>
        </div>

        {/* Body */}
        <div className="viewer-body">
          <pre className="email-body-text">{email.body}</pre>
        </div>
      </div>

      {/* AI Suggestion Panel */}
      {showPanel && (
        <SuggestionPanel
          emailId={emailId}
          emailSubject={email.subject}
          onGenerate={handleGenerate}
        />
      )}
    </div>
  );
}
