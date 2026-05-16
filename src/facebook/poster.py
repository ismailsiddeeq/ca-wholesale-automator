"""
Facebook Group Poster

Automates posting wholesale deal summaries to private Facebook investor groups.
Uses headless Selenium to interact with Facebook (no official API for group posts).

IMPORTANT:
- Only post to PRIVATE investor groups where this is allowed by group rules
- You are posting about your CONTRACT/EQUITABLE INTEREST, not the property itself
- Respect group posting frequency limits
- Facebook may rate-limit or flag automated posting — use with caution

Usage:
    python -m src.facebook.poster --deal data/deals/sample_deal.json \
        --groups config/facebook_groups.json --dry-run
"""

import argparse
import json
import logging
import os
import time

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def generate_deal_post(deal: dict) -> str:
    """
    Generate a compliant Facebook post from deal data.

    COMPLIANCE NOTE: This posts about your contract assignment / equitable
    interest — NOT about the property being "for sale." This distinction
    is critical for unlicensed wholesalers in California.
    """
    city = deal.get("city", "California")
    county = deal.get("county", "")
    property_type = deal.get("property_type", "property")
    contract_price = deal.get("contract_price", 0)
    arv = deal.get("arv", 0)
    repair_estimate = deal.get("repair_estimate", 0)
    assignment_fee = deal.get("assignment_fee", 0)
    total_buyer_price = deal.get("total_buyer_price", contract_price + assignment_fee)
    bedrooms = deal.get("bedrooms", "")
    bathrooms = deal.get("bathrooms", "")
    sqft = deal.get("sqft", "")
    closing_days = deal.get("closing_days", 14)
    neighborhood = deal.get("neighborhood", "")

    # Build the post — note: we describe the CONTRACT, not the property
    lines: list[str] = []
    lines.append(f"CONTRACT ASSIGNMENT AVAILABLE — {city}, CA")
    if county:
        lines.append(f"({county} County)")
    lines.append("")
    lines.append(
        f"I have an assignable purchase contract on a {property_type} "
        f"in {neighborhood + ', ' if neighborhood else ''}{city}."
    )
    lines.append("")
    lines.append("Key numbers:")
    lines.append(f"  Contract price: ${contract_price:,.0f}")
    lines.append(f"  ARV: ${arv:,.0f}")
    if repair_estimate:
        lines.append(f"  Est. repairs: ${repair_estimate:,.0f}")
    lines.append(f"  Assignment fee: ${assignment_fee:,.0f}")
    lines.append(f"  Total to buyer: ${total_buyer_price:,.0f}")

    if bedrooms or bathrooms or sqft:
        details = []
        if bedrooms:
            details.append(f"{bedrooms}bd")
        if bathrooms:
            details.append(f"{bathrooms}ba")
        if sqft:
            details.append(f"{sqft} sqft")
        lines.append(f"  Property details: {' / '.join(details)}")

    lines.append("")
    lines.append(
        f"Looking for a qualified cash buyer to take assignment of this contract. "
        f"Can close in {closing_days} days."
    )
    lines.append("")
    lines.append("Proof of funds required. DM me for full details.")
    lines.append("")
    lines.append("#WholesaleDeals #CaliforniaRealEstate #CashBuyers #ContractAssignment")
    if city:
        hashtag = city.replace(" ", "")
        lines.append(f"#{hashtag}RealEstate #{hashtag}Investors")

    return "\n".join(lines)


def post_to_facebook_group(
    group_url: str,
    post_content: str,
    dry_run: bool = False,
) -> bool:
    """
    Post content to a Facebook group using headless Selenium.

    This requires being logged into Facebook. The session must have
    valid cookies/credentials. Consider using browser cookie export
    or manual login first.

    Args:
        group_url: URL of the Facebook group.
        post_content: The text content to post.
        dry_run: If True, don't actually post.

    Returns:
        True if posted successfully, False otherwise.
    """
    if dry_run:
        logger.info("[DRY RUN] Would post to %s:\n%s\n---", group_url, post_content)
        return True

    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.common.by import By

        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import WebDriverWait
        from webdriver_manager.chrome import ChromeDriverManager

        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        # Use existing browser profile if available (for Facebook login session)
        profile_dir = os.getenv("CHROME_PROFILE_DIR", "")
        if profile_dir:
            options.add_argument(f"--user-data-dir={profile_dir}")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        try:
            logger.info("Navigating to Facebook group: %s", group_url)
            driver.get(group_url)
            time.sleep(5)

            # Check if logged in
            if "login" in driver.current_url.lower():
                logger.error(
                    "Not logged into Facebook. Please log in manually first "
                    "or provide a Chrome profile with an active session."
                )
                return False

            # Find the post creation area
            wait = WebDriverWait(driver, 15)

            # Facebook's DOM changes frequently — these selectors may need updating
            # Try to find the "Write something..." or "What's on your mind?" area
            post_box_selectors = [
                "[aria-label='Write something...']",
                "[aria-label=\"What's on your mind?\"]",
                "[role='textbox']",
                "div[contenteditable='true']",
            ]

            post_box = None
            for selector in post_box_selectors:
                try:
                    post_box = wait.until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    break
                except Exception:
                    continue

            if not post_box:
                logger.error("Could not find the post creation area on the group page.")
                return False

            # Click to activate the post box
            post_box.click()
            time.sleep(2)

            # Type the post content
            post_box.send_keys(post_content)
            time.sleep(2)

            # Find and click the Post button
            post_buttons = driver.find_elements(
                By.XPATH, "//div[@aria-label='Post']|//button[text()='Post']|//span[text()='Post']"
            )
            if post_buttons:
                post_buttons[0].click()
                time.sleep(5)
                logger.info("Successfully posted to %s", group_url)
                return True
            else:
                logger.error("Could not find the Post button.")
                return False

        finally:
            driver.quit()

    except ImportError:
        logger.error("Selenium is required for Facebook posting. pip install selenium")
        return False
    except Exception as exc:
        logger.error("Failed to post to Facebook group: %s", exc)
        return False


def run_poster(
    deal_path: str,
    groups_path: str,
    dry_run: bool = False,
    delay_between_posts: int = 300,  # 5 minutes between group posts
) -> dict[str, int]:
    """
    Post a deal summary to multiple Facebook groups.

    Args:
        deal_path: Path to deal JSON file.
        groups_path: Path to groups JSON file (list of group URLs).
        dry_run: If True, preview without posting.
        delay_between_posts: Seconds between posts to different groups.

    Returns:
        Stats dict.
    """
    with open(deal_path, "r", encoding="utf-8") as f:
        deal = json.load(f)

    with open(groups_path, "r", encoding="utf-8") as f:
        groups = json.load(f)

    post_content = generate_deal_post(deal)
    stats = {"posted": 0, "failed": 0, "skipped": 0}

    logger.info("Generated deal post:\n%s\n", post_content)

    for group in groups:
        group_url = group if isinstance(group, str) else group.get("url", "")
        group_name = group if isinstance(group, str) else group.get("name", group_url)

        if not group_url:
            stats["skipped"] += 1
            continue

        logger.info("Posting to: %s", group_name)

        if post_to_facebook_group(group_url, post_content, dry_run):
            stats["posted"] += 1
        else:
            stats["failed"] += 1

        if not dry_run and stats["posted"] < len(groups):
            logger.info("Waiting %d seconds before next post...", delay_between_posts)
            time.sleep(delay_between_posts)

    logger.info("Posting complete: %s", stats)
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Post deal summaries to Facebook investor groups")
    parser.add_argument("--deal", required=True, help="Path to deal JSON file")
    parser.add_argument("--groups", required=True, help="Path to groups JSON file")
    parser.add_argument("--dry-run", action="store_true", help="Preview without posting")
    parser.add_argument("--delay", type=int, default=300, help="Seconds between posts")
    args = parser.parse_args()

    run_poster(args.deal, args.groups, args.dry_run, args.delay)


if __name__ == "__main__":
    main()
