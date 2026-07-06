"use client";

import { useState } from "react";
import { type Suggestion, type SuggestResponse } from "@/lib/api";
import ToneSelector from "./ToneSelector";
import ReplyEditor from "./ReplyEditor";

type Tone = "formal" | "casual" | "concise" | "empathetic";

type Props = {
  emailId: string | null;
  emailSubject?: string;
  onGenerate: (tone: Tone) => Promise<SuggestResponse>;
};

export default function SuggestionPanel({ emailId, emailSubject, onGenerate }: Props) {
  const [tone, setTone] = useState<Tone>("formal");
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [selectedSuggestion, setSelectedSuggestion] = useState<Suggestion | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [isMock, setIsMock] = useState(false);
  const [expanded, setExpanded] = useState<Record<number, boolean>>({});

  const handleGenerate = async () => {
    if (!emailId) return;
    setLoading(true);
    setError(null);
    setSuggestions([]);
    setSelectedSuggestion(null);
    setExpanded({});
    try {
      const result = await onGenerate(tone);
      setSuggestions(result.suggestions);
      setIsMock(!!result.is_mock);
      if (result.suggestions.length > 0) {
        setSelectedSuggestion(result.suggestions[0]);
      }
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Failed to generate suggestions");
    } finally {
      setLoading(false);
    }
  };

  const handleToneChange = (newTone: Tone) => {
    setTone(newTone);
  };

  const toggleExpand = (id: number) => {
    setExpanded((prev) => ({ ...prev, [id]: !prev[id] }));
  };

  return (
    <aside className="suggestion-panel">
      {/* Panel Header */}
      <div className="panel-header">
        <div className="panel-title">
          <div className="panel-title-icon">🤖</div>
          AI Response Suggestions
          {isMock && <span className="mock-badge">Demo Mode</span>}
          {!isMock && suggestions.length > 0 && <span className="ai-badge">✨ AI</span>}
        </div>
        <ToneSelector value={tone} onChange={handleToneChange} />
      </div>

      {/* Suggestions List */}
      <div className="panel-body">
        {!emailId ? (
          <div className="no-suggestions">
            <div className="no-suggestions-icon">📬</div>
            <p className="no-suggestions-title">Select an Email</p>
            <p className="no-suggestions-sub">
              Choose an email from your inbox to generate AI-powered response suggestions.
            </p>
          </div>
        ) : loading ? (
          <div className="loading-wrap">
            <div className="spinner" />
            <p className="loading-text">Generating suggestions...</p>
            <p className="loading-sub">AI is crafting 3 tailored responses for you</p>
          </div>
        ) : error ? (
          <div className="error-wrap">
            <div className="error-icon">⚠️</div>
            <p className="error-text">Generation failed</p>
            <p className="error-detail">{error}</p>
            <button id="retry-btn" className="action-btn primary" onClick={handleGenerate}>
              Retry
            </button>
          </div>
        ) : suggestions.length === 0 ? (
          <div className="no-suggestions">
            <div className="no-suggestions-icon">💡</div>
            <p className="no-suggestions-title">Ready to Generate</p>
            <p className="no-suggestions-sub">
              Click &quot;Generate AI Response&quot; to get 3 tailored reply suggestions.
            </p>
          </div>
        ) : (
          suggestions.map((s, i) => (
            <div
              key={s.id}
              id={`suggestion-card-${s.id}`}
              className={`suggestion-card animate-fade ${selectedSuggestion?.id === s.id ? "selected" : ""} delay-${i + 1}`}
              onClick={() => setSelectedSuggestion(s)}
            >
              <div className="card-header">
                <div className="card-label">
                  <div className="card-num">{i + 1}</div>
                  {s.label}
                </div>
                <div className="card-actions">
                  <button
                    id={`expand-btn-${s.id}`}
                    className="card-action-btn"
                    onClick={(e) => { e.stopPropagation(); toggleExpand(s.id); }}
                  >
                    {expanded[s.id] ? "↑ Less" : "↓ More"}
                  </button>
                  <button
                    id={`use-btn-${s.id}`}
                    className="card-action-btn use"
                    onClick={(e) => { e.stopPropagation(); setSelectedSuggestion(s); }}
                  >
                    ✓ Use This
                  </button>
                </div>
              </div>
              <div className={`card-body ${expanded[s.id] ? "expanded" : ""}`}>
                {s.body}
                {!expanded[s.id] && <div className="card-fade" />}
              </div>
              <button
                className="card-expand-btn"
                onClick={(e) => { e.stopPropagation(); toggleExpand(s.id); }}
              >
                {expanded[s.id] ? "▲ Show less" : "▼ Show full reply"}
              </button>
            </div>
          ))
        )}
      </div>

      {/* Generate Button + Reply Editor */}
      <div>
        {emailId && (
          <div style={{ padding: "10px 14px", borderTop: "1px solid var(--border-subtle)" }}>
            <button
              id="generate-btn"
              className={`action-btn primary ${loading ? "loading" : ""}`}
              style={{ width: "100%", justifyContent: "center", padding: "10px 16px", fontSize: "13px" }}
              onClick={handleGenerate}
              disabled={loading}
            >
              {loading ? (
                <>
                  <span className="spinner" style={{ width: 14, height: 14, border: "2px solid rgba(255,255,255,0.3)", borderTopColor: "white" }} />
                  Generating...
                </>
              ) : (
                <>✨ Generate AI Response</>
              )}
            </button>
          </div>
        )}
        <ReplyEditor suggestion={selectedSuggestion} />
      </div>
    </aside>
  );
}
