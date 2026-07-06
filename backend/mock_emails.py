"""
Mock email data simulating a realistic inbox.
Covers: customer support, meetings, job inquiries, vendor, internal comms.
"""

from datetime import datetime, timedelta

def _days_ago(n: int) -> str:
    dt = datetime.now() - timedelta(days=n)
    return dt.strftime("%Y-%m-%dT%H:%M:%S")

MOCK_EMAILS = [
    {
        "id": "email_001",
        "from_name": "Sarah Mitchell",
        "from_email": "sarah.mitchell@techcorp.com",
        "to_email": "you@company.com",
        "subject": "Issue with our subscription – urgent help needed",
        "preview": "Hi, we've been experiencing login failures since last night...",
        "body": """Hi,

I hope you're doing well. I'm reaching out because we've been experiencing critical login failures on our account since last night around 10 PM EST. Several of our team members are completely locked out and we have a major client presentation this morning at 9 AM.

This is extremely urgent for us. Our account ID is #TC-48291 and we're on the Enterprise plan.

Could someone please help us resolve this as soon as possible? We're happy to jump on a call immediately.

Best regards,
Sarah Mitchell
Head of Operations, TechCorp Inc.""",
        "category": "customer_support",
        "timestamp": _days_ago(0),
        "is_read": False,
        "is_starred": True,
        "thread_id": "thread_001",
    },
    {
        "id": "email_002",
        "from_name": "James Okafor",
        "from_email": "j.okafor@venture-partners.vc",
        "to_email": "you@company.com",
        "subject": "Partnership Opportunity – Q3 Collaboration Proposal",
        "preview": "Dear team, I'm reaching out on behalf of Venture Partners...",
        "body": """Dear Team,

I'm reaching out on behalf of Venture Partners Capital, a leading VC firm focused on B2B SaaS companies. We've been following your growth closely over the past year and are genuinely impressed by your trajectory.

We'd love to explore a strategic partnership that could benefit both of our organizations. Specifically, we're interested in:

1. Co-marketing opportunities with our portfolio companies
2. Integration partnerships with 3-4 of our portfolio companies in the productivity space
3. Potential investment discussion for your upcoming Series A

Would you be open to a 30-minute call this week or next? I'm flexible with timing and happy to accommodate your schedule.

Looking forward to hearing from you.

Best,
James Okafor
Managing Partner, Venture Partners Capital""",
        "category": "business",
        "timestamp": _days_ago(0),
        "is_read": False,
        "is_starred": False,
        "thread_id": "thread_002",
    },
    {
        "id": "email_003",
        "from_name": "Priya Sharma",
        "from_email": "priya.sharma@gmail.com",
        "to_email": "you@company.com",
        "subject": "Application for Senior Software Engineer Position",
        "preview": "Dear Hiring Manager, I am writing to express my interest...",
        "body": """Dear Hiring Manager,

I am writing to express my strong interest in the Senior Software Engineer position advertised on your website. With 7 years of experience in full-stack development, specializing in React, Node.js, and distributed systems, I believe I would be a valuable addition to your engineering team.

Key highlights of my experience:
- Led a team of 5 engineers at DataStream Inc. to rebuild their core API, reducing latency by 60%
- Architected a microservices migration that served 2M+ daily active users
- Open source contributor with 1.2k GitHub stars on my projects

I have attached my resume and portfolio for your review. I am available for interviews at your earliest convenience and can start within 2 weeks.

Thank you for considering my application.

Sincerely,
Priya Sharma
LinkedIn: linkedin.com/in/priyasharma-dev""",
        "category": "recruitment",
        "timestamp": _days_ago(1),
        "is_read": False,
        "is_starred": False,
        "thread_id": "thread_003",
    },
    {
        "id": "email_004",
        "from_name": "Marcus Chen",
        "from_email": "m.chen@globalvendors.com",
        "to_email": "you@company.com",
        "subject": "Re: Q3 Software License Renewal – Price Negotiation",
        "preview": "Following up on our earlier conversation about the renewal terms...",
        "body": """Hello,

Following up on our earlier conversation about the Q3 software license renewal. As discussed, our current annual contract is up for renewal on August 1st.

Given that we've been a customer for 4 years and have expanded our usage from 10 to 85 seats, we were hoping to negotiate more favorable terms. Specifically, we're looking for:

- A 20% volume discount on the per-seat pricing
- A 3-year lock-in with price protection
- Dedicated account manager support

Our current spend is $127,000/year. Budget approval for renewal needs to happen by end of this month, so we'd appreciate a prompt response.

Please let me know if we can set up a call with your sales team.

Thanks,
Marcus Chen
Procurement Manager, Global Vendors Ltd.""",
        "category": "vendor",
        "timestamp": _days_ago(1),
        "is_read": True,
        "is_starred": True,
        "thread_id": "thread_004",
    },
    {
        "id": "email_005",
        "from_name": "Lisa Thompson",
        "from_email": "l.thompson@internal.company.com",
        "to_email": "you@company.com",
        "subject": "Team Offsite Planning – Input Needed by Friday",
        "preview": "Hey! Hope you're having a great week. I'm putting together the agenda...",
        "body": """Hey!

Hope you're having a great week. I'm putting together the agenda and logistics for our Q3 team offsite (Aug 14-16) and need your input on a few things before I finalize the booking.

Questions for you:
1. **Location preference**: Mountain retreat vs. beach resort vs. city hotel? We have budget for any.
2. **Team building activity**: Escape room, cooking class, or outdoor adventure (hiking/kayaking)?
3. **Workshop topics**: What areas do you think the team needs to align on most? (OKRs, culture, product roadmap?)

Also, are there any dietary restrictions or accessibility needs from your side I should know about?

Please reply by Friday EOD so I can confirm the venue!

Cheers,
Lisa
People Ops""",
        "category": "internal",
        "timestamp": _days_ago(2),
        "is_read": True,
        "is_starred": False,
        "thread_id": "thread_005",
    },
    {
        "id": "email_006",
        "from_name": "David Nguyen",
        "from_email": "david@startupxyz.io",
        "to_email": "you@company.com",
        "subject": "Feature Request: Bulk Export & API Webhooks",
        "preview": "Hi, love your product! We've been using it for 6 months and have a feature request...",
        "body": """Hi team,

We've been using your platform for about 6 months now and it's been a game-changer for our workflow. Huge fans!

However, we've hit a couple of limitations that are becoming blockers for us:

1. **Bulk Export**: We need to export our entire data set (currently ~50k records) to CSV/JSON for our data warehouse pipeline. The current 1000-record limit per export isn't working for us.

2. **Webhooks/API**: We'd love real-time webhook events when records change so we can sync with our internal systems (CRM, Slack, etc.) without polling your API every few minutes.

Are these on your roadmap? If so, any ETA? If not, is there a workaround you'd recommend?

We're happy to be beta testers for either feature if that helps speed things along.

Thanks,
David Nguyen
CTO, StartupXYZ""",
        "category": "customer_support",
        "timestamp": _days_ago(2),
        "is_read": False,
        "is_starred": False,
        "thread_id": "thread_006",
    },
    {
        "id": "email_007",
        "from_name": "Amanda Foster",
        "from_email": "amanda.foster@mediagiant.com",
        "to_email": "you@company.com",
        "subject": "Press Interview Request – TechWeekly Feature Story",
        "preview": "Hi, I'm a journalist at TechWeekly working on a feature about AI productivity tools...",
        "body": """Hi,

My name is Amanda Foster, and I'm a senior journalist at TechWeekly, one of the leading tech publications with 2.3M monthly readers.

I'm working on a feature story titled "The AI Tools Reshaping How Teams Work in 2024" and I'd love to include your company. Based on the buzz I've been hearing in the industry, your solution seems like a perfect fit for the story.

I'm looking for a 20-30 minute interview with your CEO or a product leader that would cover:
- The problem you're solving and why now
- How AI is core to your product experience  
- Real customer impact stories

The article is scheduled to publish in 3 weeks, so I'd need to complete interviews within the next 10 days.

Would anyone on your team be available? Happy to work around your schedule.

Best,
Amanda Foster
Senior Technology Reporter, TechWeekly
amanda.foster@techweekly.com | @amandatech""",
        "category": "press",
        "timestamp": _days_ago(3),
        "is_read": True,
        "is_starred": True,
        "thread_id": "thread_007",
    },
    {
        "id": "email_008",
        "from_name": "Robert Kim",
        "from_email": "rkim@lawfirm-associates.com",
        "to_email": "you@company.com",
        "subject": "Contract Review Required – MSA Amendment v2",
        "preview": "Dear team, please find attached the revised Master Service Agreement...",
        "body": """Dear Team,

Please find attached the revised Master Service Agreement (MSA) Amendment v2 for your review. Our legal team has made several modifications based on our last discussion:

Key changes from v1:
- Section 4.2: Updated liability cap to $500K (from $250K) as requested
- Section 7.1: Added GDPR compliance clause
- Section 9: Revised termination notice period from 30 to 60 days
- Schedule A: Updated service levels to 99.9% uptime SLA

We need your legal team's sign-off by July 15th to keep the project timeline on track. If there are any outstanding concerns, let's schedule a 30-minute call with both legal teams this week.

Please confirm receipt and let us know expected turnaround.

Best regards,
Robert Kim
Senior Counsel, Kim & Associates Law""",
        "category": "legal",
        "timestamp": _days_ago(3),
        "is_read": False,
        "is_starred": False,
        "thread_id": "thread_008",
    },
    {
        "id": "email_009",
        "from_name": "Elena Vasquez",
        "from_email": "elena@designstudio.co",
        "to_email": "you@company.com",
        "subject": "Project Update: Brand Refresh – Week 3 Review",
        "preview": "Hi! Sharing our Week 3 progress on the brand refresh project...",
        "body": """Hi!

Sharing our Week 3 progress on the brand refresh project. We've made significant headway this week!

**Completed this week:**
✅ Logo variations (primary, secondary, monochrome) – 3 concepts
✅ Color palette finalized – attached swatches
✅ Typography system – primary and secondary typefaces selected
✅ Brand guidelines document – draft v1

**In progress:**
🔄 Website mockups (homepage + 2 interior pages) – 60% done
🔄 Social media template kit – starting Monday

**Blockers:**
⚠️ We're waiting on final copy/messaging from your marketing team for the hero section. Without this, we can't complete the homepage mockup. Can you give them a nudge?

**Next steps:**
- Review call this Thursday at 2pm? (I'll send a calendar invite)
- Feedback on logo concepts needed by Wednesday

Everything is looking really exciting. I think you're going to love the direction!

Elena
Design Studio Co.""",
        "category": "project",
        "timestamp": _days_ago(4),
        "is_read": True,
        "is_starred": False,
        "thread_id": "thread_009",
    },
    {
        "id": "email_010",
        "from_name": "Tech Support Team",
        "from_email": "support@cloudhosting.io",
        "to_email": "you@company.com",
        "subject": "⚠️ Scheduled Maintenance – Sunday 2AM-4AM UTC",
        "preview": "We wanted to give you advance notice of planned maintenance on our infrastructure...",
        "body": """Dear Customer,

We wanted to give you advance notice of planned maintenance on our infrastructure this coming Sunday, July 14th from 2:00 AM to 4:00 AM UTC.

**What to expect:**
- Brief service interruptions (up to 5 minutes) during the maintenance window
- API response times may be slower than normal
- File uploads will be temporarily disabled

**What we're doing:**
- Database cluster upgrade (PostgreSQL 15 → 16)
- Network infrastructure improvements
- Security patches (critical CVEs)

**Impact on your services:**
- Your production environment: AFFECTED
- Your staging environment: NOT AFFECTED

**Recommended actions:**
1. Avoid scheduling critical operations during this window
2. Ensure your team is aware of the maintenance window
3. Contact us if you have questions

We apologize for any inconvenience. If this timing is problematic for your business, please reply to this email and we'll work with you on alternatives.

The CloudHosting Support Team""",
        "category": "notification",
        "timestamp": _days_ago(4),
        "is_read": True,
        "is_starred": False,
        "thread_id": "thread_010",
    },
]

def get_all_emails():
    return sorted(MOCK_EMAILS, key=lambda e: e["timestamp"], reverse=True)

def get_email_by_id(email_id: str):
    for email in MOCK_EMAILS:
        if email["id"] == email_id:
            return email
    return None

CATEGORY_ICONS = {
    "customer_support": "🎧",
    "business": "💼",
    "recruitment": "👤",
    "vendor": "🤝",
    "internal": "🏢",
    "press": "📰",
    "legal": "⚖️",
    "project": "🎨",
    "notification": "🔔",
}
