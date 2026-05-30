"""
County Assessor Records Scraper

Scrapes public county assessor/recorder websites for property ownership data.
Uses headless Selenium + ChromeDriver for JavaScript-rendered pages.

Usage:
    python -m src.lead_gen.scraper --county "Los Angeles" --output data/raw_leads.csv
"""

import argparse
import csv
import logging
import os
import random
import time
from dataclasses import dataclass, field, asdict
from pathlib import Path

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# County assessor URL registry — add more counties as needed
# ---------------------------------------------------------------------------
COUNTY_ASSESSOR_URLS: dict[str, dict[str, str]] = {
    "Los Angeles": {
        "assessor": "https://portal.assessor.lacounty.gov/",
        "recorder": "https://www.lavote.gov/home/records",
        "tax_collector": "https://ttc.lacounty.gov/",
    },
    "San Diego": {
        "assessor": "https://arcc-detail.sdcounty.ca.gov/",
        "recorder": "https://arcc.sdcounty.ca.gov/",
    },
    "Orange": {
        "assessor": "https://www.ocgov.com/government/assessor",
        "recorder": "https://cr.ocgov.com/recorderworks/",
    },
    "Riverside": {
        "assessor": "https://www.asrclkrec.com/",
    },
    "San Bernardino": {
        "assessor": "https://www.sbcounty.gov/assessor/",
    },
    "Sacramento": {
        "assessor": "https://www.assessor.saccounty.gov/",
    },
    "Alameda": {
        "assessor": "https://www.acgov.org/assessor/",
    },
    "Santa Clara": {
        "assessor": "https://www.sccassessor.org/",
    },
}


@dataclass
class PropertyLead:
    """Represents a single property lead scraped from county records."""

    apn: str = ""
    address: str = ""
    city: str = ""
    county: str = ""
    state: str = "CA"
    zip_code: str = ""
    owner_name: str = ""
    owner_mailing_address: str = ""
    assessed_value: float = 0.0
    market_value: float = 0.0
    tax_status: str = ""  # current, delinquent, default
    tax_amount_due: float = 0.0
    property_type: str = ""  # SFR, multi-family, commercial, vacant land
    year_built: int = 0
    square_footage: int = 0
    lot_size: str = ""
    bedrooms: int = 0
    bathrooms: float = 0.0
    last_sale_date: str = ""
    last_sale_price: float = 0.0
    is_absentee: bool = False
    is_vacant: bool = False
    is_pre_foreclosure: bool = False
    is_tax_delinquent: bool = False
    is_probate: bool = False
    has_code_violations: bool = False
    equity_estimate: float = 0.0
    mortgage_balance: float = 0.0
    years_owned: int = 0
    data_source: str = ""
    scraped_date: str = ""
    notes: str = ""
    tags: list[str] = field(default_factory=list)


def create_headless_driver() -> webdriver.Chrome:
    """Create a headless Chrome WebDriver instance."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    user_agent = os.getenv(
        "SCRAPER_USER_AGENT",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    )
    options.add_argument(f"--user-agent={user_agent}")

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def random_delay() -> None:
    """Sleep for a random interval to avoid rate limiting."""
    min_delay = float(os.getenv("SCRAPER_DELAY_MIN", "2"))
    max_delay = float(os.getenv("SCRAPER_DELAY_MAX", "5"))
    time.sleep(random.uniform(min_delay, max_delay))


def scrape_la_county_assessor(
    driver: webdriver.Chrome,
    search_area: str = "",
    max_results: int = 100,
) -> list[PropertyLead]:
    """
    Scrape the Los Angeles County Assessor portal for property records.

    This is a template implementation — each county's website has a different
    structure, so the selectors and flow must be customized per county.
    """
    leads: list[PropertyLead] = []
    base_url = COUNTY_ASSESSOR_URLS["Los Angeles"]["assessor"]

    logger.info("Navigating to LA County Assessor: %s", base_url)
    driver.get(base_url)
    random_delay()

    try:
        wait = WebDriverWait(driver, 15)

        # Look for a search input — this varies by county website
        search_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
        )

        if search_area:
            search_input.clear()
            search_input.send_keys(search_area)
            logger.info("Searching for area: %s", search_area)

            # Try to find and click a search button
            search_buttons = driver.find_elements(
                By.CSS_SELECTOR, "button[type='submit'], input[type='submit']"
            )
            if search_buttons:
                search_buttons[0].click()
                random_delay()

        # Parse results — this is highly county-specific
        # The actual selectors depend on the county's website structure
        result_rows = driver.find_elements(By.CSS_SELECTOR, "tr, .result-row, .property-record")

        for row in result_rows[:max_results]:
            try:
                cells = row.find_elements(By.CSS_SELECTOR, "td, .cell, span")
                if len(cells) >= 3:
                    lead = PropertyLead(
                        county="Los Angeles",
                        data_source="LA County Assessor",
                        scraped_date=time.strftime("%Y-%m-%d"),
                    )
                    # Map cells to fields based on the actual website layout
                    # This needs to be customized per county
                    if cells[0].text.strip():
                        lead.apn = cells[0].text.strip()
                    if len(cells) > 1 and cells[1].text.strip():
                        lead.address = cells[1].text.strip()
                    if len(cells) > 2 and cells[2].text.strip():
                        lead.owner_name = cells[2].text.strip()
                    leads.append(lead)
            except Exception:
                continue

    except Exception as exc:
        logger.warning("Could not parse assessor page: %s", exc)

    logger.info("Scraped %d leads from LA County Assessor", len(leads))
    return leads


def scrape_county(
    county: str,
    search_area: str = "",
    max_results: int = 100,
) -> list[PropertyLead]:
    """
    Scrape property records for a given California county.

    Each county has a different website layout, so this dispatches
    to county-specific scraper functions.
    """
    if county not in COUNTY_ASSESSOR_URLS:
        available = ", ".join(sorted(COUNTY_ASSESSOR_URLS.keys()))
        raise ValueError(
            f"County '{county}' not configured. Available counties: {available}"
        )

    driver = create_headless_driver()
    try:
        # Dispatch to county-specific scraper
        scraper_map: dict[str, object] = {
            "Los Angeles": scrape_la_county_assessor,
        }

        scraper_fn = scraper_map.get(county)
        if scraper_fn is None:
            logger.warning(
                "No custom scraper for %s county. Using generic approach.", county
            )
            return scrape_generic_assessor(driver, county, search_area, max_results)

        return scraper_fn(driver, search_area, max_results)
    finally:
        driver.quit()


def scrape_generic_assessor(
    driver: webdriver.Chrome,
    county: str,
    search_area: str = "",
    max_results: int = 100,
) -> list[PropertyLead]:
    """
    Generic assessor scraper — attempts to navigate and extract data from
    any county assessor website. Results vary by county.
    """
    leads: list[PropertyLead] = []
    urls = COUNTY_ASSESSOR_URLS.get(county, {})
    assessor_url = urls.get("assessor", "")

    if not assessor_url:
        logger.error("No assessor URL configured for %s county", county)
        return leads

    logger.info("Navigating to %s County Assessor: %s", county, assessor_url)
    driver.get(assessor_url)
    random_delay()

    # Generic extraction — look for table data
    try:
        tables = driver.find_elements(By.TAG_NAME, "table")
        for table in tables:
            rows = table.find_elements(By.TAG_NAME, "tr")
            for row in rows[:max_results]:
                cells = row.find_elements(By.TAG_NAME, "td")
                if len(cells) >= 2:
                    lead = PropertyLead(
                        county=county,
                        data_source=f"{county} County Assessor",
                        scraped_date=time.strftime("%Y-%m-%d"),
                    )
                    if cells[0].text.strip():
                        lead.apn = cells[0].text.strip()
                    if len(cells) > 1:
                        lead.address = cells[1].text.strip()
                    leads.append(lead)
    except Exception as exc:
        logger.warning("Generic scraper failed for %s: %s", county, exc)

    logger.info("Scraped %d leads from %s County (generic)", len(leads), county)
    return leads


def export_leads_to_csv(leads: list[PropertyLead], output_path: str) -> None:
    """Export a list of PropertyLead objects to a CSV file."""
    if not leads:
        logger.warning("No leads to export.")
        return

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        f.name for f in PropertyLead.__dataclass_fields__.values() if f.name != "tags"
    ]
    fieldnames.append("tags")

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for lead in leads:
            row = asdict(lead)
            row["tags"] = ";".join(row["tags"])
            writer.writerow(row)

    logger.info("Exported %d leads to %s", len(leads), output_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape county assessor records for property leads")
    parser.add_argument("--county", required=True, help="California county name (e.g., 'Los Angeles')")
    parser.add_argument("--area", default="", help="Search area / neighborhood / zip code")
    parser.add_argument("--max-results", type=int, default=100, help="Maximum number of results")
    parser.add_argument("--output", default="data/raw_leads.csv", help="Output CSV file path")
    args = parser.parse_args()

    logger.info("Starting scraper for %s County, CA", args.county)
    leads = scrape_county(args.county, args.area, args.max_results)
    export_leads_to_csv(leads, args.output)
    logger.info("Done. %d leads saved to %s", len(leads), args.output)


if __name__ == "__main__":
    main()
