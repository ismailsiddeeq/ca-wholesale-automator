"""
CRM Integration (Airtable)

Syncs leads, buyers, and deals to Airtable for visual tracking and management.
Also supports triggering Make.com webhooks for workflow automation.

Configuration via environment variables:
    AIRTABLE_API_KEY, AIRTABLE_BASE_ID, MAKE_WEBHOOK_URL
"""

import logging
import os

import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


def get_airtable_client():
    """Get an authenticated Airtable API client."""
    api_key = os.getenv("AIRTABLE_API_KEY")
    base_id = os.getenv("AIRTABLE_BASE_ID")

    if not api_key or not base_id:
        logger.warning("Airtable not configured. Set AIRTABLE_API_KEY and AIRTABLE_BASE_ID.")
        return None, None

    try:
        from pyairtable import Api

        api = Api(api_key)
        return api, base_id
    except ImportError:
        logger.error("pyairtable not installed. Run: pip install pyairtable")
        return None, None


def push_lead_to_crm(lead: dict[str, str]) -> bool:
    """Push a single lead to the Airtable Leads table."""
    api, base_id = get_airtable_client()
    if not api or not base_id:
        return False

    table_name = os.getenv("AIRTABLE_LEADS_TABLE", "Leads")

    try:
        table = api.table(base_id, table_name)
        table.create({
            "Address": lead.get("address", ""),
            "City": lead.get("city", ""),
            "County": lead.get("county", ""),
            "Owner Name": lead.get("owner_name", ""),
            "APN": lead.get("apn", ""),
            "Score": int(lead.get("score", "0")),
            "Classification": lead.get("classification", ""),
            "Status": "New",
            "Pre-Foreclosure": lead.get("is_pre_foreclosure", "").lower() in ("true", "yes", "1"),
            "Tax Delinquent": lead.get("is_tax_delinquent", "").lower() in ("true", "yes", "1"),
            "Vacant": lead.get("is_vacant", "").lower() in ("true", "yes", "1"),
            "Absentee": lead.get("is_absentee", "").lower() in ("true", "yes", "1"),
            "Assessed Value": float(lead.get("assessed_value", "0") or "0"),
            "Notes": lead.get("notes", ""),
        })
        logger.info("Pushed lead to CRM: %s", lead.get("address", "unknown"))
        return True
    except Exception as exc:
        logger.error("Failed to push lead to CRM: %s", exc)
        return False


def push_deal_to_crm(deal: dict) -> bool:
    """Push a deal to the Airtable Deals table."""
    api, base_id = get_airtable_client()
    if not api or not base_id:
        return False

    table_name = os.getenv("AIRTABLE_DEALS_TABLE", "Deals")

    try:
        table = api.table(base_id, table_name)
        table.create({
            "Address": deal.get("address", ""),
            "City": deal.get("city", ""),
            "Contract Price": deal.get("contract_price", 0),
            "ARV": deal.get("arv", 0),
            "Repair Estimate": deal.get("repair_estimate", 0),
            "Assignment Fee": deal.get("assignment_fee", 0),
            "Status": deal.get("status", "Under Contract"),
            "Seller Name": deal.get("seller_name", ""),
            "Buyer Name": deal.get("buyer_name", ""),
            "Closing Date": deal.get("closing_date", ""),
        })
        logger.info("Pushed deal to CRM: %s", deal.get("address", "unknown"))
        return True
    except Exception as exc:
        logger.error("Failed to push deal to CRM: %s", exc)
        return False


def trigger_webhook(event: str, data: dict) -> bool:
    """
    Trigger a Make.com webhook for workflow automation.

    Events:
    - "new_hot_lead" — A lead scored 70+ was found
    - "contract_signed" — Purchase agreement was signed
    - "buyer_found" — An end buyer accepted the deal
    - "deal_closed" — Transaction completed

    Args:
        event: Event type string.
        data: Event payload data.

    Returns:
        True if webhook triggered successfully.
    """
    webhook_url = os.getenv("MAKE_WEBHOOK_URL")
    if not webhook_url:
        logger.warning("Make.com webhook not configured. Set MAKE_WEBHOOK_URL.")
        return False

    payload = {
        "event": event,
        "data": data,
    }

    try:
        response = requests.post(
            webhook_url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=10,
        )
        response.raise_for_status()
        logger.info("Webhook triggered: %s → %s", event, response.status_code)
        return True
    except Exception as exc:
        logger.error("Webhook failed for event '%s': %s", event, exc)
        return False


def push_leads_batch(leads: list[dict[str, str]], min_score: int = 0) -> dict[str, int]:
    """Push multiple leads to CRM, optionally filtering by score."""
    stats = {"pushed": 0, "skipped": 0, "failed": 0}

    for lead in leads:
        score = int(lead.get("score", "0"))
        if score < min_score:
            stats["skipped"] += 1
            continue

        if push_lead_to_crm(lead):
            stats["pushed"] += 1

            # Trigger webhook for hot leads
            if score >= 70:
                trigger_webhook("new_hot_lead", lead)
        else:
            stats["failed"] += 1

    logger.info("CRM batch push: %s", stats)
    return stats
