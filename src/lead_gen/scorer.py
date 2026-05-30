"""
Lead Scoring Algorithm

Scores property leads 0–100 based on weighted motivation factors.
Higher scores indicate higher likelihood of a motivated seller.

Usage:
    python -m src.lead_gen.scorer --input data/filtered_leads.csv --output data/scored_leads.csv
"""

import argparse
import csv
import logging
from dataclasses import dataclass
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


@dataclass
class ScoringWeights:
    """Configurable weights for each motivation factor (must sum to 100)."""

    pre_foreclosure: int = 25
    tax_delinquent: int = 20
    vacant: int = 15
    probate: int = 15
    absentee: int = 10
    high_equity: int = 10
    long_ownership: int = 5

    def total(self) -> int:
        return (
            self.pre_foreclosure
            + self.tax_delinquent
            + self.vacant
            + self.probate
            + self.absentee
            + self.high_equity
            + self.long_ownership
        )


DEFAULT_WEIGHTS = ScoringWeights()

# Thresholds
HIGH_EQUITY_THRESHOLD = 0.50  # 50%+ equity = high equity
LONG_OWNERSHIP_YEARS = 10


def score_lead(lead: dict[str, str], weights: ScoringWeights = DEFAULT_WEIGHTS) -> int:
    """
    Score a single lead based on motivation factors.

    Args:
        lead: Dictionary of lead properties (from CSV row).
        weights: Scoring weights configuration.

    Returns:
        Integer score 0–100.
    """
    score = 0

    # Pre-foreclosure (NOD filed)
    if _is_truthy(lead.get("is_pre_foreclosure", "")):
        score += weights.pre_foreclosure

    # Tax delinquent
    if _is_truthy(lead.get("is_tax_delinquent", "")) or lead.get("tax_status", "").lower() == "delinquent":
        score += weights.tax_delinquent

    # Vacant property
    if _is_truthy(lead.get("is_vacant", "")):
        score += weights.vacant

    # Probate / inherited
    if _is_truthy(lead.get("is_probate", "")):
        score += weights.probate

    # Absentee owner
    if _is_truthy(lead.get("is_absentee", "")):
        score += weights.absentee

    # High equity (owner has significant equity in the property)
    equity = _safe_float(lead.get("equity_estimate", "0"))
    market_value = _safe_float(lead.get("market_value", "0"))
    if market_value > 0 and equity / market_value >= HIGH_EQUITY_THRESHOLD:
        score += weights.high_equity

    # Long ownership (tired landlord / elderly)
    years_owned = _safe_int(lead.get("years_owned", "0"))
    if years_owned >= LONG_OWNERSHIP_YEARS:
        score += weights.long_ownership

    # Bonus: multiple distress signals compound motivation
    distress_count = sum([
        _is_truthy(lead.get("is_pre_foreclosure", "")),
        _is_truthy(lead.get("is_tax_delinquent", "")),
        _is_truthy(lead.get("is_vacant", "")),
        _is_truthy(lead.get("is_probate", "")),
        _is_truthy(lead.get("has_code_violations", "")),
    ])
    if distress_count >= 3:
        score = min(100, score + 10)  # Bonus for triple distress
    elif distress_count >= 2:
        score = min(100, score + 5)  # Bonus for double distress

    return min(100, max(0, score))


def classify_lead(score: int) -> str:
    """Classify a lead based on its score."""
    if score >= 70:
        return "HOT"
    elif score >= 40:
        return "WARM"
    else:
        return "COLD"


def score_leads_file(input_path: str, output_path: str, weights: ScoringWeights = DEFAULT_WEIGHTS) -> None:
    """Read leads from CSV, score them, and write scored results."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    with open(input_path, "r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        if reader.fieldnames is None:
            logger.error("Input file has no headers: %s", input_path)
            return

        fieldnames = list(reader.fieldnames) + ["score", "classification"]

        rows: list[dict[str, str]] = []
        for row in reader:
            lead_score = score_lead(row, weights)
            row["score"] = str(lead_score)
            row["classification"] = classify_lead(lead_score)
            rows.append(row)

    # Sort by score descending
    rows.sort(key=lambda r: int(r.get("score", "0")), reverse=True)

    with open(output_path, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    hot = sum(1 for r in rows if r["classification"] == "HOT")
    warm = sum(1 for r in rows if r["classification"] == "WARM")
    cold = sum(1 for r in rows if r["classification"] == "COLD")

    logger.info(
        "Scored %d leads: %d HOT, %d WARM, %d COLD → %s",
        len(rows), hot, warm, cold, output_path,
    )


def _is_truthy(value: str) -> bool:
    return value.strip().lower() in ("true", "yes", "1", "y")


def _safe_float(value: str) -> float:
    try:
        return float(value.replace(",", "").replace("$", ""))
    except (ValueError, AttributeError):
        return 0.0


def _safe_int(value: str) -> int:
    try:
        return int(value.replace(",", ""))
    except (ValueError, AttributeError):
        return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Score and rank property leads")
    parser.add_argument("--input", required=True, help="Input CSV file of leads")
    parser.add_argument("--output", required=True, help="Output CSV file with scores")
    args = parser.parse_args()

    score_leads_file(args.input, args.output)


if __name__ == "__main__":
    main()
