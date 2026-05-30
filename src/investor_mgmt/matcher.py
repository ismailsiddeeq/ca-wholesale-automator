"""
Deal-to-Buyer Matcher

Matches wholesale deals to the most suitable cash buyers based on
buyer preferences (area, price range, property type).

Usage:
    python -m src.investor_mgmt.matcher --deal data/deals/sample_deal.json --buyers data/buyers.csv
"""

import argparse
import csv
import json
import logging
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


@dataclass
class MatchResult:
    """Result of matching a deal to a buyer."""

    buyer_name: str
    buyer_email: str
    buyer_phone: str
    match_score: float  # 0.0–1.0
    match_reasons: list[str]


def load_deal(deal_path: str) -> dict:
    """Load deal details from a JSON file."""
    with open(deal_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_buyers(buyers_path: str) -> list[dict[str, str]]:
    """Load buyer list from CSV."""
    with open(buyers_path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def match_deal_to_buyers(
    deal: dict,
    buyers: list[dict[str, str]],
    top_n: int = 10,
) -> list[MatchResult]:
    """
    Match a deal to the best buyers.

    Scoring factors:
    - Area match (buyer's preferred areas include deal city/county)
    - Price match (deal price is within buyer's min/max range)
    - Property type match
    - Reliability score
    - Proof of funds on file

    Args:
        deal: Deal details dict (city, county, price, property_type, arv, etc.).
        buyers: List of buyer dicts from CSV.
        top_n: Number of top matches to return.

    Returns:
        List of MatchResult objects sorted by match_score descending.
    """
    deal_city = deal.get("city", "").lower()
    deal_county = deal.get("county", "").lower()
    deal_price = float(deal.get("total_buyer_price", deal.get("contract_price", 0)))
    deal_property_type = deal.get("property_type", "").lower()

    results: list[MatchResult] = []

    for buyer in buyers:
        score = 0.0
        reasons: list[str] = []

        # Area match (0.30 weight)
        preferred_areas = [a.strip().lower() for a in buyer.get("preferred_areas", "").split(",")]
        if deal_city in preferred_areas or deal_county in preferred_areas:
            score += 0.30
            reasons.append(f"Area match: {deal_city or deal_county}")
        elif any(area in deal_city or area in deal_county for area in preferred_areas if area):
            score += 0.15
            reasons.append("Partial area match")

        # Price match (0.25 weight)
        try:
            min_price = float(buyer.get("min_price", "0"))
            max_price = float(buyer.get("max_price", "999999999"))
        except ValueError:
            min_price, max_price = 0, 999999999

        if min_price <= deal_price <= max_price:
            score += 0.25
            reasons.append(f"Price in range: ${min_price:,.0f}–${max_price:,.0f}")
        elif deal_price <= max_price * 1.1:  # Within 10% of max
            score += 0.10
            reasons.append("Price slightly above range")

        # Property type match (0.20 weight)
        buyer_types = [t.strip().lower() for t in buyer.get("property_types", "").split(",")]
        if deal_property_type in buyer_types:
            score += 0.20
            reasons.append(f"Property type match: {deal_property_type}")
        elif not buyer_types or buyer_types == [""]:
            score += 0.10  # No preference = flexible buyer
            reasons.append("No property type preference (flexible)")

        # Proof of funds (0.15 weight)
        if buyer.get("proof_of_funds", "").lower() in ("yes", "true", "1", "y"):
            score += 0.15
            reasons.append("Proof of funds on file")

        # Reliability score (0.10 weight)
        try:
            reliability = int(buyer.get("reliability_score", "5"))
        except ValueError:
            reliability = 5
        score += (reliability / 10) * 0.10
        if reliability >= 8:
            reasons.append(f"High reliability ({reliability}/10)")

        results.append(MatchResult(
            buyer_name=buyer.get("name", "Unknown"),
            buyer_email=buyer.get("email", ""),
            buyer_phone=buyer.get("phone", ""),
            match_score=round(score, 3),
            match_reasons=reasons,
        ))

    # Sort by match score descending
    results.sort(key=lambda r: r.match_score, reverse=True)
    return results[:top_n]


def format_match_results(results: list[MatchResult]) -> str:
    """Format match results for display."""
    lines: list[str] = []
    lines.append("=" * 60)
    lines.append("DEAL-TO-BUYER MATCH RESULTS")
    lines.append("=" * 60)

    for i, result in enumerate(results, 1):
        pct = result.match_score * 100
        lines.append(f"\n#{i} — {result.buyer_name} ({pct:.0f}% match)")
        lines.append(f"   Email: {result.buyer_email}")
        lines.append(f"   Phone: {result.buyer_phone}")
        for reason in result.match_reasons:
            lines.append(f"   ✓ {reason}")

    lines.append("\n" + "=" * 60)
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Match a wholesale deal to cash buyers")
    parser.add_argument("--deal", required=True, help="Path to deal JSON file")
    parser.add_argument("--buyers", required=True, help="Path to buyers CSV file")
    parser.add_argument("--top", type=int, default=10, help="Number of top matches to show")
    args = parser.parse_args()

    deal = load_deal(args.deal)
    buyers = load_buyers(args.buyers)

    logger.info("Matching deal in %s to %d buyers...", deal.get("city", "Unknown"), len(buyers))
    results = match_deal_to_buyers(deal, buyers, args.top)

    print(format_match_results(results))


if __name__ == "__main__":
    main()
