"""
Email Sender

Sends outreach emails via SMTP (Gmail, SendGrid, etc.).
Supports both plain text and HTML emails.

Configuration via environment variables:
    SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD
"""

import logging
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


def send_email(
    to_address: str,
    subject: str,
    body: str,
    html_body: str = "",
    from_name: str = "",
) -> bool:
    """
    Send an email via SMTP.

    Args:
        to_address: Recipient email address.
        subject: Email subject line.
        body: Plain text email body.
        html_body: Optional HTML version of the body.
        from_name: Optional sender display name.

    Returns:
        True if sent successfully, False otherwise.
    """
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER", "")
    smtp_password = os.getenv("SMTP_PASSWORD", "")

    if not smtp_user or not smtp_password:
        logger.error("SMTP credentials not configured. Set SMTP_USER and SMTP_PASSWORD.")
        return False

    if not to_address:
        logger.warning("No recipient email address provided.")
        return False

    sender = f"{from_name} <{smtp_user}>" if from_name else smtp_user

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = to_address

    msg.attach(MIMEText(body, "plain"))
    if html_body:
        msg.attach(MIMEText(html_body, "html"))

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(smtp_user, smtp_password)
            server.sendmail(smtp_user, to_address, msg.as_string())
        logger.info("Email sent to %s: %s", to_address, subject)
        return True
    except smtplib.SMTPAuthenticationError:
        logger.error(
            "SMTP authentication failed. For Gmail, use an App Password: "
            "https://myaccount.google.com/apppasswords"
        )
        return False
    except Exception as exc:
        logger.error("Failed to send email to %s: %s", to_address, exc)
        return False


def send_bulk_emails(
    recipients: list[dict[str, str]],
    subject_template: str,
    body_template: str,
    delay_seconds: float = 2.0,
) -> dict[str, int]:
    """
    Send emails to a list of recipients with rate limiting.

    Args:
        recipients: List of dicts with 'email', 'name', and other fields.
        subject_template: Subject line (can contain {name}, {address}, etc.).
        body_template: Body text (can contain {name}, {address}, etc.).
        delay_seconds: Delay between sends to avoid rate limits.

    Returns:
        Stats dict: {"sent": N, "failed": N}
    """
    import time

    stats = {"sent": 0, "failed": 0}

    for recipient in recipients:
        email = recipient.get("email", "")
        if not email:
            stats["failed"] += 1
            continue

        subject = subject_template.format(**recipient)
        body = body_template.format(**recipient)

        if send_email(email, subject, body):
            stats["sent"] += 1
        else:
            stats["failed"] += 1

        time.sleep(delay_seconds)

    logger.info("Bulk email complete: %s", stats)
    return stats
