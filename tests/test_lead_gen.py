"""Tests for lead generation modules (scoring and filtering)."""

import unittest

from src.lead_gen.scorer import score_lead, classify_lead
from src.lead_gen.filters import (
    filter_pre_foreclosure,
    filter_tax_delinquent,
    filter_vacant,
    filter_absentee,
    filter_high_equity,
    filter_long_ownership,
)


class TestLeadScorer(unittest.TestCase):
    """Test suite for lead scoring algorithm."""

    def test_hot_lead_multiple_signals(self) -> None:
        """Lead with multiple distress signals should score high."""
        lead = {
            "is_pre_foreclosure": "true",
            "is_tax_delinquent": "true",
            "is_vacant": "true",
            "is_probate": "false",
            "is_absentee": "false",
            "equity_estimate": "200000",
            "market_value": "300000",
            "years_owned": "15",
        }
        score = score_lead(lead)
        self.assertGreaterEqual(score, 70)
        self.assertEqual(classify_lead(score), "HOT")

    def test_cold_lead_no_signals(self) -> None:
        """Lead with no distress signals should score low."""
        lead = {
            "is_pre_foreclosure": "false",
            "is_tax_delinquent": "false",
            "is_vacant": "false",
            "is_probate": "false",
            "is_absentee": "false",
            "equity_estimate": "50000",
            "market_value": "300000",
            "years_owned": "3",
        }
        score = score_lead(lead)
        self.assertLess(score, 40)
        self.assertEqual(classify_lead(score), "COLD")

    def test_warm_lead_some_signals(self) -> None:
        """Lead with some distress signals should be warm."""
        lead = {
            "is_pre_foreclosure": "false",
            "is_tax_delinquent": "true",
            "is_vacant": "false",
            "is_probate": "false",
            "is_absentee": "true",
            "equity_estimate": "200000",
            "market_value": "300000",
            "years_owned": "12",
        }
        score = score_lead(lead)
        self.assertGreaterEqual(score, 40)

    def test_pre_foreclosure_weight(self) -> None:
        """Pre-foreclosure alone should give significant score."""
        lead = {
            "is_pre_foreclosure": "true",
            "is_tax_delinquent": "false",
            "is_vacant": "false",
            "equity_estimate": "0",
            "market_value": "0",
            "years_owned": "0",
        }
        score = score_lead(lead)
        self.assertEqual(score, 25)  # Default pre_foreclosure weight

    def test_score_capped_at_100(self) -> None:
        """Score should never exceed 100."""
        lead = {
            "is_pre_foreclosure": "true",
            "is_tax_delinquent": "true",
            "is_vacant": "true",
            "is_probate": "true",
            "is_absentee": "true",
            "equity_estimate": "500000",
            "market_value": "600000",
            "years_owned": "20",
            "has_code_violations": "true",
        }
        score = score_lead(lead)
        self.assertLessEqual(score, 100)

    def test_empty_lead(self) -> None:
        """Empty lead should score 0."""
        score = score_lead({})
        self.assertEqual(score, 0)

    def test_classify_hot(self) -> None:
        self.assertEqual(classify_lead(70), "HOT")
        self.assertEqual(classify_lead(100), "HOT")

    def test_classify_warm(self) -> None:
        self.assertEqual(classify_lead(40), "WARM")
        self.assertEqual(classify_lead(69), "WARM")

    def test_classify_cold(self) -> None:
        self.assertEqual(classify_lead(0), "COLD")
        self.assertEqual(classify_lead(39), "COLD")


class TestLeadFilters(unittest.TestCase):
    """Test suite for lead filtering functions."""

    def test_filter_pre_foreclosure(self) -> None:
        self.assertTrue(filter_pre_foreclosure({"is_pre_foreclosure": "true"}))
        self.assertTrue(filter_pre_foreclosure({"is_pre_foreclosure": "Yes"}))
        self.assertFalse(filter_pre_foreclosure({"is_pre_foreclosure": "false"}))
        self.assertFalse(filter_pre_foreclosure({"is_pre_foreclosure": ""}))

    def test_filter_tax_delinquent(self) -> None:
        self.assertTrue(filter_tax_delinquent({"is_tax_delinquent": "true"}))
        self.assertTrue(filter_tax_delinquent({"tax_status": "delinquent"}))
        self.assertFalse(filter_tax_delinquent({"is_tax_delinquent": "false", "tax_status": "current"}))

    def test_filter_vacant(self) -> None:
        self.assertTrue(filter_vacant({"is_vacant": "true"}))
        self.assertFalse(filter_vacant({"is_vacant": "false"}))

    def test_filter_absentee_flag(self) -> None:
        self.assertTrue(filter_absentee({"is_absentee": "true"}))

    def test_filter_absentee_address_mismatch(self) -> None:
        """Absentee detected by mailing address differing from property address."""
        lead = {
            "is_absentee": "false",
            "address": "123 Main St",
            "owner_mailing_address": "456 Other Ave",
        }
        self.assertTrue(filter_absentee(lead))

    def test_filter_absentee_same_address(self) -> None:
        lead = {
            "is_absentee": "false",
            "address": "123 Main St",
            "owner_mailing_address": "123 main st",
        }
        self.assertFalse(filter_absentee(lead))

    def test_filter_high_equity(self) -> None:
        self.assertTrue(filter_high_equity({"equity_estimate": "200000", "market_value": "300000"}))
        self.assertFalse(filter_high_equity({"equity_estimate": "50000", "market_value": "300000"}))
        self.assertFalse(filter_high_equity({"equity_estimate": "0", "market_value": "0"}))

    def test_filter_long_ownership(self) -> None:
        self.assertTrue(filter_long_ownership({"years_owned": "15"}))
        self.assertFalse(filter_long_ownership({"years_owned": "5"}))
        self.assertFalse(filter_long_ownership({"years_owned": ""}))


if __name__ == "__main__":
    unittest.main()
