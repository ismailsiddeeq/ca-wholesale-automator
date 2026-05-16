"""
Outreach Campaign Manager

Orchestrates multi-channel outreach campaigns (email, SMS, direct mail)
to motivated sellers based on scored leads.

Usage:
    python -m src.outreach.campaign --leads data/scored_leads.csv \
        --template templates/email_initial.txt --min-score 70 --channel email
"""

import argparse
import csv
import logging
import os
from typing import Optional

from dotenv import load_dotenv
from jinja2 import Template

from src.outreach.email_sender import send_email
from src.outreach.sms_sender import send_sms

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def load_template(template_path: str) -> Template:
    """Load a Jinja2 template from a file."""
    with open(template_path, "r", encoding="utf-8") as f:
        return Template(f.read())


def personalize_message(template: Template, lead: dict[str, str]) -> str:
    """Render a template with lead-specific data."""
    return template.render(
        owner_name=lead.get("owner_name", "Property Owner"),
        address=lead.get("address", "your property"),
        city=lead.get("city", ""),
        county=lead.get("county", ""),
        property_type=lead.get("property_type", "property"),
        your_name=os.getenv("YOUR_NAME", "A Local Investor"),
        your_phone=os.getenv("YOUR_PHONE", ""),
        your_email=os.getenv("YOUR_EMAIL", ""),
        your_company=os.getenv("YOUR_COMPANY", ""),
    )


def generate_ai_personalization(lead: dict[str, str]) -> Optional[str]:
    """
    Use OpenAI to generate a personalized opening line based on the lead's
    specific situation (foreclosure, probate, vacant, etc.).
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    try:
        import openai

        client = openai.OpenAI(api_key=api_key)

        situation_parts: list[str] = []
        if lead.get("is_pre_foreclosure", "").lower() in ("true", "yes", "1"):
            situation_parts.append("facing pre-foreclosure")
        if lead.get("is_tax_delinquent", "").lower() in ("true", "yes", "1"):
            situation_parts.append("has delinquent property taxes")
        if lead.get("is_vacant", "").lower() in ("true", "yes", "1"):
            situation_parts.append("property appears vacant")
        if lead.get("is_probate", "").lower() in ("true", "yes", "1"):
            situation_parts.append("inherited/probate property")
        if lead.get("is_absentee", "").lower() in ("true", "yes", "1"):
            situation_parts.append("absentee owner")

        if not situation_parts:
            return None

        situation = ", ".join(situation_parts)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You write empathetic, professional one-line opening sentences "
                        "for real estate investor outreach letters. Be genuine and helpful, "
                        "never pushy or salesy. Keep it to one sentence."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Write a personalized opening line for a letter to a property owner "
                        f"at {lead.get('address', 'a property')} in {lead.get('city', 'California')} "
                        f"who is {situation}."
                    ),
                },
            ],
            max_tokens=100,
            temperature=0.7,
        )

        return response.choices[0].message.content.strip()
    except Exception as exc:
        logger.warning("AI personalization failed: %s", exc)
        return None


def run_campaign(
    leads_path: str,
    template_path: str,
    channel: str = "email",
    min_score: int = 0,
    max_sends: int = 50,
    dry_run: bool = False,
) -> dict[str, int]:
    """
    Run an outreach campaign against scored leads.

    Args:
        leads_path: Path to scored leads CSV.
        template_path: Path to message template.
        channel: "email", "sms", or "both".
        min_score: Minimum lead score to include.
        max_sends: Maximum messages to send in this batch.
        dry_run: If True, generate messages but don't actually send.

    Returns:
        Dictionary with send counts: {"sent": N, "skipped": N, "failed": N}
    """
    template = load_template(template_path)
    stats = {"sent": 0, "skipped": 0, "failed": 0}

    with open(leads_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if stats["sent"] >= max_sends:
                break

            # Filter by minimum score
            score = int(row.get("score", "0"))
            if score < min_score:
                stats["skipped"] += 1
                continue

            # Personalize the message
            message = personalize_message(template, row)

            # Optionally add AI personalization
            ai_opener = generate_ai_personalization(row)
            if ai_opener:
                message = ai_opener + "\n\n" + message

            if dry_run:
                logger.info(
                    "[DRY RUN] Would send %s to %s (score: %d):\n%s\n---",
                    channel, row.get("owner_name", "Unknown"), score, message[:200],
                )
                stats["sent"] += 1
                continue

            # Send via the chosen channel
            try:
                if channel in ("email", "both"):
                    owner_email = row.get("owner_email", "")
                    if owner_email:
                        subject = f"Interested in Your Property at {row.get('address', 'your property')}"
                        send_email(owner_email, subject, message)
                        logger.info("Email sent to %s (%s)", row.get("owner_name"), owner_email)

                if channel in ("sms", "both"):
                    owner_phone = row.get("owner_phone", "")
                    if owner_phone:
                        send_sms(owner_phone, message[:160])  # SMS max 160 chars
                        logger.info("SMS sent to %s (%s)", row.get("owner_name"), owner_phone)

                stats["sent"] += 1
            except Exception as exc:
                logger.error("Failed to send to %s: %s", row.get("owner_name"), exc)
                stats["failed"] += 1

    logger.info("Campaign complete: %s", stats)
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Run outreach campaign to motivated sellers")
    parser.add_argument("--leads", required=True, help="Path to scored leads CSV")
    parser.add_argument("--template", required=True, help="Path to message template")
    parser.add_argument("--channel", choices=["email", "sms", "both"], default="email")
    parser.add_argument("--min-score", type=int, default=0, help="Minimum lead score")
    parser.add_argument("--max-sends", type=int, default=50, help="Max messages per batch")
    parser.add_argument("--dry-run", action="store_true", help="Preview without sending")
    args = parser.parse_args()

    run_campaign(
        args.leads, args.template, args.channel,
        args.min_score, args.max_sends, args.dry_run,
    )


if __name__ == "__main__":
    main()
