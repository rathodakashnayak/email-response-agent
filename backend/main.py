"""
FastAPI main application — AI Email Suggested-Response System
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from mock_emails import get_all_emails, get_email_by_id, CATEGORY_ICONS
from ai_engine import generate_suggestions

app = FastAPI(
    title="AI Email Response API",
    description="Backend for AI-powered email response suggestion system",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Request / Response Models ─────────────────────────────────────────────────

class SuggestRequest(BaseModel):
    email_id: str
    tone: str = "formal"  # formal | casual | concise | empathetic


class MarkReadRequest(BaseModel):
    email_id: str


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "AI Email Response API is running ✅", "version": "1.0.0"}


@app.get("/emails")
def list_emails():
    """Return all emails sorted by timestamp (newest first)."""
    emails = get_all_emails()
    # Return lightweight list items (no full body)
    return {
        "emails": [
            {
                "id": e["id"],
                "from_name": e["from_name"],
                "from_email": e["from_email"],
                "subject": e["subject"],
                "preview": e["preview"],
                "category": e["category"],
                "category_icon": CATEGORY_ICONS.get(e["category"], "📧"),
                "timestamp": e["timestamp"],
                "is_read": e["is_read"],
                "is_starred": e["is_starred"],
            }
            for e in emails
        ],
        "total": len(emails),
        "unread": sum(1 for e in emails if not e["is_read"]),
    }


@app.get("/emails/{email_id}")
def get_email(email_id: str):
    """Return a single email with full body."""
    email = get_email_by_id(email_id)
    if not email:
        raise HTTPException(status_code=404, detail=f"Email '{email_id}' not found")

    return {
        **email,
        "category_icon": CATEGORY_ICONS.get(email["category"], "📧"),
    }


@app.post("/suggest")
def suggest_response(request: SuggestRequest):
    """Generate 3 AI-powered response suggestions for an email."""
    valid_tones = ["formal", "casual", "concise", "empathetic"]
    if request.tone not in valid_tones:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid tone. Must be one of: {valid_tones}",
        )

    email = get_email_by_id(request.email_id)
    if not email:
        raise HTTPException(status_code=404, detail=f"Email '{request.email_id}' not found")

    try:
        result = generate_suggestions(email, request.tone)
        return result
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))


@app.post("/emails/{email_id}/mark-read")
def mark_email_read(email_id: str):
    """Mark an email as read."""
    from mock_emails import MOCK_EMAILS
    for email in MOCK_EMAILS:
        if email["id"] == email_id:
            email["is_read"] = True
            return {"success": True, "email_id": email_id}
    raise HTTPException(status_code=404, detail="Email not found")


@app.post("/emails/{email_id}/toggle-star")
def toggle_star(email_id: str):
    """Toggle starred status of an email."""
    from mock_emails import MOCK_EMAILS
    for email in MOCK_EMAILS:
        if email["id"] == email_id:
            email["is_starred"] = not email["is_starred"]
            return {"success": True, "email_id": email_id, "is_starred": email["is_starred"]}
    raise HTTPException(status_code=404, detail="Email not found")


@app.get("/health")
def health_check():
    import os
    has_api_key = bool(os.getenv("GEMINI_API_KEY"))
    return {
        "status": "healthy",
        "ai_configured": has_api_key,
        "mode": "ai" if has_api_key else "mock_fallback",
    }
