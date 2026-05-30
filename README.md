# California Real Estate Wholesaling Automator

> **Automate lead generation, outreach, contract management, and investor matching for real estate wholesaling in California — no license required.**

⚠️ **LEGAL DISCLAIMER**: This repository is for educational and informational purposes. Real estate wholesaling laws are complex and subject to change. **Always consult a qualified California real estate attorney** before engaging in any wholesale transactions. The authors are not lawyers and this does not constitute legal advice. Monitor [AB 1850](https://trackbill.com/bill/california-assembly-bill-1850) closely — if passed, it will require a DRE license for wholesaling.

---

## Table of Contents

1. [What Is Real Estate Wholesaling?](#what-is-real-estate-wholesaling)
2. [How Wholesaling Works Without a License in California](#how-wholesaling-works-without-a-license-in-california)
3. [The Three Legal Deal Structures](#the-three-legal-deal-structures)
4. [Step-by-Step Wholesaling Process](#step-by-step-wholesaling-process)
5. [Contract Language & Key Clauses](#contract-language--key-clauses)
6. [California-Specific Legal Requirements](#california-specific-legal-requirements)
7. [The 70% Rule](#the-70-rule)
8. [What This Repo Automates](#what-this-repo-automates)
9. [Getting Started](#getting-started)
10. [Project Structure](#project-structure)
11. [Additional Guides](#additional-guides)

---

## What Is Real Estate Wholesaling?

Real estate wholesaling is an investment strategy where you act as a **middleman** between a motivated seller and an end buyer (usually a cash investor/flipper). You:

1. Find a distressed or undervalued property
2. Get the property **under contract** at a below-market price
3. **Assign** (sell) your contractual rights to buy to an end buyer at a higher price
4. Pocket the difference as your **assignment fee** (typically $5,000–$20,000+ per deal)

**You never actually buy, own, or take title to the property.** You are selling your *equitable interest* — your contractual right to purchase — not the property itself.

---

## How Wholesaling Works Without a License in California

### The Core Legal Principle

Under California law, **wholesaling is legal without a real estate license** as long as you:

1. **Market the CONTRACT, not the property** — You can only offer your equitable interest (your right to buy) to a **private list of cash buyers**. You **cannot** publicly advertise the physical property for sale (no MLS, Zillow, Craigslist, or public Facebook Marketplace listings of the property itself).

2. **Disclose your intent** — You must transparently tell the seller in your purchase contract that you intend to assign the contract to a third party for profit. Failing to disclose = potential fraud.

3. **Use assignable contracts** — Your purchase agreement with the seller must explicitly state the contract is assignable.

4. **Put down earnest money (EMD)** — You must place a genuine Earnest Money Deposit into escrow. You are entering a binding contract to buy the property yourself if you can't find an assignee. Typical EMD: $500–$2,000.

5. **Act as a principal, not an agent** — You must be buying for your own account (or assigning your own contract). You cannot represent yourself as acting on behalf of the seller or buyer.

### What You CANNOT Do Without a License

| ❌ Prohibited (Requires License) | ✅ Legal Without License |
|---|---|
| List the property on MLS | Market your *contract rights* to private buyer list |
| Advertise the property on Zillow/Craigslist | Send contract opportunities to your investor network |
| Publicly market the property address | Describe deal terms to known cash buyers privately |
| Collect a "commission" | Collect an "assignment fee" |
| Represent yourself as an agent/broker | Disclose you are a principal/contract holder |
| Negotiate on behalf of seller or buyer | Negotiate your own purchase and assignment |

### Penalty for Violations

Wholesalers who don't have a license but publicly advertise properties can incur penalties of **up to $20,000 per violation** plus legal costs under California Business & Professions Code.

---

## The Three Legal Deal Structures

### 1. Contract Assignment (Most Common for Beginners)

This is the primary method this repo automates.

```
Seller ──[Purchase Agreement]──> YOU (Wholesaler) ──[Assignment Contract]──> End Buyer (Investor)
```

**How it works:**
1. You sign a **Purchase and Sale Agreement** with the seller at an agreed price (e.g., $200,000)
2. The agreement contains an **assignment clause** allowing you to transfer your rights
3. You find a cash buyer willing to pay more (e.g., $215,000)
4. You sign an **Assignment of Contract** with the buyer
5. Your **assignment fee** = $15,000 (the spread)
6. At closing, the buyer pays the seller directly + your fee through escrow
7. You never take title or own the property

**Pros:** No capital needed (beyond EMD), fastest method
**Cons:** Your profit is visible to all parties, limited to assignable contracts

### 2. Double Closing (Simultaneous Close)

```
Transaction A: Seller ──> YOU     (you buy at $200,000)
Transaction B: YOU ──> End Buyer  (you sell at $215,000)
                                   (same day or within 48 hrs)
```

**How it works:**
1. You close on the purchase with the seller (Transaction A)
2. Immediately (same day or next day in CA), you close with the buyer (Transaction B)
3. You can use **transactional funding** — a short-term loan to cover Transaction A using the buyer's funds from Transaction B
4. California requires title transfer to take **2 business days** to finalize

**Pros:** Your profit stays confidential, works with non-assignable contracts
**Cons:** Requires transactional funding (1%–2.5% of loan), more complex, two sets of closing costs

### 3. Buy and Hold (Short-Term)

```
Seller ──> YOU (buy and hold for agreed period) ──> End Buyer
```

**How it works:**
1. You actually purchase the property
2. Hold it for a set period while the buyer secures funding
3. Sell to the buyer at a higher price

**Pros:** Full control, no assignment needed
**Cons:** Requires capital or financing, carries ownership risk

---

## Step-by-Step Wholesaling Process

### Phase 1: Build Your Buyer List FIRST

Before finding deals, build a list of cash buyers/investors. This is critical because:
- You need to know what buyers want (area, property type, price range)
- You need to be able to move fast once you have a contract
- Having buyers ready = confidence when making offers

**Where to find cash buyers:**
- Local Real Estate Investment Association (REIA) meetings
- Facebook groups (e.g., "California Real Estate Investors", "SoCal Cash Buyers")
- BiggerPockets forums
- County records (search for recent cash purchases — these are your buyers)
- Craigslist "real estate wanted" ads
- Auction attendees
- Title company contacts

### Phase 2: Find Motivated Sellers (Lead Generation)

Target property owners who are **motivated to sell quickly and below market value**:

| Lead Source | Signal of Motivation |
|---|---|
| Pre-foreclosure / NOD (Notice of Default) | Owner is behind on payments |
| Tax delinquent properties | Owner can't/won't pay property taxes |
| Probate / inherited properties | Heirs want quick liquidation |
| Absentee owners | Out-of-state owner, likely rental, may want to unload |
| Code violations | City is pressuring owner to fix or sell |
| Vacant properties | Owner has abandoned or can't maintain |
| Expired MLS listings | Property didn't sell, seller may be frustrated |
| Divorce filings | Forced sale situation |
| High equity + long ownership | Owner may be elderly, downsizing, or tired landlord |

**Data sources for leads:**
- County Assessor/Recorder websites (public records)
- PropertyRadar, PropStream, BatchLeads (paid data platforms)
- Court records (probate, divorce, foreclosure filings)
- USPS vacancy data
- Driving for dollars (physically scouting neighborhoods)

### Phase 3: Contact Sellers (Outreach)

Once you have leads, reach out via multiple channels:

1. **Direct Mail** — Yellow letters, postcards ("I want to buy your house")
2. **Cold Calling** — Skip trace to find phone numbers, call with a script
3. **SMS/Text** — Short, direct messages (must comply with TCPA)
4. **Email** — For leads where email is available
5. **Door Knocking** — For local high-priority leads

**Key talking points:**
- "I'm a local investor looking to buy properties in [area]"
- "I can close quickly, often in 2–3 weeks"
- "I buy as-is — no repairs needed"
- "No realtor commissions or fees for you"
- "I can pay cash (or my buyer can)"

### Phase 4: Negotiate and Get Under Contract

When a seller is interested:

1. **Determine the ARV** (After Repair Value) — What the property is worth fully repaired
2. **Estimate repair costs** — Get contractor estimates or use per-sq-ft estimates
3. **Apply the 70% Rule** (see below) to determine your Maximum Allowable Offer (MAO)
4. **Present your offer** using the Purchase and Sale Agreement (see `/contracts` folder)
5. **Include all required disclosures** — Your intent to assign, your principal status
6. **Collect signed contract** and deposit EMD into escrow

### Phase 5: Find Your Buyer (Market the Contract)

Now market your **contract** (NOT the property) to your buyer list:

- Email your buyer list with deal details (address, ARV, repair estimate, contract price, assignment fee)
- Post in private investor groups (Facebook, Discord, WhatsApp)
- Call your top buyers directly
- Host a property walkthrough for serious buyers

### Phase 6: Assign the Contract and Close

1. Buyer agrees to terms
2. Execute the **Assignment of Contract** (see `/contracts` folder)
3. Buyer deposits their EMD
4. Title company / escrow handles the closing
5. At closing, your assignment fee is paid through escrow
6. Deal done!

---

## Contract Language & Key Clauses

> ⚠️ These are templates for educational purposes. Have a California real estate attorney review and customize before use.

### Purchase and Sale Agreement — Critical Clauses

#### 1. Assignment Clause (MUST be in every wholesale contract)

```
ASSIGNMENT: Buyer reserves the right to assign this Agreement, in whole or in
part, to any third party without the prior consent of Seller, provided that
Buyer shall remain liable for the performance of all obligations hereunder
unless Seller provides written release. Buyer shall disclose to Seller the
identity of any assignee prior to or at closing.
```

#### 2. Seller Disclosure of Wholesaler Intent

```
DISCLOSURE OF BUYER'S INTENT: Seller acknowledges and agrees that Buyer is
entering into this Agreement with the intent to assign Buyer's rights and
obligations to a third-party purchaser for a profit. Buyer is acting as a
principal in this transaction and is not acting as a real estate broker,
agent, or salesperson. Buyer may or may not take title to the Property.
Seller has been informed that Buyer intends to earn a profit through the
assignment or resale of this contract or the Property.
```

#### 3. Inspection/Due Diligence Contingency

```
INSPECTION CONTINGENCY: Buyer shall have [14] calendar days from the Effective
Date of this Agreement ("Inspection Period") to conduct inspections, surveys,
tests, and investigations of the Property at Buyer's expense. If Buyer is not
satisfied with the results of such inspections for any reason, Buyer may
terminate this Agreement by providing written notice to Seller before the
expiration of the Inspection Period, and Buyer's Earnest Money Deposit shall
be returned in full.
```

#### 4. Earnest Money Deposit Clause

```
EARNEST MONEY DEPOSIT: Within [3] business days of the Effective Date, Buyer
shall deposit the sum of $[AMOUNT] ("Earnest Money Deposit" or "EMD") with
[Escrow Company Name] ("Escrow Agent"). The EMD shall be applied toward the
Purchase Price at closing. In the event Buyer terminates this Agreement during
the Inspection Period, the EMD shall be refunded to Buyer in full.
```

### Assignment of Contract — Key Clauses

#### 1. Grant of Assignment

```
ASSIGNMENT OF RIGHTS: Assignor hereby assigns, transfers, and conveys to
Assignee all of Assignor's rights, title, and interest in and to that certain
Purchase and Sale Agreement dated [DATE], by and between Assignor (as Buyer)
and [SELLER NAME] (as Seller) for the real property commonly known as
[PROPERTY ADDRESS], legally described as [LEGAL DESCRIPTION] ("the Property").
Assignee hereby accepts this assignment and assumes all of Assignor's
obligations and duties under the Purchase and Sale Agreement.
```

#### 2. Principal Status Disclosure

```
DISCLOSURE OF PRINCIPAL STATUS: Assignor discloses that they are acting as a
principal in this transaction and intend to profit from the assignment of this
contract to Assignee. Assignor is not acting as a real estate broker, agent,
or salesperson in any capacity. Assignee acknowledges this disclosure and
agrees that Assignor's profit from this assignment is separate from and in
addition to the Purchase Price set forth in the original Purchase and Sale
Agreement.
```

#### 3. Assignment Fee

```
ASSIGNMENT FEE: In consideration for this Assignment, Assignee agrees to pay
Assignor an Assignment Fee of $[AMOUNT] ("Assignment Fee"). This fee shall be
paid as follows:
  (a) $[DEPOSIT AMOUNT] as a non-refundable deposit upon execution of this
      Assignment Agreement, payable to [Escrow Agent]; and
  (b) The remaining balance of $[BALANCE] payable at the close of escrow.
The Assignment Fee shall be disbursed to Assignor through escrow at closing.
```

#### 4. Non-Circumvention Clause

```
NON-CIRCUMVENTION: Assignee agrees not to contact, negotiate with, or enter
into any agreement directly with the Seller without the express written
permission of Assignor. In the event Assignee circumvents Assignor and
purchases the Property directly from Seller or through any other means,
Assignee shall be liable to Assignor for the full Assignment Fee plus any
damages, costs, and attorney's fees incurred by Assignor.
```

#### 5. Default and Remedies

```
DEFAULT: In the event Assignee fails to perform under this Assignment or the
underlying Purchase and Sale Agreement, the non-refundable deposit shall be
retained by Assignor as liquidated damages. Assignor reserves the right to
seek specific performance, pursue alternative buyers, or exercise any other
remedies available at law or in equity.
```

#### 6. Contingency on Original Contract

```
CONTINGENCY: This Assignment is contingent upon the successful closing of the
original Purchase and Sale Agreement. In the event the original Agreement is
canceled or terminated through no fault of Assignor, this Assignment shall
become null and void, and any non-refundable deposit paid by Assignee shall
be promptly refunded within [5] business days.
```

---

## California-Specific Legal Requirements

### Key Statutes to Know

| Statute | What It Covers |
|---|---|
| CA Business & Professions Code §10130-10131 | Defines who needs a real estate license |
| CA Business & Professions Code §10136 | Penalties for unlicensed activity ($20,000+) |
| CA Civil Code §1589 | Contract assignability (contracts are assignable unless restricted) |
| CA Civil Code §1084 | Transfer of contractual rights |
| CA Business & Professions Code §10177 | Grounds for license discipline (fraud, misrepresentation) |

### Doctrine of Equitable Conversion

Under California's **doctrine of equitable conversion**, when you sign a purchase contract, you acquire an **equitable interest** in the property. The seller retains legal title, but you hold the equitable right. This equitable interest is what you are legally selling/assigning — NOT the property itself. This distinction is what makes wholesaling without a license possible.

### AB 1850 — Pending Legislation (MONITOR CLOSELY)

**Assembly Bill 1850** (introduced by the California Association of REALTORS®) seeks to:
- Legally classify wholesaling as a licensed real estate activity
- Require all wholesalers to hold a valid California DRE license
- Mandate written disclosure of wholesaler status to property owners
- Impose additional consumer protections

**Status:** As of 2025, this bill is working through the California legislature. If passed, it will fundamentally change wholesaling in California. **Monitor this bill regularly** at [trackbill.com](https://trackbill.com/bill/california-assembly-bill-1850).

### Best Practices for Legal Compliance

1. **Always disclose** your intent to assign to the seller — in writing, in the contract
2. **Never publicly advertise** the property address for sale
3. **Market your contract rights** only to a private buyer list
4. **Use proper contract language** (see templates in `/contracts`)
5. **Maintain records** of all disclosures, communications, and transactions
6. **Work with a real estate attorney** for contract review
7. **Use a licensed escrow/title company** for all closings
8. **Don't do too many deals** without consulting an attorney about volume limits
9. **Never misrepresent** yourself as a licensed agent or broker
10. **Stay updated** on legislative changes (AB 1850)

---

## The 70% Rule

The 70% Rule is a standard formula wholesalers and flippers use to determine the maximum price to offer on a property:

```
Maximum Allowable Offer (MAO) = (ARV × 0.70) - Repair Costs - Your Assignment Fee

Where:
  ARV = After Repair Value (what the property is worth fully repaired)
  Repair Costs = Estimated cost to rehab the property
  Assignment Fee = Your desired profit (typically $5,000-$20,000)
```

**Example:**
```
ARV = $400,000
Repair Costs = $50,000
Your Assignment Fee = $15,000

MAO = ($400,000 × 0.70) - $50,000 - $15,000
MAO = $280,000 - $50,000 - $15,000
MAO = $215,000  ← Your maximum offer to the seller
```

The end buyer (investor/flipper) pays $230,000 ($215,000 + $15,000 assignment fee), invests $50,000 in repairs, and sells for $400,000 — making $120,000 gross profit.

---

## What This Repo Automates

This project provides Python-based automation tools for each phase of the wholesaling process:

| Module | What It Does |
|---|---|
| `src/lead_gen/` | Scrape county assessor records, filter for distressed properties, identify motivated sellers |
| `src/outreach/` | Generate personalized outreach emails/letters, manage drip campaigns, track responses |
| `src/investor_mgmt/` | Manage your cash buyer list, match deals to buyer criteria, track investor preferences |
| `src/facebook/` | Post deal summaries to private Facebook investor groups (via API) |
| `src/utils/` | Deal analysis calculator (70% rule), skip tracing helpers, CRM integration |
| `contracts/` | Ready-to-customize contract templates (Purchase Agreement, Assignment, Disclosures) |
| `templates/` | Email/letter/SMS templates for outreach |

---

## Getting Started

### Prerequisites

- Python 3.10+
- A private cash buyer/investor list (or start building one)
- County assessor website URLs for your target California counties
- (Optional) API keys for: OpenAI (for personalized outreach), Airtable (CRM), Make.com (workflow automation)

### Installation

```bash
git clone https://github.com/ismailsiddeeq/ca-wholesale-automator.git
cd ca-wholesale-automator
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys and configuration
```

### Quick Start

```bash
# 1. Generate leads from county records
python -m src.lead_gen.scraper --county "Los Angeles" --filters pre_foreclosure,tax_delinquent,vacant

# 2. Score and rank leads
python -m src.lead_gen.scorer --input leads.csv --output scored_leads.csv

# 3. Generate outreach campaigns
python -m src.outreach.campaign --leads scored_leads.csv --template templates/direct_mail.txt

# 4. Find matching investors for a deal
python -m src.investor_mgmt.matcher --deal deal_details.json --buyers buyers.csv

# 5. Post deal to Facebook investor groups
python -m src.facebook.poster --deal deal_summary.json --groups groups.json
```

See [GETTING_STARTED.md](docs/GETTING_STARTED.md) for detailed setup instructions.
See [GAMEPLAN.md](docs/GAMEPLAN.md) for the full automation strategy.
See [NO_MEETINGS_GUIDE.md](docs/NO_MEETINGS_GUIDE.md) for building your buyer list & sourcing deals without attending any meetings.
See [REVENUE_TIMELINE.md](REVENUE_TIMELINE.md) for a realistic revenue timeline and readiness overview.

---

## Project Structure

```
ca-wholesale-automator/
├── README.md                    # This file — complete wholesaling guide
├── GAMEPLAN.md                  # Automation strategy and revenue roadmap
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variable template
├── contracts/                   # Legal contract templates
│   ├── purchase_agreement.md    # Purchase and Sale Agreement template
│   ├── assignment_contract.md   # Assignment of Contract template
│   └── disclosure_forms.md      # Required disclosure documents
├── REVENUE_TIMELINE.md          # Realistic revenue timeline & readiness overview
├── docs/
│   ├── GETTING_STARTED.md       # Detailed setup guide
│   ├── GAMEPLAN.md              # Full automation game plan
│   ├── LEGAL_CHECKLIST.md       # Pre-deal legal compliance checklist
│   └── NO_MEETINGS_GUIDE.md    # Build buyer list & source deals without meetings
├── src/
│   ├── __init__.py
│   ├── lead_gen/                # Lead generation module
│   │   ├── __init__.py
│   │   ├── scraper.py           # County records scraper
│   │   ├── scorer.py            # Lead scoring algorithm
│   │   └── filters.py           # Distressed property filters
│   ├── outreach/                # Outreach automation
│   │   ├── __init__.py
│   │   ├── campaign.py          # Campaign manager
│   │   ├── email_sender.py      # Email outreach
│   │   └── sms_sender.py        # SMS outreach (Twilio)
│   ├── investor_mgmt/           # Investor/buyer management
│   │   ├── __init__.py
│   │   ├── buyer_list.py        # Buyer list CRUD
│   │   └── matcher.py           # Deal-to-buyer matching
│   ├── facebook/                # Facebook group posting
│   │   ├── __init__.py
│   │   └── poster.py            # Group posting automation
│   └── utils/                   # Utilities
│       ├── __init__.py
│       ├── deal_analyzer.py     # 70% rule calculator
│       ├── skip_trace.py        # Contact info lookup
│       └── crm.py               # Airtable CRM integration
├── templates/                   # Outreach templates
│   ├── direct_mail.txt          # Yellow letter template
│   ├── email_initial.txt        # First contact email
│   ├── email_followup.txt       # Follow-up email
│   ├── sms_initial.txt          # First contact SMS
│   └── investor_deal_blast.txt  # Deal summary for investors
└── tests/
    ├── __init__.py
    ├── test_lead_gen.py
    ├── test_outreach.py
    └── test_deal_analyzer.py
```

---

---

## Additional Guides

| Guide | Description |
|-------|-------------|
| [REVENUE_TIMELINE.md](REVENUE_TIMELINE.md) | Realistic week-by-week timeline for generating revenue, startup costs, and readiness overview |
| [NO_MEETINGS_GUIDE.md](docs/NO_MEETINGS_GUIDE.md) | Complete guide to building your buyer list and sourcing deals **without attending any meetings** — county records mining, Facebook groups, Craigslist, virtual driving for dollars, and fully remote closings |
| [GAMEPLAN.md](docs/GAMEPLAN.md) | Full automation strategy with tech stack, drip campaigns, KPIs, and weekly schedule |
| [GETTING_STARTED.md](docs/GETTING_STARTED.md) | Step-by-step setup: install dependencies, configure APIs, run your first lead scrape |
| [LEGAL_CHECKLIST.md](docs/LEGAL_CHECKLIST.md) | Pre-deal compliance checklist — use before every transaction |

---

## Contributing

This is a personal automation project. Feel free to fork and customize for your own wholesaling business.

## License

MIT License — see [LICENSE](LICENSE) for details.
