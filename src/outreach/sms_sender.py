"""
SMS Sender (Twilio)

Sends outreach SMS messages via Twilio.
Must comply with TCPA regulations — only contact numbers that have
not opted out and where you have a legitimate reason for contact.

Configuration via environment variables:
    TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER
"""

import logging
import os

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


def send_sms(to_number: str, message: str) -> bool:
    """
    Send an SMS via Twilio.

    Args:
        to_number: Recipient phone number (E.164 format, e.g., +15551234567).
        message: SMS message body (max 1600 chars, 160 per segment).

    Returns:
        True if sent successfully, False otherwise.
    """
    account_sid = os.getenv("TWILIO_ACCOUNT_SID", "")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN", "")
    from_number = os.getenv("TWILIO_PHONE_NUMBER", "")

    if not all([account_sid, auth_token, from_number]):
        logger.error(
            "Twilio credentials not configured. Set TWILIO_ACCOUNT_SID, "
            "TWILIO_AUTH_TOKEN, and TWILIO_PHONE_NUMBER."
        )
        return False

    if not to_number:
        logger.warning("No recipient phone number provided.")
        return False

    # Ensure E.164 format
    if not to_number.startswith("+"):
        to_number = "+1" + to_number.lstrip("1").replace("-", "").replace("(", "").replace(")", "").replace(" ", "")

    try:
        from twilio.rest import Client

        client = Client(account_sid, auth_token)
        sms = client.messages.create(
            body=message[:1600],
            from_=from_number,
            to=to_number,
        )
        logger.info("SMS sent to %s (SID: %s)", to_number, sms.sid)
        return True
    except Exception as exc:
        logger.error("Failed to send SMS to %s: %s", to_number, exc)
        return False


def send_bulk_sms(
    recipients: list[dict[str, str]],
    message_template: str,
    delay_seconds: float = 3.0,
) -> dict[str, int]:
    """
    Send SMS to a list of recipients with rate limiting.

    TCPA Compliance Reminders:
    - Only contact numbers where you have express consent or a legitimate purpose
    - Honor opt-out requests immediately (STOP keyword)
    - Include your identity in the message
    - Do not send before 8am or after 9pm local time

    Args:
        recipients: List of dicts with 'phone' and other fields.
        message_template: Message text (can contain {name}, {address}, etc.).
        delay_seconds: Delay between sends.

    Returns:
        Stats dict: {"sent": N, "failed": N}
    """
    import time

    stats = {"sent": 0, "failed": 0}

    for recipient in recipients:
        phone = recipient.get("phone", "")
        if not phone:
            stats["failed"] += 1
            continue

        message = message_template.format(**recipient)

        if send_sms(phone, message):
            stats["sent"] += 1
        else:
            stats["failed"] += 1

        time.sleep(delay_seconds)

    logger.info("Bulk SMS complete: %s", stats)
    return stats
