"""
AI Engine – uses Google Gemini (google-genai SDK) to generate email response suggestions.
Generates 3 response variants with a specified tone.
"""

import os
import re
import json
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

TONE_DESCRIPTIONS = {
    "formal": "professional, formal, and courteous. Use proper salutations and sign-offs. Avoid contractions and casual language.",
    "casual": "friendly, warm, and conversational. Use a relaxed tone as if writing to a colleague you know well.",
    "concise": "brief and to the point. Get straight to the answer without unnecessary pleasantries. Bullet points where helpful.",
    "empathetic": "understanding, compassionate, and supportive. Acknowledge the sender's situation and feelings before addressing their request.",
}

SYSTEM_PROMPT = """You are an expert email assistant that helps professionals craft perfect email replies.
Your responses should be natural, human-sounding, and contextually appropriate.
Always generate exactly 3 distinct response suggestions. Each suggestion should be meaningfully different 
in phrasing, structure, or emphasis — not just minor word changes.

Output ONLY valid JSON. No markdown, no explanation, no code blocks. Just the raw JSON object."""


def build_prompt(email: dict, tone: str) -> str:
    tone_desc = TONE_DESCRIPTIONS.get(tone, TONE_DESCRIPTIONS["formal"])
    category = email.get("category", "general")

    return f"""You are responding to an email. Generate exactly 3 different reply suggestions.

EMAIL DETAILS:
- From: {email['from_name']} <{email['from_email']}>
- Subject: {email['subject']}
- Category: {category}
- Body:
{email['body']}

TONE REQUIRED: {tone} — Be {tone_desc}

Generate 3 distinct, complete email replies that:
1. Appropriately address the sender by name
2. Directly respond to all key points in their email
3. Match the requested tone perfectly
4. Are ready to send (include greeting and sign-off)
5. Each suggestion should have a different approach or emphasis

Return ONLY this JSON structure (no markdown, no code blocks):
{{
  "suggestions": [
    {{
      "id": 1,
      "label": "Option A – [brief descriptor]",
      "subject": "Re: {email['subject']}",
      "body": "full email reply text here"
    }},
    {{
      "id": 2,
      "label": "Option B – [brief descriptor]",
      "subject": "Re: {email['subject']}",
      "body": "full email reply text here"
    }},
    {{
      "id": 3,
      "label": "Option C – [brief descriptor]",
      "subject": "Re: {email['subject']}",
      "body": "full email reply text here"
    }}
  ],
  "tone": "{tone}",
  "email_id": "{email['id']}"
}}"""


def generate_suggestions(email: dict, tone: str = "formal") -> dict:
    """
    Generate 3 AI-powered email response suggestions.
    Falls back to mock suggestions if no API key is configured.
    """
    if not GEMINI_API_KEY:
        return _mock_suggestions(email, tone)

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=GEMINI_API_KEY)
        prompt = build_prompt(email, tone)

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.85,
                max_output_tokens=2048,
            ),
        )

        raw_text = response.text.strip()

        # Strip markdown code block if present
        raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text)
        raw_text = re.sub(r"\s*```$", "", raw_text)

        result = json.loads(raw_text)
        return result

    except json.JSONDecodeError as e:
        raise ValueError(f"AI returned invalid JSON: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"AI generation failed: {str(e)}")


def _mock_suggestions(email: dict, tone: str) -> dict:
    """Fallback mock suggestions when no API key is available."""
    sender_first = email["from_name"].split()[0]
    subject = email["subject"]

    tone_openers = {
        "formal": f"Dear {sender_first},\n\nThank you for reaching out.",
        "casual": f"Hey {sender_first}!\n\nThanks for getting in touch!",
        "concise": f"Hi {sender_first},",
        "empathetic": f"Dear {sender_first},\n\nThank you for reaching out — I completely understand your concern.",
    }

    opener = tone_openers.get(tone, tone_openers["formal"])

    return {
        "suggestions": [
            {
                "id": 1,
                "label": "Option A – Acknowledge & Act",
                "subject": f"Re: {subject}",
                "body": f"{opener}\n\nI've received your message and wanted to respond promptly. I understand the importance of what you've raised and I'm looking into it right away.\n\nI'll follow up with a complete response within the next few hours.\n\nBest regards,\n[Your Name]",
            },
            {
                "id": 2,
                "label": "Option B – Detailed Response",
                "subject": f"Re: {subject}",
                "body": f"{opener}\n\nThank you for the detailed context you've provided — it's very helpful. I want to make sure we address everything you've raised thoroughly.\n\nI'm reviewing the situation now and will coordinate with the relevant team members. Please expect a comprehensive update from me by end of day.\n\nDon't hesitate to reach out if anything else comes up in the meantime.\n\nKind regards,\n[Your Name]",
            },
            {
                "id": 3,
                "label": "Option C – Schedule a Call",
                "subject": f"Re: {subject}",
                "body": f"{opener}\n\nThank you for reaching out. This seems like something that would benefit from a direct conversation to make sure we're fully aligned.\n\nWould you be available for a brief call this week? I'm free most mornings and can work around your schedule.\n\nLooking forward to connecting.\n\nBest,\n[Your Name]",
            },
        ],
        "tone": tone,
        "email_id": email["id"],
        "is_mock": True,
    }
