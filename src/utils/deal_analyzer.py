"""
Deal Analyzer — 70% Rule Calculator

Calculates Maximum Allowable Offer (MAO) and deal profitability
for wholesale real estate transactions.

Usage:
    python -m src.utils.deal_analyzer --arv 400000 --repair-cost 50000 --assignment-fee 15000
"""

import argparse
import json
import logging
import os
from dataclasses import dataclass, asdict

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


@dataclass
class DealAnalysis:
    """Complete analysis of a wholesale deal."""

    # Inputs
    arv: float
    repair_cost: float
    assignment_fee: float
    arv_multiplier: float

    # Calculated
    mao: float  # Maximum Allowable Offer to seller
    total_buyer_price: float  # What end buyer pays (MAO + assignment fee)
    buyer_profit_potential: float  # What buyer stands to make after repairs
    buyer_roi_percent: float  # Buyer's ROI percentage
    deal_spread: float  # ARV - total buyer price - repairs

    # Verdict
    verdict: str  # MAKE OFFER, NEGOTIATE, PASS
    notes: list[str]


def analyze_deal(
    arv: float,
    repair_cost: float,
    assignment_fee: float = 0,
    seller_asking_price: float = 0,
    arv_multiplier: float = 0,
) -> DealAnalysis:
    """
    Analyze a wholesale deal using the 70% Rule.

    The 70% Rule:
        MAO = (ARV x 0.70) - Repair Costs - Assignment Fee

    Args:
        arv: After Repair Value — what the property is worth fully repaired.
        repair_cost: Estimated cost to rehab the property.
        assignment_fee: Your desired profit (default from env or $10,000).
        seller_asking_price: What the seller is asking (0 = not specified).
        arv_multiplier: Override the 70% multiplier (default from env or 0.70).

    Returns:
        DealAnalysis dataclass with all calculations and verdict.
    """
    if not assignment_fee:
        assignment_fee = float(os.getenv("DEFAULT_ASSIGNMENT_FEE", "10000"))
    if not arv_multiplier:
        arv_multiplier = float(os.getenv("DEFAULT_ARV_MULTIPLIER", "0.70"))

    mao = (arv * arv_multiplier) - repair_cost - assignment_fee
    total_buyer_price = mao + assignment_fee
    buyer_profit_potential = arv - total_buyer_price - repair_cost
    buyer_total_investment = total_buyer_price + repair_cost
    buyer_roi_percent = (buyer_profit_potential / buyer_total_investment * 100) if buyer_total_investment > 0 else 0
    deal_spread = arv - total_buyer_price - repair_cost

    notes: list[str] = []

    # Determine verdict
    if seller_asking_price > 0:
        if seller_asking_price <= mao:
            verdict = "MAKE OFFER"
            notes.append(f"Seller asking ${seller_asking_price:,.0f} is at or below MAO ${mao:,.0f}")
        elif seller_asking_price <= mao * 1.05:
            verdict = "NEGOTIATE"
            over = seller_asking_price - mao
            notes.append(f"Seller asking ${over:,.0f} over MAO — try to negotiate down")
        elif seller_asking_price <= mao * 1.15:
            verdict = "NEGOTIATE"
            notes.append("Seller price is 5-15% over MAO — possible with creative terms")
        else:
            verdict = "PASS"
            over_pct = ((seller_asking_price - mao) / mao * 100) if mao > 0 else 999
            notes.append(f"Seller asking {over_pct:.0f}% over MAO — too expensive")
    else:
        verdict = "ANALYZE"
        notes.append("No seller asking price provided — offer at or below MAO")

    # Additional analysis notes
    if buyer_roi_percent < 15:
        notes.append("WARNING: Buyer ROI below 15% — may be hard to find a buyer")
    elif buyer_roi_percent >= 30:
        notes.append("Strong buyer ROI — should attract multiple buyers")

    if repair_cost > arv * 0.30:
        notes.append("WARNING: Repairs exceed 30% of ARV — heavy rehab project")

    if assignment_fee > 20000:
        notes.append("High assignment fee — ensure deal still works for buyer")

    if mao < 0:
        verdict = "PASS"
        notes.append("NEGATIVE MAO — deal does not work at any price")

    return DealAnalysis(
        arv=arv,
        repair_cost=repair_cost,
        assignment_fee=assignment_fee,
        arv_multiplier=arv_multiplier,
        mao=max(0, mao),
        total_buyer_price=max(0, total_buyer_price),
        buyer_profit_potential=buyer_profit_potential,
        buyer_roi_percent=round(buyer_roi_percent, 1),
        deal_spread=deal_spread,
        verdict=verdict,
        notes=notes,
    )


def format_analysis(analysis: DealAnalysis, seller_asking: float = 0) -> str:
    """Format a deal analysis for display."""
    lines: list[str] = []
    lines.append("=" * 55)
    lines.append("        WHOLESALE DEAL ANALYSIS")
    lines.append("=" * 55)
    lines.append("")
    lines.append("INPUTS:")
    lines.append(f"  After Repair Value (ARV):  ${analysis.arv:>12,.0f}")
    lines.append(f"  Estimated Repair Costs:    ${analysis.repair_cost:>12,.0f}")
    lines.append(f"  Your Assignment Fee:       ${analysis.assignment_fee:>12,.0f}")
    lines.append(f"  ARV Multiplier:            {analysis.arv_multiplier:>12.0%}")
    if seller_asking > 0:
        lines.append(f"  Seller Asking Price:       ${seller_asking:>12,.0f}")
    lines.append("")
    lines.append("-" * 55)
    lines.append("")
    lines.append("CALCULATED:")
    lines.append(f"  Max Offer to Seller (MAO): ${analysis.mao:>12,.0f}")
    lines.append(f"  Total Buyer Pays:          ${analysis.total_buyer_price:>12,.0f}")
    lines.append(f"  Buyer's Profit Potential:  ${analysis.buyer_profit_potential:>12,.0f}")
    lines.append(f"  Buyer's ROI:               {analysis.buyer_roi_percent:>11.1f}%")
    lines.append(f"  Deal Spread:               ${analysis.deal_spread:>12,.0f}")
    lines.append("")
    lines.append("-" * 55)
    lines.append("")
    lines.append(f"  VERDICT: {analysis.verdict}")
    lines.append("")
    for note in analysis.notes:
        lines.append(f"  > {note}")
    lines.append("")
    lines.append("=" * 55)
    lines.append("")
    lines.append("DEAL BREAKDOWN:")
    lines.append(f"  Seller receives:     ${analysis.mao:>10,.0f}")
    lines.append(f"  You earn:            ${analysis.assignment_fee:>10,.0f}")
    lines.append(f"  Buyer pays total:    ${analysis.total_buyer_price:>10,.0f}")
    lines.append(f"  Buyer spends rehab:  ${analysis.repair_cost:>10,.0f}")
    lines.append(f"  Property worth (ARV):${analysis.arv:>10,.0f}")
    lines.append(f"  Buyer gross profit:  ${analysis.buyer_profit_potential:>10,.0f}")
    lines.append("=" * 55)

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a wholesale deal using the 70%% Rule")
    parser.add_argument("--arv", type=float, required=True, help="After Repair Value")
    parser.add_argument("--repair-cost", type=float, required=True, help="Estimated repair costs")
    parser.add_argument("--assignment-fee", type=float, default=0, help="Your desired assignment fee")
    parser.add_argument("--seller-asking", type=float, default=0, help="Seller's asking price")
    parser.add_argument("--multiplier", type=float, default=0, help="ARV multiplier (default: 0.70)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    analysis = analyze_deal(
        arv=args.arv,
        repair_cost=args.repair_cost,
        assignment_fee=args.assignment_fee,
        seller_asking_price=args.seller_asking,
        arv_multiplier=args.multiplier,
    )

    if args.json:
        print(json.dumps(asdict(analysis), indent=2))
    else:
        print(format_analysis(analysis, args.seller_asking))


if __name__ == "__main__":
    main()
