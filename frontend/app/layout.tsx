import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "MailMind AI – Intelligent Email Response Assistant",
  description:
    "AI-powered email response suggestion system. Generate contextual, tone-aware reply drafts in seconds using Google Gemini.",
  keywords: ["email AI", "email assistant", "AI response generator", "productivity"],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
      </head>
      <body>{children}</body>
    </html>
  );
}
