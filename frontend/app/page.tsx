"use client";

import { useState } from "react";
import InboxSidebar from "@/components/InboxSidebar";
import EmailViewer from "@/components/EmailViewer";
import { type EmailSummary } from "@/lib/api";

export default function Home() {
  const [selectedEmail, setSelectedEmail] = useState<EmailSummary | null>(null);

  return (
    <div className="app-root">
      <InboxSidebar
        selectedId={selectedEmail?.id ?? null}
        onSelect={setSelectedEmail}
      />
      <EmailViewer emailId={selectedEmail?.id ?? null} />
    </div>
  );
}
