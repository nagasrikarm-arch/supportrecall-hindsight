"""Fictional interface preview data. None of this data comes from Hindsight."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    subject: str
    status: str
    updated: str
    summary: str
    resolution: str
    category: str
    technical_environment: str = ""
    root_cause: str = ""
    relevant_context: str = ""


@dataclass(frozen=True)
class Customer:
    name: str
    segment: str
    account_id: str
    initials: str
    tickets: tuple[Ticket, ...]


CUSTOMERS = {
    "Acme Retail": Customer(
        name="Acme Retail",
        segment="Retail · Enterprise",
        account_id="ACM-2048",
        initials="AR",
        tickets=(
            Ticket(
                ticket_id="SR-1042",
                subject="OAuth login timeout",
                status="Resolved",
                updated="Oct 18, 2026",
                summary="A sign-in request timed out after an expired OAuth token left a stale session.",
                resolution="Refreshed the expired token and cleared the stale session. Sign-in succeeded afterward.",
                category="Authentication",
                technical_environment="Acme Retail web storefront; OAuth sign-in; browser session",
                root_cause="Expired OAuth token and stale session",
                relevant_context="Fictional sample ticket supplied for the SupportRecall demo scenario.",
            ),
            Ticket(
                ticket_id="SR-0988",
                subject="Order status webhook delay",
                status="Resolved",
                updated="Sep 29, 2026",
                summary="Order status updates arrived late in the customer dashboard.",
                resolution="Replayed the delayed webhook events and confirmed status updates resumed.",
                category="Orders",
                technical_environment="Acme Retail order dashboard and webhook integration",
                root_cause="Delayed webhook event delivery",
                relevant_context="Fictional sample ticket for interface preview.",
            ),
            Ticket(
                ticket_id="SR-0911",
                subject="Two-factor code not received",
                status="Resolved",
                updated="Sep 04, 2026",
                summary="A two-factor sign-in code was delayed for one support user.",
                resolution="Verified the notification route and issued a new sign-in code.",
                category="Authentication",
                technical_environment="Acme Retail admin portal; two-factor sign-in",
                root_cause="Notification delivery was delayed",
                relevant_context="Fictional sample ticket for interface preview.",
            ),
        ),
    ),
    "Northstar Supply (sample)": Customer(
        name="Northstar Supply",
        segment="Wholesale · Sample account",
        account_id="NSS-3106",
        initials="NS",
        tickets=(
            Ticket(
                ticket_id="SR-0834",
                subject="Invoice export formatting",
                status="Resolved",
                updated="Aug 22, 2026",
                summary="A downloaded invoice used an unexpected date format.",
                resolution="Updated the export preference and confirmed the invoice format.",
                category="Billing",
                technical_environment="Northstar Supply billing dashboard; invoice CSV export",
                root_cause="Export date preference did not match the account setting",
                relevant_context="Fictional sample ticket for interface preview.",
            ),
        ),
    ),
}


SAMPLE_CHAT = (
    {
        "role": "assistant",
        "content": "Welcome to SupportRecall. Select a customer and describe the issue to retrieve related history and prepare a response.",
    },
)


DEVELOPER = {
    "name": "Mandalaparthi Naga Srikar",
    "short_name": "MNS",
    "role": "Second-year B.Tech Computer Science and Engineering student",
    "institution": "ACE Engineering College, India",
    "graduation": "Expected graduation: 2029",
    "cgpa": "9.1/10",
    "achievements": (
        "Gemini Student Ambassador, Google Student Ambassador Program 2026",
        "Incubation Cell Coordinator, ACE VentureX",
        "Participated in student innovation and entrepreneurship activities",
        "Organized and contributed to college ideathons and technical events",
    ),
    "skills": ("Python", "Java", "C", "SQL", "Data Structures", "DBMS", "Discrete Mathematics"),
    "interests": ("Artificial Intelligence", "Machine Learning", "Agentic AI", "Quantum Computing"),
    "github": "https://github.com/nagasrikarm-arch",
    "linkedin": "https://www.linkedin.com/in/naga-srikar-mandalaparthi-1b70ba380/",
}
