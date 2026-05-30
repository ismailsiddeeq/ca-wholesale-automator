# Building Your Buyer List & Sourcing Deals — WITHOUT Attending Meetings

> **Zero meetings, zero networking events, zero handshakes.** This guide covers every method to build a profitable buyer list and source wholesale deals entirely from your computer and phone.

---

## Why This Matters

Traditional wholesaling advice says "go to REIA meetings" and "network at real estate meetups." That works — but it's slow, time-consuming, and not required. You can build a six-figure wholesaling business without ever attending a single meeting. Here's how.

---

## PART 1: Building Your Buyer List (No Meetings Required)

Your buyer list is your most valuable asset. Without buyers, you can't assign contracts. Build this FIRST.

### Method 1: County Records — Cash Buyer Mining (FREE, Best Method)

**What:** Search your county recorder's office for recent property purchases that were made with cash (no mortgage recorded). These buyers are active, liquid, and exactly who you want on your list.

**How to do it:**
1. Go to your county recorder's website (e.g., [LA County Recorder](https://www.lavote.gov/home/records))
2. Search for **Grant Deeds** recorded in the last 6–12 months
3. Cross-reference with **Deed of Trust** filings — if a Grant Deed was recorded WITHOUT a corresponding Deed of Trust, the buyer paid cash
4. Extract the buyer's name, LLC/entity, and mailing address from the deed
5. Use `src/lead_gen/scraper.py` to automate this process

**What you'll get:** Names, entity names, and mailing addresses of people who have already bought properties for cash in your target area. These are your ideal buyers.

**Skip trace to find contact info:**
- Use BatchSkipTracing ($0.10–0.15/record) or REISkip
- This gives you phone numbers and email addresses
- Input: name + address from county records
- Output: phone, email, social media profiles

**Volume target:** Build a list of 50–100 cash buyers in your first 2 weeks.

### Method 2: Facebook Groups (FREE, High Volume)

**What:** Join private real estate investor groups and build relationships entirely online.

**Groups to join (California-focused):**
- "California Real Estate Investors" (50K+ members)
- "SoCal Real Estate Wholesaling"
- "NorCal Real Estate Investors"
- "Los Angeles Real Estate Investors"
- "Bay Area Real Estate Investing"
- "San Diego Real Estate Investors"
- "Sacramento Real Estate Investors"
- "Inland Empire Real Estate Investors"
- "California Cash Buyers Network"
- "Wholesale Real Estate Deals — California"
- "Real Estate Investors [Your City]"
- "Cash Buyers Network — USA"

**Strategy (no meetings needed):**
1. **Join 15–20 groups** in your first week
2. **Introduce yourself** with a post: "Hi! I'm a wholesaler in [area]. I find off-market deals and assign contracts to cash buyers. Looking to connect with active investors. What areas/property types are you looking for? DM me!"
3. **Engage daily** — comment on other posts, answer questions, provide value
4. **Post "I'm looking for buyers" posts** 2–3x/week: "Active wholesaler in [city]. Looking for cash buyers who can close in 14–21 days. What's your buy box? DM me your criteria."
5. **DM everyone who responds** — collect their: name, email, phone, target areas, price range, property types, proof of funds status
6. **Post your deals** when you have them (use compliant language from `docs/GAMEPLAN.md`)

**Automation:** Use `src/facebook/poster.py` to generate compliant posts from deal data.

### Method 3: Craigslist / Online Classifieds (FREE)

**What:** Search Craigslist and similar platforms for "We Buy Houses" ads. These are your buyers.

**How:**
1. Go to Craigslist → Real Estate → search "I buy houses", "we buy houses", "cash buyer", "sell house fast"
2. Also check: "real estate services", "real estate wanted"
3. **These advertisers are your buyers.** They're spending money to find sellers — they have cash and are actively buying.
4. Collect their: company name, phone, email, website
5. Call or email them: "Hi, I'm a local wholesaler. I find off-market deals in [area]. Can I add you to my buyer list? What are your buying criteria?"

**Repeat weekly** — new ads appear constantly.

### Method 4: BiggerPockets Forums (FREE)

**What:** BiggerPockets.com is the largest real estate investing community. No meetings required.

**How:**
1. Create a free account at biggerpockets.com
2. Go to the "Marketplace" section or "Forums" → "Wholesaling"
3. Search for threads in your target area
4. Post: "Looking for cash buyers in [CA city]. I wholesale off-market deals. DM me your criteria."
5. DM active users who post about buying properties in your area
6. Build your profile — post helpful content, answer questions, establish credibility

### Method 5: "We Buy Houses" Websites (FREE)

**What:** Google "we buy houses [your city]" and contact every company that comes up.

**How:**
1. Google: "we buy houses Los Angeles", "sell my house fast [city]", "cash home buyers [city]"
2. Visit each website — these are cash buyers/flippers
3. Fill out their contact forms or call them directly
4. Pitch: "Hi, I'm a local wholesaler. I come across off-market deals regularly. Would you be interested in receiving deal notifications?"
5. Collect their criteria and add to your buyer list

**Target:** Contact 20–30 "we buy houses" companies in your first week.

### Method 6: Auction Research (FREE, No Attendance Required)

**What:** Research who buys at trustee sales and tax lien auctions — online only, no need to attend.

**How:**
1. Many CA counties publish auction results online
2. Check your county's trustee sale results (often posted by the trustee)
3. Look for repeat buyers — these are active investors
4. Research their LLCs/entities via the Secretary of State website (bizfile.sos.ca.gov)
5. Skip trace the entity principals to get contact info

### Method 7: LinkedIn (FREE)

**What:** Connect with real estate investors, flippers, and fund managers on LinkedIn.

**How:**
1. Search LinkedIn for: "real estate investor [your city]", "house flipper", "real estate fund"
2. Connect with relevant people — send a personalized connection request
3. Message: "I wholesale off-market deals in [area]. Would you be interested in receiving deal opportunities?"
4. Join LinkedIn groups: "Real Estate Investors", "California Real Estate Professionals"

### Method 8: Your Own Landing Page + SEO (Low Cost, Long-Term)

**What:** Create a simple "I have deals" landing page that attracts buyers to you.

**How:**
1. Create a simple one-page website: "[YourName]Deals.com"
2. Content: "Off-Market Wholesale Real Estate Deals in [City], CA"
3. Lead capture form: Name, Email, Phone, Target Areas, Price Range, Property Types
4. Share the link in all your Facebook groups, Craigslist ads, email signatures
5. Over time, SEO brings buyers to you organically

**Cost:** Domain ($12/year) + free hosting (GitHub Pages, Netlify, etc.)

---

## PART 2: Sourcing Deals Without Meetings

### Method 1: Automated Lead Scraping (This Repo)

**What:** Use the tools in this repo to scrape county records for distressed properties.

**Workflow:**
```bash
# 1. Scrape county records
python -m src.lead_gen.scraper --county "Los Angeles" --output data/raw_leads.csv

# 2. Filter for motivated sellers
python -m src.lead_gen.filters --input data/raw_leads.csv --output data/filtered_leads.csv \
    --filters pre_foreclosure,tax_delinquent,vacant,absentee

# 3. Score and rank leads
python -m src.lead_gen.scorer --input data/filtered_leads.csv --output data/scored_leads.csv
```

**Target:** Generate 100–200 leads/week, focus outreach on top 20%.

### Method 2: Cold Outreach to Distressed Owners (Phone + Digital)

**What:** Contact motivated sellers directly via phone, text, and email. No in-person meetings.

**Channels:**
| Channel | Tool | Volume/Day | Response Rate |
|---------|------|-----------|---------------|
| Cold calling | Phone + script | 30–50 calls | 2–5% |
| SMS/Text | Twilio (this repo) | 50–100 texts | 3–7% |
| Email | SMTP/SendGrid (this repo) | 50–100 emails | 1–3% |
| Ringless voicemail | Slybroadcast, Drop Cowboy | 100–200/day | 2–4% |

**Phone Script (no meeting needed — negotiate entirely by phone):**
```
"Hi [Name], my name is [Your Name]. I'm a local real estate investor and I noticed 
you own the property at [Address]. I was wondering if you'd consider an offer to sell? 
I buy properties as-is, pay cash, and can close in as little as 14 days. Is that 
something you'd be open to discussing?"

[If yes]: "Great! Can you tell me a little about the property? Bedrooms, bathrooms, 
any major repairs needed? And what would be a price that works for you?"

[If they give a price]: Run through the deal analyzer, and if it works, say:
"I'd like to send you a written offer. What's the best email to send that to?"
```

**Key:** You can negotiate the entire deal by phone + email. The contract is sent digitally (DocuSign, HelloSign, or emailed PDF). No in-person meetings required.

### Method 3: Virtual Driving for Dollars

**What:** Instead of physically driving neighborhoods, use Google Street View and online tools.

**How:**
1. Open Google Maps Street View in your target area
2. Look for signs of distress: boarded windows, overgrown yards, damaged roofs, vacancy
3. Note the address and cross-reference with county records
4. Use the county assessor website to find the owner's name and mailing address
5. Skip trace and add to your outreach list

**Tools:**
- Google Street View (free)
- DealMachine app (virtual driving for dollars, $49/mo)
- PropertyRadar (data-driven prospecting, $59/mo)

### Method 4: Online Auction Monitoring

**What:** Monitor online foreclosure and tax lien auctions to find deals and identify active buyers.

**Platforms:**
- Auction.com
- Hubzu
- Xome
- RealtyBid
- County-specific trustee sale websites

**Strategy:** Watch auction results. Properties that don't sell at auction often have desperate sellers — contact them directly after the auction fails.

### Method 5: Expired Listings from MLS

**What:** Properties that were listed on the MLS but didn't sell. The sellers are often frustrated and motivated.

**How to get this data without MLS access:**
1. Use Redfin/Zillow to search for listings that have been on market 90+ days
2. Check for "price reduced" or "back on market" flags
3. Use an investor-friendly agent who can pull expired listing reports for you (one-time favor, no ongoing meetings)
4. Add these to your scraper pipeline

### Method 6: Direct Mail (100% Remote)

**What:** Send physical letters/postcards to distressed property owners. Entirely automated.

**How:**
1. Generate your lead list using this repo
2. Use a mail service (Lob API, YellowLetters.com, or Click2Mail) to design and send
3. Include a phone number and/or website for responses
4. Cost: $0.50–$1.50 per piece

**Template (included in `/templates/direct_mail.txt`):**
```
Dear {{ owner_name }},

I noticed you own the property at {{ address }} in {{ city }}.

I'm a local investor who buys homes in any condition. If you've been 
thinking about selling, I'd love to make you a fair cash offer.

- No repairs needed
- I pay all closing costs  
- Close in as little as 14 days
- No realtor commissions

If you're interested, please call or text me at {{ your_phone }} or 
email {{ your_email }}.

Sincerely,
{{ your_name }}
```

---

## PART 3: Closing Deals Without In-Person Meetings

The entire wholesale transaction can be done remotely:

### Digital Contract Signing
- Use **DocuSign**, **HelloSign**, or **PandaDoc** for all signatures
- Email the Purchase Agreement and Disclosure forms to the seller
- Both parties sign digitally — legally binding in California

### Remote Escrow / Title
- Open escrow with a title company that handles remote closings
- All documents can be notarized remotely via **Remote Online Notarization (RON)** — legal in California since 2020
- Funds transfer via wire

### Virtual Property Inspection
- Ask the seller to send photos/videos of the property
- Use Google Street View for exterior assessment
- Have a local inspector do a walkthrough if needed (they send you the report)
- Your cash buyer will do their own inspection anyway

### Workflow: A Complete No-Meeting Deal

```
1. Lead generated by scraper                     → Automated
2. Lead scored and prioritized                    → Automated
3. Outreach sent (email/SMS/mail)                 → Automated
4. Seller responds by phone/email                 → You handle remotely
5. Negotiate price by phone                       → 15-min call
6. Send Purchase Agreement via DocuSign           → Digital
7. Seller signs, EMD deposited via wire           → Digital
8. Property photos/video from seller              → Digital
9. Deal blasted to buyer list                     → Automated
10. Buyer responds, views property themselves     → Buyer handles
11. Assignment Contract signed via DocuSign       → Digital
12. Escrow opened, title search ordered           → Title company handles
13. Closing — all remote via RON                  → Digital
14. Assignment fee wired to your account          → 💰
```

**Total in-person interactions: ZERO.**

---

## PART 4: Weekly No-Meeting Workflow

| Day | Task | Time | Method |
|-----|------|------|--------|
| **Monday** | Run scraper, generate new leads | 30 min | Automated |
| **Tuesday** | Send outreach to hot leads (email + SMS) | 1 hr | Semi-automated |
| **Wednesday** | Follow up on responses, make 20–30 cold calls | 2 hrs | Phone |
| **Thursday** | Post in Facebook groups, engage in comments | 1 hr | Online |
| **Friday** | Analyze deals, send offers | 1 hr | Phone + email |
| **Saturday** | Virtual driving for dollars (Google Street View) | 1 hr | Online |
| **Sunday** | Update CRM, plan next week | 30 min | Online |

**Total time: ~7–8 hours/week** — all from your computer and phone.

---

## PART 5: Buyer List Building Timeline (No Meetings)

| Week | Activity | Expected Buyer Count |
|------|----------|---------------------|
| **Week 1** | Join 15 Facebook groups, post intros, contact 20 "We Buy Houses" companies, search Craigslist | 10–20 buyers |
| **Week 2** | Mine county records for cash buyers (50 deeds), skip trace, start calling/emailing | 25–40 buyers |
| **Week 3** | BiggerPockets posts, LinkedIn outreach, follow up on Week 1–2 contacts | 35–60 buyers |
| **Week 4** | Second round of county record mining, Craigslist scrape, Facebook engagement | 50–80 buyers |
| **Month 2** | Ongoing engagement, deal postings attract new buyers, referrals start | 80–120 buyers |
| **Month 3+** | Your deal flow attracts buyers organically, repeat buyer relationships | 120–200+ buyers |

**Goal:** 50+ qualified buyers within 30 days, entirely online.

---

## PART 6: Tools & Costs for No-Meeting Operation

| Tool | Purpose | Cost | Required? |
|------|---------|------|-----------|
| This repo (free) | Lead gen, scoring, outreach automation | Free | Yes |
| Skip tracing service | Find seller/buyer phone/email | $0.10–0.20/record | Yes |
| Phone (your cell) | Cold calling, negotiation | Already have | Yes |
| DocuSign or HelloSign | Digital contract signing | $10–25/mo | Yes |
| Twilio | SMS outreach | $0.0079/msg (~$20 to start) | Recommended |
| Gmail (App Password) | Email outreach | Free | Yes |
| Facebook account | Group networking | Free | Yes |
| Lob API or mail service | Direct mail | $0.50–1.50/piece | Optional |
| Google Maps | Virtual driving for dollars | Free | Optional |
| Landing page | Attract buyers to you | $12/year (domain) | Optional |

**Total startup cost: $50–200** (skip tracing + DocuSign + Twilio credits)

---

## Key Takeaways

1. **You do NOT need to attend a single meeting** to build a profitable wholesale business
2. **County records + skip tracing** is the most reliable buyer-finding method (free data, small skip trace fee)
3. **Facebook groups** are a gold mine for both finding buyers and posting deals
4. **Everything can be done digitally** — contracts, negotiations, closings
5. **Consistency beats networking** — 50 cold calls from home beats 1 REIA meeting
6. **Your buyer list grows automatically** once you start doing deals — buyers refer other buyers
7. **The repo automates 60–70% of the work** — you just need to make calls and negotiate

---

> **Remember:** The person with the best buyer list wins in wholesaling. Start building yours today — from your couch.
