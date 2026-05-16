"""
Skip Tracing Helper

Finds contact information (phone, email) for property owners
using public data sources and optional paid APIs.

Skip tracing is essential for wholesaling — you need to reach
property owners who may not be easily findable.
"""

import logging
import re
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


@dataclass
class ContactInfo:
    """Contact information found via skip tracing."""

    owner_name: str = ""
    phone_numbers: list[str] | None = None
    email_addresses: list[str] | None = None
    mailing_address: str = ""
    data_source: str = ""
    confidence: str = ""  # high, medium, low

    def __post_init__(self) -> None:
        if self.phone_numbers is None:
            self.phone_numbers = []
        if self.email_addresses is None:
            self.email_addresses = []


def normalize_phone(phone: str) -> str:
    """Normalize a phone number to E.164 format."""
    digits = re.sub(r"[^\d]", "", phone)
    if len(digits) == 10:
        return f"+1{digits}"
    elif len(digits) == 11 and digits.startswith("1"):
        return f"+{digits}"
    return phone


def skip_trace_from_public_records(
    owner_name: str,
    property_address: str,
    city: str = "",
    state: str = "CA",
) -> Optional[ContactInfo]:
    """
    Attempt to find contact info using public records.

    This is a basic implementation using free/public sources.
    For production use, integrate with paid skip tracing services like:
    - BatchSkipTracing (batchskiptracing.com)
    - REISkip (reiskip.com)
    - PropStream Skip Tracing
    - TLO / LexisNexis
    """
    logger.info("Skip tracing: %s at %s, %s %s", owner_name, property_address, city, state)

    # Placeholder — in production, this would query actual data sources
    # For now, return empty contact info to be filled manually or via paid API
    return ContactInfo(
        owner_name=owner_name,
        mailing_address=property_address,
        data_source="public_records",
        confidence="low",
    )


def skip_trace_batch(
    leads: list[dict[str, str]],
    output_path: str = "",
) -> list[ContactInfo]:
    """
    Skip trace a batch of leads.

    Args:
        leads: List of lead dicts with 'owner_name', 'address', 'city' fields.
        output_path: Optional path to save results as CSV.

    Returns:
        List of ContactInfo objects.
    """
    results: list[ContactInfo] = []

    for lead in leads:
        contact = skip_trace_from_public_records(
            owner_name=lead.get("owner_name", ""),
            property_address=lead.get("address", ""),
            city=lead.get("city", ""),
        )
        if contact:
            results.append(contact)

    logger.info("Skip traced %d / %d leads", len(results), len(leads))

    if output_path and results:
        import csv
        from pathlib import Path

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["owner_name", "phones", "emails", "mailing_address", "source", "confidence"])
            for c in results:
                writer.writerow([
                    c.owner_name,
                    "; ".join(c.phone_numbers or []),
                    "; ".join(c.email_addresses or []),
                    c.mailing_address,
                    c.data_source,
                    c.confidence,
                ])
        logger.info("Skip trace results saved to %s", output_path)

    return results
