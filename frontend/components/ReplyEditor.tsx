"use client";

import { useState } from "react";
import { type Suggestion } from "@/lib/api";

type Props = {
  suggestion: Suggestion | null;
};

export default function ReplyEditor({ suggestion }: Props) {
  const [text, setText] = useState("");
  const [copied, setCopied] = useState(false);
  const [sent, setSent] = useState(false);

  // When a new suggestion is selected, load it into the editor
  const effectiveText = text || (suggestion?.body ?? "");

  const handleCopy = async () => {
    await navigator.clipboard.writeText(effectiveText);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleSend = () => {
    setSent(true);
    setTimeout(() => setSent(false), 2500);
  };

  const handleChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    setText(e.target.value);
  };

  // When suggestion changes and user hasn't edited, clear local text to accept new suggestion
  const handleUseSuggestion = () => {
    setText(suggestion?.body ?? "");
  };

  if (!suggestion) {
    return (
      <div className="reply-editor-wrap" style={{ opacity: 0.5 }}>
        <div className="reply-editor-header">
          <span className="reply-editor-label">✏️ Reply Editor</span>
        </div>
        <textarea
          className="reply-textarea"
          placeholder="Select a suggestion above to populate the editor, or type your reply here..."
          disabled
        />
      </div>
    );
  }

  return (
    <div className="reply-editor-wrap">
      <div className="reply-editor-header">
        <span className="reply-editor-label">✏️ Reply Editor</span>
        <div className="reply-editor-btns">
          <button
            id="reply-clear-btn"
            className="reply-btn"
            onClick={() => setText("")}
            title="Reset to suggestion"
          >
            ↺ Reset
          </button>
          <button
            id="reply-copy-btn"
            className={`reply-btn ${copied ? "copied" : ""}`}
            onClick={handleCopy}
          >
            {copied ? "✓ Copied!" : "📋 Copy"}
          </button>
          <button
            id="reply-send-btn"
            className="reply-btn send"
            onClick={handleSend}
          >
            {sent ? "✓ Sent!" : "📤 Send"}
          </button>
        </div>
      </div>
      <textarea
        id="reply-textarea"
        className="reply-textarea"
        value={text || suggestion.body}
        onChange={handleChange}
        placeholder="Your reply will appear here..."
        spellCheck
      />
      {sent && (
        <div className="toast success">
          ✅ Reply drafted and ready to send! (Demo mode)
        </div>
      )}
    </div>
  );
}
