// lib/api.ts — typed API client for the FastAPI backend

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export type EmailSummary = {
  id: string;
  from_name: string;
  from_email: string;
  subject: string;
  preview: string;
  category: string;
  category_icon: string;
  timestamp: string;
  is_read: boolean;
  is_starred: boolean;
};

export type EmailDetail = EmailSummary & {
  to_email: string;
  body: string;
  thread_id: string;
};

export type Suggestion = {
  id: number;
  label: string;
  subject: string;
  body: string;
};

export type SuggestResponse = {
  suggestions: Suggestion[];
  tone: string;
  email_id: string;
  is_mock?: boolean;
};

export type InboxResponse = {
  emails: EmailSummary[];
  total: number;
  unread: number;
};

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: "Unknown error" }));
    throw new Error(err.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

export const api = {
  listEmails: () => request<InboxResponse>("/emails"),

  getEmail: (id: string) => request<EmailDetail>(`/emails/${id}`),

  suggest: (emailId: string, tone: string) =>
    request<SuggestResponse>("/suggest", {
      method: "POST",
      body: JSON.stringify({ email_id: emailId, tone }),
    }),

  markRead: (id: string) =>
    request(`/emails/${id}/mark-read`, { method: "POST" }),

  toggleStar: (id: string) =>
    request<{ is_starred: boolean }>(`/emails/${id}/toggle-star`, {
      method: "POST",
    }),

  health: () => request<{ status: string; ai_configured: boolean; mode: string }>("/health"),
};
