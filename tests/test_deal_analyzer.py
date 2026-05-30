"""Tests for the deal analyzer / 70% rule calculator."""

import os
import unittest

# Override env vars before importing the module
os.environ.setdefault("DEFAULT_ASSIGNMENT_FEE", "10000")
os.environ.setdefault("DEFAULT_ARV_MULTIPLIER", "0.70")

from src.utils.deal_analyzer import analyze_deal, format_analysis


class TestDealAnalyzer(unittest.TestCase):
    """Test suite for the 70% rule deal analyzer."""

    def test_basic_deal(self) -> None:
        """Standard deal: ARV 400k, 50k repairs, 15k fee."""
        result = analyze_deal(arv=400_000, repair_cost=50_000, assignment_fee=15_000)
        # MAO = (400000 * 0.70) - 50000 - 15000 = 280000 - 50000 - 15000 = 215000
        self.assertEqual(result.mao, 215_000)
        self.assertEqual(result.assignment_fee, 15_000)
        self.assertEqual(result.total_buyer_price, 230_000)
        # Buyer profit = 400000 - 230000 - 50000 = 120000
        self.assertEqual(result.buyer_profit_potential, 120_000)

    def test_deal_with_seller_asking_below_mao(self) -> None:
        """Seller asking below MAO → MAKE OFFER."""
        result = analyze_deal(
            arv=300_000, repair_cost=30_000, assignment_fee=10_000,
            seller_asking_price=150_000,
        )
        # MAO = (300000 * 0.70) - 30000 - 10000 = 210000 - 30000 - 10000 = 170000
        self.assertEqual(result.mao, 170_000)
        self.assertEqual(result.verdict, "MAKE OFFER")

    def test_deal_with_seller_asking_above_mao(self) -> None:
        """Seller asking well above MAO → PASS."""
        result = analyze_deal(
            arv=300_000, repair_cost=30_000, assignment_fee=10_000,
            seller_asking_price=250_000,
        )
        self.assertEqual(result.verdict, "PASS")

    def test_deal_with_seller_slightly_above_mao(self) -> None:
        """Seller asking slightly above MAO → NEGOTIATE."""
        result = analyze_deal(
            arv=300_000, repair_cost=30_000, assignment_fee=10_000,
            seller_asking_price=175_000,
        )
        # MAO = 170000, asking 175000 = ~3% over → NEGOTIATE
        self.assertEqual(result.verdict, "NEGOTIATE")

    def test_negative_mao(self) -> None:
        """Repairs exceed 70% of ARV → PASS with MAO clamped to 0."""
        result = analyze_deal(arv=100_000, repair_cost=80_000, assignment_fee=10_000)
        # MAO = (100000 * 0.70) - 80000 - 10000 = 70000 - 80000 - 10000 = -20000
        self.assertEqual(result.mao, 0)
        self.assertEqual(result.verdict, "PASS")

    def test_custom_multiplier(self) -> None:
        """Using 65% multiplier instead of 70%."""
        result = analyze_deal(
            arv=400_000, repair_cost=50_000, assignment_fee=15_000,
            arv_multiplier=0.65,
        )
        # MAO = (400000 * 0.65) - 50000 - 15000 = 260000 - 65000 = 195000
        self.assertEqual(result.mao, 195_000)
        self.assertEqual(result.arv_multiplier, 0.65)

    def test_zero_repair_cost(self) -> None:
        """Turn-key property with no repairs needed."""
        result = analyze_deal(arv=300_000, repair_cost=0, assignment_fee=10_000)
        # MAO = (300000 * 0.70) - 0 - 10000 = 210000 - 10000 = 200000
        self.assertEqual(result.mao, 200_000)
        self.assertEqual(result.total_buyer_price, 210_000)

    def test_no_seller_asking_price(self) -> None:
        """No seller price → ANALYZE verdict."""
        result = analyze_deal(arv=400_000, repair_cost=50_000, assignment_fee=15_000)
        self.assertEqual(result.verdict, "ANALYZE")

    def test_format_analysis_runs(self) -> None:
        """Ensure format_analysis produces output without errors."""
        result = analyze_deal(arv=400_000, repair_cost=50_000, assignment_fee=15_000)
        output = format_analysis(result)
        self.assertIn("WHOLESALE DEAL ANALYSIS", output)
        self.assertIn("ANALYZE", output)
        self.assertIn("215,000", output)

    def test_buyer_roi_calculation(self) -> None:
        """Verify buyer ROI percentage calculation."""
        result = analyze_deal(arv=400_000, repair_cost=50_000, assignment_fee=15_000)
        # Buyer invests: 230000 + 50000 = 280000
        # Buyer profit: 120000
        # ROI: 120000 / 280000 * 100 = 42.9%
        self.assertAlmostEqual(result.buyer_roi_percent, 42.9, places=1)


if __name__ == "__main__":
    unittest.main()
