# Automation Game Plan — California Real Estate Wholesaling

This document outlines the full automation strategy for generating leads, conducting outreach, managing investors, and closing wholesale deals in California.

---

## Revenue Model

```
Lead Generation → Outreach → Contract Signed → Assign to Buyer → Collect Assignment Fee
                                                                   ($5,000–$20,000/deal)
```

**Target:** 2–4 deals/month = $10,000–$80,000/month

---

## Phase 1: Lead Generation Pipeline (Weeks 1–2)

### Goal: Build a consistent pipeline of motivated seller leads

#### Automated Data Sources

| Source | Data Type | Automation Method |
|---|---|---|
| County Assessor websites | Property ownership, tax status, assessed values | Headless Selenium scraper (`src/lead_gen/scraper.py`) |
| Public foreclosure filings | NOD (Notice of Default), NTS (Notice of Trustee Sale) | Court records scraper |
| Probate court records | Inherited/estate properties | Court records scraper |
| USPS vacancy data | Vacant/abandoned properties | API integration |
| Code violation databases | Properties with city/county violations | Municipal website scraper |
| Expired MLS listings | Properties that failed to sell | Data feed from investor tools |

#### Lead Scoring Algorithm

Each lead is scored 0–100 based on weighted factors:

| Factor | Weight | Signal |
|---|---|---|
| Pre-foreclosure status | 25 | High motivation — losing the property |
| Tax delinquency | 20 | Can't/won't pay — wants out |
| Vacancy/abandonment | 15 | Not using the property |
| Absentee owner | 10 | Out of area — less attached |
| Probate/inherited | 15 | Heirs often want quick cash |
| High equity | 10 | More room to negotiate below market |
| Long ownership (10+ years) | 5 | Possible tired landlord / elderly |

Leads scoring **70+** are "hot" and get priority outreach. Leads **40–69** get standard drip campaigns. Below **40** are stored for future follow-up.

#### Automation Flow

```
[Cron Job: Daily/Weekly]
    → scraper.py fetches new records from county websites
    → filters.py applies distressed property filters
    → scorer.py scores and ranks all leads
    → Results stored in CSV/Airtable CRM
    → Hot leads (70+) trigger immediate outreach
```

---

## Phase 2: Outreach Automation (Weeks 2–3)

### Goal: Contact motivated sellers through multiple channels

#### Channel Strategy

| Channel | Tool | Volume | Best For |
|---|---|---|---|
| Email | SMTP / SendGrid | 50–100/day | Initial contact, follow-ups |
| SMS | Twilio | 30–50/day | Quick response, follow-ups |
| Direct Mail | Lob API or print service | 100–500/month | High-value leads, older sellers |
| Cold Calling | Manual + script | 20–30/day | Highest conversion, personal touch |

#### Drip Campaign Schedule

**Hot Leads (Score 70+):**
- Day 1: Personalized email + SMS
- Day 3: Follow-up SMS
- Day 5: Follow-up email with different angle
- Day 7: Phone call (manual)
- Day 14: Direct mail piece (yellow letter)
- Day 21: Final follow-up email
- Day 30: Move to monthly nurture list

**Standard Leads (Score 40–69):**
- Day 1: Email introduction
- Day 7: Follow-up email
- Day 14: SMS
- Day 30: Monthly email nurture

#### AI-Powered Personalization

Using OpenAI API to generate personalized outreach:
- Property-specific talking points (age of home, neighborhood, recent sales)
- Seller-specific messaging (probate = empathy, foreclosure = urgency, absentee = convenience)
- Dynamic subject lines for higher open rates

---

## Phase 3: Investor/Buyer Network (Weeks 1–4, Ongoing)

### Goal: Build and maintain a list of 50+ active cash buyers

#### Where to Find Buyers

| Source | Method | Automation |
|---|---|---|
| County records — recent cash purchases | Scrape deed recordings with no mortgage | `src/lead_gen/scraper.py` (same tool, different filters) |
| Facebook investor groups | Join groups, post deals, collect contacts | `src/facebook/poster.py` |
| REIA meetings | Attend, collect business cards | Manual → import to CRM |
| BiggerPockets | Forum posts, direct messages | Manual initially |
| Craigslist RE wanted ads | Scrape "I buy houses" ads | Headless scraper |
| Your own website/landing page | SEO + paid ads → lead capture form | Landing page + form |

#### Buyer Database Fields

```
- Name, Company, Email, Phone
- Preferred property types (SFR, multi-family, commercial)
- Target areas (cities, zip codes, counties)
- Price range (min–max purchase price)
- Buying criteria (ARV range, max repair budget)
- Proof of funds on file (Y/N)
- Deal history (past purchases through you)
- Response speed (fast closer vs. slow)
- Reliability score (1–10)
```

#### Deal-to-Buyer Matching

When you have a deal under contract:
1. System searches buyer database for matching criteria
2. Ranks buyers by: criteria match → reliability → speed → price tolerance
3. Sends deal blast to top 10–20 matching buyers
4. First qualified buyer to respond gets the deal

---

## Phase 4: Facebook Group Strategy (Weeks 2–4, Ongoing)

### Goal: Build presence in investor communities for both finding buyers and sourcing deals

#### Groups to Join (California-focused)

- "California Real Estate Investors"
- "SoCal Real Estate Wholesaling"
- "NorCal Real Estate Investors"
- "Los Angeles Real Estate Investors"
- "Bay Area Real Estate Investing"
- "San Diego Real Estate Investors"
- "Sacramento Real Estate Investors"
- "Inland Empire Real Estate Investors"
- "California Cash Buyers Network"
- "Wholesale Real Estate Deals — California"

#### Posting Strategy

**IMPORTANT:** You are posting about your **contract/equitable interest** — NOT advertising the property for sale.

**Compliant post format:**
```
🏠 Contract Assignment Available — [City], CA

I have an assignable purchase contract on a [property type] in [neighborhood/area].

Key numbers:
- Contract price: $XXX,XXX
- ARV: $XXX,XXX
- Est. repairs: $XX,XXX
- Assignment fee: $XX,XXX

Looking for a qualified cash buyer to take over this contract.
Proof of funds required. Can close in [X] days.

DM me for details. Serious buyers only.

#WholesaleDeals #CaliforniaRealEstate #CashBuyers #ContractAssignment
```

**What NOT to post:**
- ❌ "House for sale at 123 Main St" (you're not the owner/agent)
- ❌ Property photos on public marketplace (looks like you're selling the property)
- ❌ MLS-style listings
- ❌ Any language that implies you are a broker/agent

#### Automation

- `src/facebook/poster.py` generates compliant posts from deal data
- Posts to multiple groups on a schedule (respect group rules on posting frequency)
- Tracks engagement and responses

---

## Phase 5: Deal Analysis & Closing (Ongoing)

### Automated Deal Analysis

For every potential deal, the system calculates:

```python
arv = after_repair_value           # From comps analysis
repair_cost = estimated_repairs     # From inspection/estimate
assignment_fee = desired_profit     # Your target fee

mao = (arv * 0.70) - repair_cost - assignment_fee  # Maximum Allowable Offer

if seller_asking_price <= mao:
    status = "MAKE OFFER"
elif seller_asking_price <= mao * 1.05:
    status = "NEGOTIATE"
else:
    status = "PASS"
```

### Closing Workflow

1. **Contract signed** → Upload to CRM, start buyer matching
2. **Buyer found** → Execute Assignment Contract, collect deposit
3. **Open escrow** → Send all documents to title company
4. **Due diligence** → Buyer inspects property
5. **Clear to close** → Title company confirms clean title
6. **Closing day** → Funds disbursed, assignment fee paid to you
7. **Post-close** → Update CRM, add buyer to "closed" list, request testimonial

---

## Tech Stack Summary

| Component | Technology |
|---|---|
| Lead scraping | Python + Selenium (headless Chrome) |
| Lead scoring | Python (pandas, custom algorithm) |
| CRM | Airtable (via API) |
| Email outreach | SMTP / SendGrid API |
| SMS outreach | Twilio API |
| AI personalization | OpenAI API (GPT) |
| Facebook posting | Selenium headless automation |
| Deal analysis | Python (custom calculator) |
| Workflow orchestration | Make.com (webhooks) or Python cron |
| Data storage | CSV files + Airtable |

---

## Weekly Automation Schedule

| Day | Automated Tasks |
|---|---|
| Monday | Scrape new leads from county records, score & rank |
| Tuesday | Send outreach to new hot leads (email + SMS) |
| Wednesday | Follow-up sequence for existing leads |
| Thursday | Post deals to Facebook groups, blast to buyer list |
| Friday | Update CRM, review responses, prep for weekend calls |
| Saturday | Drive for dollars (manual), analyze new deals |
| Sunday | Weekly report generation, plan next week |

---

## KPIs to Track

| Metric | Target |
|---|---|
| Leads generated/week | 100–200 |
| Outreach messages sent/week | 200–500 |
| Response rate | 5–10% |
| Appointments set/week | 5–10 |
| Contracts signed/month | 3–6 |
| Deals closed/month | 2–4 |
| Average assignment fee | $8,000–$15,000 |
| Monthly revenue | $16,000–$60,000 |
| Cost per lead | < $5 |
| Cost per deal | < $500 |
