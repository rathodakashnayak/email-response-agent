# MailMind AI — Email Response Agent

An AI-powered email response suggestion system that generates 3 tone-aware reply drafts for any email, using Google Gemini.

## Features

- 📥 **Inbox simulation** — 10 realistic mock emails across categories
- 🤖 **AI Response Generation** — 3 distinct reply variants per email
- 🎨 **Tone Control** — Formal, Casual, Concise, Empathetic
- ✏️ **Reply Editor** — Edit, copy, or "send" AI-generated drafts
- ⭐ **Star & Read tracking** — manage your inbox state
- 🌙 **Dark glassmorphism UI** — stunning modern interface

## Project Structure

```
email response agent/
├── backend/                  # Python FastAPI
│   ├── main.py               # API routes
│   ├── ai_engine.py          # Gemini AI integration
│   ├── mock_emails.py        # Sample email data
│   ├── requirements.txt
│   └── .env.example
└── frontend/                 # Next.js 14
    ├── app/
    │   ├── layout.tsx
    │   ├── page.tsx
    │   └── globals.css
    ├── components/
    │   ├── InboxSidebar.tsx
    │   ├── EmailViewer.tsx
    │   ├── SuggestionPanel.tsx
    │   ├── ToneSelector.tsx
    │   └── ReplyEditor.tsx
    └── lib/
        └── api.ts
```

## Setup

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Add your Gemini API key
cp .env.example .env
# Edit .env and set GEMINI_API_KEY=your_key_here

# Run the server
uvicorn main:app --reload
# → API running at http://localhost:8000
```

> **No API key?** The system automatically falls back to mock suggestions so you can try the full UI without a key.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
# → App running at http://localhost:3000
```

### 3. Get a Gemini API Key (Free)

1. Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Create an API key
3. Add it to `backend/.env`

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/emails` | List all emails |
| GET | `/emails/{id}` | Get email detail |
| POST | `/suggest` | Generate AI response suggestions |
| POST | `/emails/{id}/mark-read` | Mark email as read |
| POST | `/emails/{id}/toggle-star` | Star/unstar email |
| GET | `/health` | Check AI config status |

## Tone Options

| Tone | Style |
|------|-------|
| **Formal** | Professional, polished, proper salutations |
| **Casual** | Friendly, conversational, relaxed |
| **Concise** | Brief, bullet points, straight to the point |
| **Empathetic** | Warm, understanding, acknowledges feelings |
