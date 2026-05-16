"""
Buyer List Manager

CRUD operations for your cash buyer / investor database.
Supports CSV storage and optional Airtable CRM sync.

Usage:
    python -m src.investor_mgmt.buyer_list --action list
    python -m src.investor_mgmt.buyer_list --action add --name "John Smith" --email "john@inv.com"
"""

import argparse
import csv
import logging
import os
from dataclasses import dataclass, asdict
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

DEFAULT_BUYERS_FILE = "data/buyers.csv"

BUYER_FIELDS = [
    "name", "email", "phone", "company",
    "preferred_areas", "min_price", "max_price",
    "property_types", "proof_of_funds",
    "reliability_score", "notes", "date_added",
]


@dataclass
class Buyer:
    """Represents a cash buyer / investor."""

    name: str = ""
    email: str = ""
    phone: str = ""
    company: str = ""
    preferred_areas: str = ""  # Comma-separated cities/zips
    min_price: float = 0.0
    max_price: float = 0.0
    property_types: str = ""  # SFR, Multi-family, Commercial
    proof_of_funds: str = "no"
    reliability_score: int = 5  # 1-10
    notes: str = ""
    date_added: str = ""


def _ensure_file(filepath: str) -> None:
    """Create the buyers CSV with headers if it doesn't exist."""
    path = Path(filepath)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=BUYER_FIELDS)
            writer.writeheader()
        logger.info("Created new buyers file: %s", filepath)


def list_buyers(filepath: str = DEFAULT_BUYERS_FILE) -> list[dict[str, str]]:
    """Read and return all buyers from the CSV."""
    _ensure_file(filepath)
    with open(filepath, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add_buyer(buyer: Buyer, filepath: str = DEFAULT_BUYERS_FILE) -> None:
    """Add a new buyer to the CSV."""
    import time

    _ensure_file(filepath)
    if not buyer.date_added:
        buyer.date_added = time.strftime("%Y-%m-%d")

    row = asdict(buyer)
    with open(filepath, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=BUYER_FIELDS)
        writer.writerow(row)

    logger.info("Added buyer: %s (%s)", buyer.name, buyer.email)


def search_buyers(
    query: str,
    filepath: str = DEFAULT_BUYERS_FILE,
) -> list[dict[str, str]]:
    """Search buyers by name, email, company, or preferred areas."""
    buyers = list_buyers(filepath)
    query_lower = query.lower()
    return [
        b for b in buyers
        if query_lower in b.get("name", "").lower()
        or query_lower in b.get("email", "").lower()
        or query_lower in b.get("company", "").lower()
        or query_lower in b.get("preferred_areas", "").lower()
    ]


def sync_to_airtable(filepath: str = DEFAULT_BUYERS_FILE) -> bool:
    """Sync the local buyer list to Airtable CRM."""
    api_key = os.getenv("AIRTABLE_API_KEY")
    base_id = os.getenv("AIRTABLE_BASE_ID")
    table_name = os.getenv("AIRTABLE_BUYERS_TABLE", "Buyers")

    if not api_key or not base_id:
        logger.warning("Airtable not configured. Skipping sync.")
        return False

    try:
        from pyairtable import Api

        api = Api(api_key)
        table = api.table(base_id, table_name)

        buyers = list_buyers(filepath)
        for buyer in buyers:
            table.create(
                {
                    "Name": buyer.get("name", ""),
                    "Email": buyer.get("email", ""),
                    "Phone": buyer.get("phone", ""),
                    "Company": buyer.get("company", ""),
                    "Preferred Areas": buyer.get("preferred_areas", ""),
                    "Min Price": float(buyer.get("min_price", 0)),
                    "Max Price": float(buyer.get("max_price", 0)),
                    "Property Types": buyer.get("property_types", ""),
                    "Proof of Funds": buyer.get("proof_of_funds", ""),
                    "Reliability Score": int(buyer.get("reliability_score", 5)),
                    "Notes": buyer.get("notes", ""),
                },
            )

        logger.info("Synced %d buyers to Airtable", len(buyers))
        return True
    except Exception as exc:
        logger.error("Airtable sync failed: %s", exc)
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage your cash buyer list")
    parser.add_argument("--action", choices=["list", "add", "search", "sync"], required=True)
    parser.add_argument("--name", default="")
    parser.add_argument("--email", default="")
    parser.add_argument("--phone", default="")
    parser.add_argument("--company", default="")
    parser.add_argument("--areas", default="")
    parser.add_argument("--query", default="")
    parser.add_argument("--file", default=DEFAULT_BUYERS_FILE)
    args = parser.parse_args()

    if args.action == "list":
        buyers = list_buyers(args.file)
        for b in buyers:
            print(f"  {b.get('name', '')} | {b.get('email', '')} | {b.get('preferred_areas', '')}")
        print(f"\nTotal: {len(buyers)} buyers")

    elif args.action == "add":
        buyer = Buyer(
            name=args.name,
            email=args.email,
            phone=args.phone,
            company=args.company,
            preferred_areas=args.areas,
        )
        add_buyer(buyer, args.file)

    elif args.action == "search":
        results = search_buyers(args.query, args.file)
        for b in results:
            print(f"  {b.get('name', '')} | {b.get('email', '')} | {b.get('preferred_areas', '')}")
        print(f"\nFound: {len(results)} buyers")

    elif args.action == "sync":
        sync_to_airtable(args.file)


if __name__ == "__main__":
    main()
