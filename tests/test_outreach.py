"""Tests for outreach module."""

import unittest
from unittest.mock import patch

from jinja2 import Template

from src.outreach.campaign import personalize_message


class TestOutreachCampaign(unittest.TestCase):
    """Test suite for outreach campaign functionality."""

    def test_personalize_message_basic(self) -> None:
        """Test basic template personalization."""
        template = Template("Hi {{ owner_name }}, I'm interested in {{ address }}.")
        lead = {"owner_name": "John Smith", "address": "123 Main St"}

        with patch.dict("os.environ", {"YOUR_NAME": "Test Investor"}):
            result = personalize_message(template, lead)

        self.assertIn("John Smith", result)
        self.assertIn("123 Main St", result)

    def test_personalize_message_missing_fields(self) -> None:
        """Template should use defaults for missing fields."""
        template = Template("Hi {{ owner_name }}, your {{ property_type }} at {{ address }}.")
        lead = {}  # Empty lead

        with patch.dict("os.environ", {"YOUR_NAME": "Test"}):
            result = personalize_message(template, lead)

        self.assertIn("Property Owner", result)  # Default owner name
        self.assertIn("your property", result)  # Default address

    def test_personalize_message_with_all_fields(self) -> None:
        """Test with all fields populated."""
        template = Template(
            "{{ owner_name }} at {{ address }}, {{ city }} ({{ county }}). "
            "Contact {{ your_name }} at {{ your_phone }}."
        )
        lead = {
            "owner_name": "Jane Doe",
            "address": "456 Oak Ave",
            "city": "Los Angeles",
            "county": "Los Angeles",
        }

        with patch.dict("os.environ", {
            "YOUR_NAME": "Investor Bob",
            "YOUR_PHONE": "555-1234",
        }):
            result = personalize_message(template, lead)

        self.assertIn("Jane Doe", result)
        self.assertIn("456 Oak Ave", result)
        self.assertIn("Los Angeles", result)
        self.assertIn("Investor Bob", result)
        self.assertIn("555-1234", result)


if __name__ == "__main__":
    unittest.main()
