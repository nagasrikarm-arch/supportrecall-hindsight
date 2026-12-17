"""Hindsight Cloud adapter using the official hindsight-client SDK."""

from __future__ import annotations

import hashlib
import os
import re
import threading
from dataclasses import dataclass
from typing import Any

from dotenv import load_dotenv


class HindsightConfigurationError(RuntimeError):
    """Raised when required Hindsight configuration is missing."""


class HindsightOperationError(RuntimeError):
    """Raised when Hindsight rejects an operation or returns no answer."""


@dataclass(frozen=True)
class HindsightSettings:
    api_key: str
    base_url: str
    bank_prefix: str

    @classmethod
    def from_environment(cls) -> "HindsightSettings":
        load_dotenv()
        api_key = os.getenv("HINDSIGHT_API_KEY", "").strip()
        base_url = os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.vectorize.io").strip().rstrip("/")
        bank_prefix = os.getenv("HINDSIGHT_BANK_ID", "").strip()
        missing = [
            name
            for name, value in (
                ("HINDSIGHT_API_KEY", api_key),
                ("HINDSIGHT_BANK_ID", bank_prefix),
            )
            if not value
        ]
        if missing:
            raise HindsightConfigurationError(
                "Missing required environment setting(s): " + ", ".join(missing)
            )
        if not base_url:
            raise HindsightConfigurationError("HINDSIGHT_BASE_URL must be a valid URL.")
        return cls(api_key=api_key, base_url=base_url, bank_prefix=bank_prefix)

    def customer_bank_id(self, customer_id: str) -> str:
        """Return a stable, isolated bank ID for one customer under this prefix."""
        raw = customer_id.strip()
        if not raw:
            raise ValueError("A customer identifier is required to scope memory.")
        prefix = _bank_slug(self.bank_prefix)
        customer_slug = _bank_slug(raw)
        digest = hashlib.sha256(raw.casefold().encode("utf-8")).hexdigest()[:10]
        return f"{prefix}-{customer_slug}-{digest}"


def _bank_slug(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip().lower()).strip("-_")
    slug = re.sub(r"[-_]{2,}", "-", slug)
    return slug or "bank"


def create_hindsight_client(settings: HindsightSettings) -> Any:
    """Create the documented synchronous Hindsight Python client."""
    try:
        from hindsight_client import Hindsight
    except ImportError as exc:
        raise HindsightConfigurationError(
            "The hindsight-client package is not installed. Install requirements.txt."
        ) from exc
    return Hindsight(base_url=settings.base_url, api_key=settings.api_key)


@dataclass(frozen=True)
class MemoryItem:
    text: str
    memory_type: str = "memory"


@dataclass(frozen=True)
class ReflectAnswer:
    text: str
    based_on: tuple[str, ...]


class HindsightService:
    """Small operation layer; each customer is isolated in a separate bank."""

    def __init__(self, client: Any, settings: HindsightSettings) -> None:
        self.client = client
        self.settings = settings
        self._known_banks: set[str] = set()
        self._bank_lock = threading.Lock()

    def _ensure_customer_bank(self, customer_id: str, customer_name: str) -> str:
        bank_id = self.settings.customer_bank_id(customer_id)
        if bank_id in self._known_banks:
            return bank_id
        with self._bank_lock:
            if bank_id in self._known_banks:
                return bank_id
            try:
                self.client.create_bank(
                    bank_id=bank_id,
                    background="Private memory for customer support history and recurring incidents.",
                )
            except Exception as exc:
                status_code = getattr(exc, "status", None) or getattr(exc, "status_code", None)
                response = getattr(exc, "response", None)
                status_code = status_code or getattr(response, "status_code", None)
                detail = str(exc).casefold()
                if status_code != 409 and "already exists" not in detail and "already exist" not in detail:
                    raise
            self._known_banks.add(bank_id)
        return bank_id

    def retain_resolved_ticket(
        self,
        *,
        customer_id: str,
        customer_name: str,
        ticket_id: str,
        problem: str,
        technical_environment: str,
        root_cause: str,
        resolution: str,
        relevant_context: str,
    ) -> None:
        required = {
            "problem description": problem,
            "technical environment": technical_environment,
            "resolution": resolution,
        }
        missing = [label for label, value in required.items() if not value.strip()]
        if missing:
            raise ValueError("Complete the required fields: " + ", ".join(missing))

        content = "\n".join(
            (
                f"Customer identifier: {customer_id}",
                f"Customer: {customer_name}",
                f"Ticket identifier: {ticket_id or 'unassigned'}",
                f"Problem description: {problem.strip()}",
                f"Technical environment: {technical_environment.strip()}",
                f"Root cause: {root_cause.strip() or 'Not established'}",
                f"Resolution: {resolution.strip()}",
                f"Relevant context: {relevant_context.strip() or 'None provided'}",
            )
        )
        result = self.client.retain(
            bank_id=self._ensure_customer_bank(customer_id, customer_name),
            content=content,
            context=f"Resolved customer support ticket for {customer_name} ({customer_id}).",
            metadata={
                "customer_id": customer_id,
                "customer_name": customer_name,
                "ticket_id": ticket_id,
                "source": "support_ticket",
            },
        )
        if getattr(result, "success", True) is False:
            raise HindsightOperationError("Hindsight did not confirm that the ticket was retained.")

    def recall_incidents(
        self, *, customer_id: str, customer_name: str, query: str
    ) -> list[MemoryItem]:
        result = self.client.recall(
            bank_id=self._ensure_customer_bank(customer_id, customer_name),
            query=(
                f"Customer identifier: {customer_id}\n"
                f"Find prior support incidents relevant to this issue:\n{query.strip()}"
            ),
            max_tokens=3000,
            budget="mid",
        )
        items = getattr(result, "results", None)
        if items is None:
            raise HindsightOperationError("Hindsight recall returned an unexpected response.")
        return [
            MemoryItem(
                text=str(getattr(item, "text", "")).strip(),
                memory_type=str(getattr(item, "type", "memory")),
            )
            for item in items
            if str(getattr(item, "text", "")).strip()
        ]

    def reflect_on_issue(
        self,
        *,
        customer_id: str,
        customer_name: str,
        issue: str,
        recalled: list[MemoryItem],
    ) -> ReflectAnswer:
        related_context = "\n\n".join(
            f"Retrieved memory ({memory.memory_type}): {memory.text}" for memory in recalled
        ) or "Recall returned no related memories for this customer. Do not imply that prior history exists."
        context = (
            f"Current customer: {customer_name} ({customer_id}).\n"
            f"Current reported issue: {issue.strip()}\n\n"
            f"Relevant information returned by the preceding recall call:\n{related_context}\n\n"
            "Respond as a careful customer support representative. Explain how a prior incident may relate, "
            "if one was returned. Treat previous root causes and resolutions as clues, not confirmed causes. "
            "Ask the representative to verify the current symptoms and environment before recommending an "
            "old fix. Do not claim a diagnosis or action that has not been verified. If recall returned no "
            "memories, say that no relevant history was found and ask concise diagnostic questions."
        )
        response = self.client.reflect(
            bank_id=self._ensure_customer_bank(customer_id, customer_name),
            query=(
                f"For {customer_name} ({customer_id}), prepare a cautious support response to this new issue: "
                f"{issue.strip()}. Relate it to relevant prior incidents when supported by memory."
            ),
            context=context,
            budget="mid",
        )
        answer = str(getattr(response, "text", "")).strip()
        if not answer:
            raise HindsightOperationError("Hindsight reflect returned an empty response.")
        sources = getattr(response, "based_on", None) or ()
        return ReflectAnswer(text=answer, based_on=tuple(str(source) for source in sources))
