"use client";

import { useEffect, useState } from "react";
import { api, type EmailSummary } from "@/lib/api";

function formatTime(iso: string): string {
  const date = new Date(iso);
  const now = new Date();
  const diff = now.getTime() - date.getTime();
  const hours = diff / (1000 * 60 * 60);
  if (hours < 24) {
    return date.toLocaleTimeString("en-US", { hour: "2-digit", minute: "2-digit" });
  } else if (hours < 48) {
    return "Yesterday";
  }
  return date.toLocaleDateString("en-US", { month: "short", day: "numeric" });
}

type Props = {
  selectedId: string | null;
  onSelect: (email: EmailSummary) => void;
};

export default function InboxSidebar({ selectedId, onSelect }: Props) {
  const [emails, setEmails] = useState<EmailSummary[]>([]);
  const [unread, setUnread] = useState(0);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.listEmails()
      .then((data) => {
        setEmails(data.emails);
        setUnread(data.unread);
        setTotal(data.total);
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const filtered = emails.filter((e) => {
    const q = search.toLowerCase();
    return (
      e.from_name.toLowerCase().includes(q) ||
      e.subject.toLowerCase().includes(q) ||
      e.preview.toLowerCase().includes(q)
    );
  });

  const handleSelect = (email: EmailSummary) => {
    onSelect(email);
    if (!email.is_read) {
      api.markRead(email.id).catch(console.error);
      setEmails((prev) =>
        prev.map((e) => (e.id === email.id ? { ...e, is_read: true } : e))
      );
      setUnread((u) => Math.max(0, u - 1));
    }
  };

  const handleStar = (e: React.MouseEvent, emailId: string) => {
    e.stopPropagation();
    api.toggleStar(emailId)
      .then(({ is_starred }) => {
        setEmails((prev) =>
          prev.map((em) => (em.id === emailId ? { ...em, is_starred } : em))
        );
      })
      .catch(console.error);
  };

  return (
    <aside className="sidebar">
      {/* Header */}
      <div className="sidebar-header">
        <div className="sidebar-logo">
          <div className="sidebar-logo-icon">✉️</div>
          <div>
            <div className="sidebar-logo-text">MailMind AI</div>
            <div className="sidebar-logo-sub">Intelligent Response System</div>
          </div>
        </div>
        <div className="sidebar-stats">
          <div className="sidebar-stat">
            <div className="sidebar-stat-num accent">{unread}</div>
            <div className="sidebar-stat-label">Unread</div>
          </div>
          <div className="sidebar-stat">
            <div className="sidebar-stat-num">{total}</div>
            <div className="sidebar-stat-label">Total</div>
          </div>
        </div>
      </div>

      {/* Search */}
      <div className="sidebar-search">
        <div className="search-input-wrap">
          <span className="search-icon">🔍</span>
          <input
            id="email-search"
            className="search-input"
            type="text"
            placeholder="Search emails..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
      </div>

      {/* List */}
      <div className="sidebar-list">
        {loading ? (
          <div className="loading-wrap">
            <div className="spinner" />
            <p className="loading-text">Loading inbox...</p>
          </div>
        ) : filtered.length === 0 ? (
          <div className="empty-state" style={{ padding: "40px 16px" }}>
            <div className="empty-state-icon">📭</div>
            <p className="empty-state-title">No emails found</p>
          </div>
        ) : (
          filtered.map((email, i) => (
            <div
              key={email.id}
              id={`email-item-${email.id}`}
              className={`email-item animate-fade ${selectedId === email.id ? "active" : ""} ${!email.is_read ? "unread" : ""}`}
              style={{ animationDelay: `${i * 0.04}s` }}
              onClick={() => handleSelect(email)}
            >
              <div className="email-item-top">
                <span className="email-item-sender">{email.from_name}</span>
                <span className="email-item-time">{formatTime(email.timestamp)}</span>
              </div>
              <div className="email-item-subject">{email.subject}</div>
              <div className="email-item-bottom">
                <span className="email-item-preview">{email.preview}</span>
                <div className="email-item-badges">
                  {!email.is_read && <span className="unread-dot" />}
                  <button
                    id={`star-btn-${email.id}`}
                    className={`star-btn ${email.is_starred ? "starred" : ""}`}
                    onClick={(e) => handleStar(e, email.id)}
                    aria-label={email.is_starred ? "Unstar" : "Star"}
                  >
                    {email.is_starred ? "⭐" : "☆"}
                  </button>
                </div>
              </div>
              <div style={{ marginTop: 4 }}>
                <span className="category-badge">
                  {email.category_icon} {email.category.replace("_", " ")}
                </span>
              </div>
            </div>
          ))
        )}
      </div>
    </aside>
  );
}
