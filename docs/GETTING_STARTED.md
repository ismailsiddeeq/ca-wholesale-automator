# Getting Started — CA Wholesale Automator

## Prerequisites

- **Python 3.10+** installed
- **Google Chrome** installed (for Selenium scrapers)
- **ChromeDriver** matching your Chrome version
- A Gmail or SMTP-capable email account (for outreach)
- (Optional) API keys for enhanced features:
  - **OpenAI** — AI-powered personalized outreach
  - **Twilio** — SMS outreach
  - **Airtable** — CRM lead tracking
  - **Make.com** — Workflow orchestration
  - **SendGrid** — High-volume email

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ismailsiddeeq/ca-wholesale-automator.git
cd ca-wholesale-automator
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# Required
TARGET_COUNTY=Los Angeles
TARGET_STATE=CA

# Email (pick one)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Optional — API Keys
OPENAI_API_KEY=sk-...
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
TWILIO_PHONE_NUMBER=+1...
AIRTABLE_API_KEY=pat...
AIRTABLE_BASE_ID=app...
MAKE_WEBHOOK_URL=https://hook.us1.make.com/...
```

### 5. Install ChromeDriver

ChromeDriver is required for the headless Selenium scrapers:

```bash
# Check your Chrome version
google-chrome --version

# Install matching ChromeDriver
# Option 1: Use webdriver-manager (recommended — handles this automatically)
pip install webdriver-manager

# Option 2: Manual install
# Download from https://chromedriver.chromium.org/downloads
# Place in your PATH
```

The scrapers use `webdriver-manager` by default to auto-manage ChromeDriver.

## Quick Start Guide

### Step 1: Generate Leads

```bash
# Scrape county assessor records for distressed properties
python -m src.lead_gen.scraper --county "Los Angeles" --output data/raw_leads.csv

# Apply filters for motivated sellers
python -m src.lead_gen.filters --input data/raw_leads.csv --output data/filtered_leads.csv \
    --filters pre_foreclosure,tax_delinquent,vacant,absentee

# Score and rank leads
python -m src.lead_gen.scorer --input data/filtered_leads.csv --output data/scored_leads.csv
```

### Step 2: Set Up Your Buyer List

Create a `data/buyers.csv` file with your investor contacts:

```csv
name,email,phone,company,preferred_areas,min_price,max_price,property_types,proof_of_funds,reliability_score
John Smith,john@investor.com,+15551234567,Smith Investments,"Los Angeles,Long Beach",100000,500000,"SFR,Multi-family",yes,8
Jane Doe,jane@cashinvestor.com,+15559876543,JD Capital,"Orange County,Riverside",200000,800000,"SFR",yes,9
```

### Step 3: Run Outreach Campaign

```bash
# Generate personalized outreach for top leads
python -m src.outreach.campaign \
    --leads data/scored_leads.csv \
    --template templates/email_initial.txt \
    --min-score 70 \
    --channel email
```

### Step 4: Analyze a Deal

```bash
# Use the deal analyzer for any potential property
python -m src.utils.deal_analyzer \
    --arv 400000 \
    --repair-cost 50000 \
    --assignment-fee 15000
```

### Step 5: Match Deal to Buyers

```bash
# Find best matching buyers for a deal
python -m src.investor_mgmt.matcher \
    --deal data/deals/sample_deal.json \
    --buyers data/buyers.csv
```

### Step 6: Post to Facebook Groups

```bash
# Generate and post deal summaries to investor groups
python -m src.facebook.poster \
    --deal data/deals/sample_deal.json \
    --groups config/facebook_groups.json \
    --dry-run  # Remove --dry-run to actually post
```

## Directory Structure for Your Data

Create these directories to store your working data:

```bash
mkdir -p data/raw_leads data/deals config
```

```
data/
├── raw_leads/         # Raw scraped data
├── filtered_leads.csv # Filtered leads
├── scored_leads.csv   # Scored and ranked leads
├── buyers.csv         # Your investor/buyer list
└── deals/             # Individual deal files
config/
├── facebook_groups.json  # Facebook group URLs and settings
└── counties.json         # Target county configurations
```

## Recommended Workflow

1. **Week 1:** Set up the tools, configure your target counties, start scraping leads
2. **Week 1–2:** Build your buyer list (attend REIA meetings, join Facebook groups)
3. **Week 2:** Begin outreach to top-scored leads
4. **Week 3+:** Refine your process, close your first deal
5. **Ongoing:** Scale up volume, add more counties, grow buyer list

## Troubleshooting

### ChromeDriver Version Mismatch
```
selenium.common.exceptions.SessionNotCreatedException: Message: session not created: This version of ChromeDriver only supports Chrome version X
```
**Fix:** Update ChromeDriver to match your Chrome version, or let `webdriver-manager` handle it automatically.

### SMTP Authentication Error
```
smtplib.SMTPAuthenticationError: (535, b'5.7.8 Username and Password not accepted')
```
**Fix:** For Gmail, enable 2FA and create an App Password at https://myaccount.google.com/apppasswords

### Rate Limiting
If you're getting blocked by county websites:
- Reduce scraping frequency
- Add longer delays between requests
- Use rotating user agents
- Consider using a proxy service
