"use client";

type Tone = "formal" | "casual" | "concise" | "empathetic";

const TONES: { key: Tone; label: string; icon: string; desc: string }[] = [
  { key: "formal",     label: "Formal",     icon: "🎩", desc: "Professional & polished" },
  { key: "casual",     label: "Casual",     icon: "😊", desc: "Friendly & conversational" },
  { key: "concise",    label: "Concise",    icon: "⚡", desc: "Brief & to the point" },
  { key: "empathetic", label: "Empathetic", icon: "💜", desc: "Warm & understanding" },
];

type Props = {
  value: Tone;
  onChange: (tone: Tone) => void;
};

export default function ToneSelector({ value, onChange }: Props) {
  return (
    <div className="tone-selector">
      {TONES.map((t) => (
        <button
          key={t.key}
          id={`tone-btn-${t.key}`}
          className={`tone-btn ${value === t.key ? "active" : ""}`}
          onClick={() => onChange(t.key)}
          title={t.desc}
        >
          <span>{t.icon}</span>
          {t.label}
        </button>
      ))}
    </div>
  );
}
