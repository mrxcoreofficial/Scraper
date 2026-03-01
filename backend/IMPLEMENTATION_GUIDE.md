# Implementation Guide - Remaining Components

This document outlines what needs to be implemented in the stub files.

## Priority 1: Core Scrapers (Required for WF-1)

### 1. `/app/backend/scrapers/apollo_scraper.py`
**Function**: `scrape_apollo() -> List[Dict]`
- Use Apify REST API to trigger Apollo actor
- Poll for completion (30s intervals, 10min timeout)
- Fetch dataset results
- Filter: Has email OR linkedin_url, AND has name + company
- Normalize to unified schema
- Return list of leads

**Fields to extract**:
- lead_name, headline_role, profile_url (LinkedIn), email, company
- source='Apollo', keyword from ICP config

### 2. `/app/backend/scrapers/yc_scraper.py`
**Function**: `scrape_yc_companies() -> List[Dict]`
- Use Selenium + undetected-chromedriver
- Navigate to ycombinator.com/companies
- Infinite scroll (configurable max scrolls)
- Extract company cards: name, batch, description, website
- **Note**: No person-level data - will be enriched in WF-2
- Return company-level leads

### 3. `/app/backend/scrapers/vibe_scraper.py`
**Function**: `scrape_vibe() -> List[Dict]`
- Selenium login (first run headless=False for CAPTCHA)
- Navigate to /leads dashboard
- Extract: name, company, role, email from table/cards
- Normalize and return

### 4. `/app/backend/scrapers/facebook_scraper.py`
**Function**: `scrape_facebook_leads() -> List[Dict]`
- SerpAPI search: `site:facebook.com "{niche}" "{location}" contact email`
- Parse organic results
- Return business page leads

### 5. `/app/backend/scrapers/producthunt_scraper.py`
**Function**: `scrape_producthunt() -> List[Dict]`
- GraphQL API query for recent launches (2026 filter)
- Extract: product name, founders (makers), launch_date
- Map founders to leads
- Return founder contacts

### 6. `/app/backend/scrapers/crunchbase_scraper.py`
**Function**: `scrape_crunchbase() -> List[Dict]`
- Use ScrapingBee API
- Search for funded startups (Series A, B, Seed)
- Extract: company, CEO/founder name, funding amount, date
- Return funded company leads

### 7. `/app/backend/scrapers/github_scraper.py`
**Function**: `scrape_github_trending() -> List[Dict]`
- Use github-trending-api or direct HTML parse
- Get trending repos + contributors
- Extract: repo owner, contributor emails (if public)
- Return developer leads

### 8. `/app/backend/scrapers/reddit_scraper.py`
**Function**: `scrape_reddit_leads() -> List[Dict]`
- PRAW API for r/SaaS, r/Entrepreneur, r/startups
- Filter posts with keywords: "looking for", "hiring", "beta", "dm me"
- Extract: author, post title, self_text, url
- Return founder/poster leads

### 9. `/app/backend/scrapers/indiehackers_scraper.py`
**Function**: `scrape_indiehackers() -> List[Dict]`
- Apify actor: jupri/indiehackers
- Trigger run, poll, fetch results
- Extract: founder name, company, revenue (if disclosed)
- Return bootstrapped founder leads

### 10. `/app/backend/scrapers/g2_capterra_scraper.py`
**Function**: `scrape_g2_capterra() -> List[Dict]`
- Use ScraperAPI or Scrape.do
- Search for negative reviews (1-2 stars)
- Extract: company name, reviewer role, complaint
- Return leads with validated pain points

## Priority 2: Enrichment Agents (Required for WF-2)

### 1. `/app/backend/enrichment/research_agent.py`
**Function**: `enrich_with_research(lead: Dict) -> Dict`
- SerpAPI search: `"{company}" recent news funding`
- If no LinkedIn: SerpAPI search `"{lead_name}" "{company}" site:linkedin.com`
- AI prompt: Summarize company, recent news, market challenges
- Return lead with: trigger_context, company_summary, market_challenges

### 2. `/app/backend/enrichment/persona_agent.py`
**Function**: `build_persona(lead: Dict) -> Dict`
- AI prompt: Build psychographic profile based on role, company, context
- Temperature: 0.3
- Return lead with: persona_desires, persona_fears, persona_pain_points, persona_mindset_summary

### 3. `/app/backend/enrichment/qualification_gate.py`
**Function**: `qualify_lead(lead: Dict) -> Dict`
- AI prompt: Score 7 gates (1-10 each)
  1. Intent to Buy (≥6)
  2. Pain Validated (≥6)
  3. Urgency/Timing (≥5)
  4. Decision-Maker Power (≥7)
  5. Low Resistance (≥5)
  6. Budget Indicators (≥5)
  7. Recent Activity (≥5)
- Temperature: 0.1 (strict classification)
- Logic:
  - All gates pass → HOT
  - 1-2 gates fail with 4-5 → WARM
  - 3+ gates fail OR any <4 → REJECTED
- Return lead with: all gate scores, lead_temperature, qualification_status, why_qualified

### 4. `/app/backend/enrichment/posts_scraper.py`
**Function**: `scrape_recent_posts(lead: Dict) -> Dict`
- SerpAPI: `"{lead_name}" site:linkedin.com/posts OR site:twitter.com`
- Extract top 3 snippets
- Calculate engagement_score (0-100)
- Return lead with: recent_post_1, recent_post_2, recent_post_3

### 5. `/app/backend/enrichment/icebreaker_agent.py`
**Function**: `generate_icebreaker(lead: Dict) -> Dict`
- AI prompt: Write ONE personalized opener (<25 words)
- Must reference specific detail (trigger_context or recent post)
- Temperature: 0.8 (creative)
- Return lead with: icebreaker

### 6. `/app/backend/enrichment/message_generator.py`
**Functions**:
- `generate_linkedin_message(lead: Dict) -> Dict`
  - AI prompt: LinkedIn connection note (≤280 chars)
  - Start with icebreaker, ask question or share insight
  - Return lead with: linkedin_intro

- `generate_email_message(lead: Dict) -> Dict`
  - AI prompt: Cold email subject (≤8 words) + body (≤80 words)
  - Temperature: 0.7
  - Return lead with: email_subject, email_body, ai_generated_outreach_msg (combined)

### 7. `/app/backend/scoring/receptiveness_scorer.py`
**Function**: `score_receptiveness(lead: Dict) -> Dict`
- AI prompt: Rate receptiveness to cold outreach (1-10)
- Format: "X/10 - one sentence justification"
- Temperature: 0.1
- Return lead with: ai_estimated_receptiveness

## Priority 3: Storage Layer

### 1. `/app/backend/storage/sheets.py`
Implement these functions:
- `append_lead(lead: Dict)` - Append to Master tab in exact column order
- `get_queued_leads()` - Return rows where ln_invite_status == 'queued'
- `update_lead_by_email(email: str, updates: Dict)`
- `update_lead_by_provider_id(provider_id: str, updates: Dict)`
- `get_lead_by_provider_id(provider_id: str) -> Dict`
- `append_to_tab(tab_name: str, row_list: List)`

Use Google Sheets API v4 with service account auth.

## Priority 4: Outreach (WF-3)

### 1. `/app/backend/workflows/wf3_outreach.py`
- Read queued leads from Sheets
- Check daily limits (MAX_LN_INVITES_PER_DAY, MAX_EMAILS_PER_DAY)
- Dedup check (LN_Sent_History tab)
- For each lead:
  - Get provider_id (if LinkedIn)
  - Send LinkedIn invite (or generate CSV for manual send)
  - Send cold email (Gmail API)
  - Log to PostgreSQL + Sheets
  - send_delay() between sends (0-7 minutes)

### 2. `/app/backend/outreach/linkedin_sender.py`
**Manual approach** (safest):
- `generate_linkedin_csv(leads: List[Dict]) -> str`
  - Export CSV: linkedin_url, message
  - User manually sends via LinkedIn
  
**OR Selenium approach** (risky but automated):
- `send_linkedin_invite(lead: Dict) -> bool`
  - Browser automation with delays
  - Risk: account ban

### 3. `/app/backend/outreach/email_sender.py`
- `send_email(lead: Dict) -> bool`
  - Gmail OAuth2 API
  - Construct MIME message
  - Send via API
  - Log to database

## Priority 5: Webhooks (WF-4, WF-5)

### 1. `/app/backend/listeners/webhook_server.py`
- FastAPI app with 2 POST routes
- Validate webhook signature (HMAC-SHA256)
- Dispatch to handlers

### 2. `/app/backend/listeners/connection_handler.py`
- Extract provider_id from payload
- Look up lead in Sheets
- Send follow-up DM (email body content)
- Log to database

### 3. `/app/backend/listeners/message_handler.py`
- Extract provider_id, message_body
- Get conversation history from PostgreSQL
- AI routing: classify reply (interested, not_now, not_a_fit, question, positive_intent)
- Generate AI response
- Actions: send_followup, escalate_to_human, mark_uninterested, book_meeting
- Update Sheets + database

### 4. `/app/backend/workflows/wf5_crm.py`
- `log_to_crm(lead: Dict, conversation: List[Dict])`
- AI generates CRM note (3 sentences)
- Suggest tags + deal_stage
- Upsert to PostgreSQL crm_contacts
- Update Sheets
- Send Telegram notification to sales team
- (Optional) Create Google Calendar event

## Testing Strategy

1. **Unit test each scraper**: Run individually, verify returns List[Dict]
2. **Test enrichment agents**: Use sample lead dict, verify AI responses
3. **Test WF-1**: Run `run_acquisition_workflow()`, check dedup
4. **Test WF-2**: Run with 3 test leads (1 contact-only, 1 should reject, 1 should qualify)
5. **Test WF-3**: Generate CSV, don't send yet (manual review first)
6. **Test webhook server**: Use curl to POST fake events

## Implementation Order

1. `storage/sheets.py` (foundation for all workflows)
2. Apollo scraper (fastest to implement, high-quality leads)
3. Research + Persona + Qualification agents (core enrichment)
4. Message generators (needed for WF-3)
5. WF-3 outreach (CSV generation first, then email sending)
6. Remaining scrapers in parallel
7. Webhook handlers last (only needed after outreach starts)

## Quick Win: MVP in 1 Day

**Minimum viable system:**
1. Apollo scraper only (skip other 9 sources)
2. Research + Qualification agents (skip persona, posts, icebreaker)
3. Template messages (skip AI generation)
4. CSV export only (skip email sending)

This gets you **qualified leads with contact info** ready for manual outreach.
