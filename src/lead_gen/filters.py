"""
Lead Filtering Module

Applies distressed property filters to raw lead data to identify
motivated sellers.

Usage:
    python -m src.lead_gen.filters --input data/raw_leads.csv --output data/filtered_leads.csv \
        --filters pre_foreclosure,tax_delinquent,vacant,absentee
"""

import argparse
import csv
import logging
from pathlib import Path
from typing import Callable

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def _is_truthy(value: str) -> bool:
    return value.strip().lower() in ("true", "yes", "1", "y")


# ---------------------------------------------------------------------------
# Filter functions — each takes a CSV row dict and returns True to keep
# ---------------------------------------------------------------------------

def filter_pre_foreclosure(row: dict[str, str]) -> bool:
    """Keep leads with pre-foreclosure / NOD status."""
    return _is_truthy(row.get("is_pre_foreclosure", ""))


def filter_tax_delinquent(row: dict[str, str]) -> bool:
    """Keep leads with delinquent property taxes."""
    if _is_truthy(row.get("is_tax_delinquent", "")):
        return True
    return row.get("tax_status", "").lower() == "delinquent"


def filter_vacant(row: dict[str, str]) -> bool:
    """Keep leads for vacant/abandoned properties."""
    return _is_truthy(row.get("is_vacant", ""))


def filter_absentee(row: dict[str, str]) -> bool:
    """Keep leads where the owner's mailing address differs from property address."""
    if _is_truthy(row.get("is_absentee", "")):
        return True
    # Heuristic: if mailing address is present and different from property address
    mailing = row.get("owner_mailing_address", "").strip().lower()
    property_addr = row.get("address", "").strip().lower()
    if mailing and property_addr and mailing != property_addr:
        return True
    return False


def filter_probate(row: dict[str, str]) -> bool:
    """Keep leads flagged as probate/inherited properties."""
    return _is_truthy(row.get("is_probate", ""))


def filter_code_violations(row: dict[str, str]) -> bool:
    """Keep leads with code violations."""
    return _is_truthy(row.get("has_code_violations", ""))


def filter_high_equity(row: dict[str, str]) -> bool:
    """Keep leads where owner has 50%+ equity."""
    try:
        equity = float(row.get("equity_estimate", "0").replace(",", "").replace("$", ""))
        market_value = float(row.get("market_value", "0").replace(",", "").replace("$", ""))
        if market_value > 0:
            return equity / market_value >= 0.50
    except ValueError:
        pass
    return False


def filter_long_ownership(row: dict[str, str]) -> bool:
    """Keep leads where owner has held property for 10+ years."""
    try:
        years = int(row.get("years_owned", "0"))
        return years >= 10
    except ValueError:
        return False


# Registry of available filters
AVAILABLE_FILTERS: dict[str, Callable[[dict[str, str]], bool]] = {
    "pre_foreclosure": filter_pre_foreclosure,
    "tax_delinquent": filter_tax_delinquent,
    "vacant": filter_vacant,
    "absentee": filter_absentee,
    "probate": filter_probate,
    "code_violations": filter_code_violations,
    "high_equity": filter_high_equity,
    "long_ownership": filter_long_ownership,
}


def apply_filters(
    input_path: str,
    output_path: str,
    filter_names: list[str],
    require_all: bool = False,
) -> None:
    """
    Filter leads from a CSV file.

    Args:
        input_path: Path to input CSV.
        output_path: Path to output CSV.
        filter_names: List of filter names to apply.
        require_all: If True, lead must match ALL filters. If False, lead must
                     match ANY filter (default).
    """
    active_filters: list[Callable[[dict[str, str]], bool]] = []
    for name in filter_names:
        name = name.strip().lower()
        if name in AVAILABLE_FILTERS:
            active_filters.append(AVAILABLE_FILTERS[name])
        else:
            logger.warning("Unknown filter '%s'. Available: %s", name, list(AVAILABLE_FILTERS.keys()))

    if not active_filters:
        logger.error("No valid filters specified. Aborting.")
        return

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    kept = 0
    total = 0

    with open(input_path, "r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        if reader.fieldnames is None:
            logger.error("Input file has no headers: %s", input_path)
            return

        with open(output_path, "w", newline="", encoding="utf-8") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
            writer.writeheader()

            for row in reader:
                total += 1
                results = [f(row) for f in active_filters]

                if require_all:
                    passes = all(results)
                else:
                    passes = any(results)

                if passes:
                    writer.writerow(row)
                    kept += 1

    logger.info(
        "Filtered %d → %d leads (%d removed) using filters: %s [mode=%s]",
        total, kept, total - kept,
        ", ".join(filter_names),
        "ALL" if require_all else "ANY",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Filter property leads for motivated sellers")
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--output", required=True, help="Output CSV file")
    parser.add_argument(
        "--filters",
        required=True,
        help="Comma-separated filter names: " + ", ".join(AVAILABLE_FILTERS.keys()),
    )
    parser.add_argument(
        "--require-all",
        action="store_true",
        help="Require ALL filters to match (default: ANY)",
    )
    args = parser.parse_args()

    filter_names = [f.strip() for f in args.filters.split(",")]
    apply_filters(args.input, args.output, filter_names, args.require_all)


if __name__ == "__main__":
    main()
