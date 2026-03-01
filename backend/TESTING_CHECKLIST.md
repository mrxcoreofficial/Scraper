# 🧪 Testing Checklist - B2B Outbound System

## Pre-Flight Checks

Before running the full pipeline, verify each component works in isolation.

---

## ✅ Infrastructure Tests

### 1. Environment Configuration
```bash
# Verify .env file exists
cat /app/backend/.env | grep NVIDIA_API_KEY

# Check if key is set
python3 -c "import config; print('Nvidia Key:', config.NVIDIA_API_KEY[:20] + '...')"
```
**Expected**: Should print first 20 chars of your API key

### 2. PostgreSQL Connection
```bash
# Test database connection
python3 -c "from storage.database import init_pool, get_connection; init_pool(); conn = get_connection(); print('PostgreSQL connected:', conn.closed == 0)"
```
**Expected**: "PostgreSQL connected: True"

### 3. Database Tables Created
```bash
# Verify all 4 tables exist
python3 -c "from storage.database import setup_database; setup_database()"
```
**Expected**: "Database setup complete - all tables created"

### 4. AI Client (Nvidia MiniMax)
```bash
# Test AI generation
python3 -c "from utils.ai_client import ai_client; result = ai_client.generate('Say hello', temperature=0.7); print('AI Response:', result)"
```
**Expected**: Should return a greeting (e.g., "Hello! How can I assist you today?")

### 5. SerpAPI Client
```bash
# Test web search
python3 -c "from utils.serp_client import serp_client; results = serp_client.search('AI automation agencies', num_results=3); print(f'Found {len(results)} results'); print('First result:', results[0].get('title', 'N/A') if results else 'No results')"
```
**Expected**: "Found 3 results" + title of first result

---

## ✅ Scraper Tests (Unit Tests)

### Apollo Scraper
```bash
python3 <<EOF
from scrapers.apollo_scraper import scrape_apollo
leads = scrape_apollo()
print(f"Apollo scraped: {len(leads)} leads")
if leads:
    print("Sample lead:", leads[0].get('lead_name', 'N/A'), '-', leads[0].get('company', 'N/A'))
EOF
```
**Expected**: 
- If implemented: 20-50 leads
- If stub: "Apollo scraper not yet implemented"

### Reddit Scraper
```bash
python3 -c "from scrapers.reddit_scraper import scrape_reddit_leads; leads = scrape_reddit_leads(); print(f'Reddit: {len(leads)} leads')"
```

### Product Hunt Scraper
```bash
python3 -c "from scrapers.producthunt_scraper import scrape_producthunt; leads = scrape_producthunt(); print(f'Product Hunt: {len(leads)} leads')"
```

### YC Companies Scraper
```bash
python3 -c "from scrapers.yc_scraper import scrape_yc_companies; leads = scrape_yc_companies(max_scrolls=5); print(f'YC: {len(leads)} leads')"
```

---

## ✅ Enrichment Agent Tests

### Research Agent
```bash
python3 <<EOF
from enrichment.research_agent import enrich_with_research

test_lead = {
    'lead_name': 'Elon Musk',
    'company': 'Tesla',
    'headline_role': 'CEO',
    'profile_url': 'https://linkedin.com/in/elonmusk',
    'email': 'elon@tesla.com'
}

enriched = enrich_with_research(test_lead)
print('Trigger Context:', enriched.get('trigger_context', 'NOT SET'))
print('Company Summary:', enriched.get('company_summary', 'NOT SET'))
EOF
```
**Expected**: 
- If implemented: Real summary of Tesla + recent news
- If stub: "[TODO: AI research]"

### Qualification Gate
```bash
python3 <<EOF
from enrichment.qualification_gate import qualify_lead

test_lead = {
    'lead_name': 'Jane Doe',
    'headline_role': 'CEO',
    'company': 'FastGrowth Inc',
    'trigger_context': 'Just raised $10M Series A, hiring 20 engineers',
    'persona_pain_points': 'Manual workflows slowing growth',
    'email': 'jane@fastgrowth.com'
}

qualified = qualify_lead(test_lead)
print('Temperature:', qualified.get('lead_temperature'))
print('Status:', qualified.get('qualification_status'))
print('Intent Score:', qualified.get('intent_score'))
print('Authority Score:', qualified.get('authority_score'))
EOF
```
**Expected**:
- Temperature: "Hot" (for this strong lead)
- Status: "QUALIFIED"
- Scores: Most gates should be 6-9

### Icebreaker Generator
```bash
python3 <<EOF
from enrichment.icebreaker_agent import generate_icebreaker

test_lead = {
    'lead_name': 'John Smith',
    'company': 'TechCorp',
    'trigger_context': 'Recently launched AI chatbot for customer support',
    'persona_pain_points': 'High support volume, slow response times'
}

enriched = generate_icebreaker(test_lead)
print('Icebreaker:', enriched.get('icebreaker'))
print('Length:', len(enriched.get('icebreaker', '')), 'characters')
EOF
```
**Expected**: Under 25 words, references specific detail (AI chatbot or support)

### Message Generator
```bash
python3 <<EOF
from enrichment.message_generator import generate_linkedin_message, generate_email_message

test_lead = {
    'lead_name': 'Sarah Johnson',
    'company': 'Innovate LLC',
    'icebreaker': 'Saw your post about scaling challenges with manual workflows.',
    'persona_desires': 'Automate repetitive tasks to focus on strategic work'
}

linkedin = generate_linkedin_message(test_lead)
email = generate_email_message(linkedin)

print('LinkedIn Message:', linkedin.get('linkedin_intro'))
print('LinkedIn Length:', len(linkedin.get('linkedin_intro', '')))
print('---')
print('Email Subject:', email.get('email_subject'))
print('Email Body:', email.get('email_body'))
EOF
```
**Expected**:
- LinkedIn: ≤280 chars
- Email subject: ≤8 words
- Email body: ≤80 words

---

## ✅ Workflow Integration Tests

### Workflow 1: Acquisition (Scraping)
```bash
python3 -c "from workflows.wf1_acquisition import run_acquisition_workflow; leads = run_acquisition_workflow(); print(f'Total leads acquired: {len(leads)}'); print(f'First 3 sources: {[l.get(\"source\") for l in leads[:3]]}')"
```
**Expected**:
- If all scrapers implemented: 100-300 leads
- If stubs: Warnings for each unimplemented scraper
- Should see deduplication working

### Workflow 2: Enrichment (AI Processing)
```bash
python3 <<EOF
from workflows.wf2_enrichment import run_enrichment_workflow

# Create 3 test leads
test_leads = [
    {
        'lead_name': 'Alice Founder',
        'company': 'StartupCo',
        'headline_role': 'CEO',
        'email': 'alice@startupcorp.com',
        'trigger_context': 'Raised $5M, hiring engineers',
        'source': 'Test'
    },
    {
        'lead_name': 'Bob VP',
        'company': 'BigCorp',
        'headline_role': 'VP Engineering',
        'email': 'bob@bigcorp.com',
        'source': 'Test'
    },
    {
        'lead_name': 'Charlie',
        'email': 'charlie@example.com',
        'source': 'Test'
    }
]

qualified = run_enrichment_workflow(test_leads)
print(f'Qualified: {len(qualified)} out of {len(test_leads)}')
for lead in qualified:
    print(f'  - {lead["lead_name"]}: {lead.get("lead_temperature")}')
EOF
```
**Expected**:
- Lead 1 (Alice): Should qualify as HOT (has rich data + buying signals)
- Lead 2 (Bob): Might be WARM (needs more context)
- Lead 3 (Charlie): Auto-approved as Unresearched (contact-only)

### Workflow 3: Outreach
```bash
python3 <<EOF
from workflows.wf3_outreach import run_outreach_workflow

test_leads = [{
    'lead_name': 'Test Lead',
    'email': 'test@example.com',
    'profile_url': 'https://linkedin.com/in/testuser',
    'company': 'TestCo',
    'linkedin_intro': 'Saw your post about AI automation. Would love to connect!',
    'email_subject': 'Quick question about your tech stack',
    'email_body': 'Hi there,\\n\\nSaw you're building something interesting. Worth a chat?',
    'ai_generated_outreach_msg': 'LinkedIn msg here\\n---\\nsubject: Email subject\\nEmail body here'
}]

stats = run_outreach_workflow(test_leads)
print('LinkedIn sent:', stats['linkedin_sent'])
print('Emails sent:', stats['emails_sent'])
EOF
```
**Expected**: CSV file generated (LinkedIn invites for manual sending)

---

## ✅ End-to-End Pipeline Test

### Full Pipeline (WF1 → WF2 → WF3)
```bash
python3 main.py --run-now
```

**What to look for:**
1. **Acquisition Phase**:
   - "Acquired X deduplicated leads"
   - Warnings for unimplemented scrapers (normal)

2. **Enrichment Phase**:
   - Each lead shows: [4a] Research, [4b] Persona, [4c] Qualification
   - Some leads marked HOT, WARM, or REJECTED
   - "Qualified X hot leads"

3. **Outreach Phase**:
   - CSV generated: `/app/backend/linkedin_outreach_YYYYMMDD_HHMMSS.csv`
   - "Sent X LinkedIn invites, Y emails"

4. **Final Summary**:
   - Raw leads scraped: X
   - Qualified leads: Y
   - Rejection rate: ~70-80%

**Success Criteria:**
- At least 1 lead processed end-to-end
- No unhandled exceptions
- CSV file created

---

## ✅ Google Sheets Integration Test

### Sheets Write Test
```bash
python3 <<EOF
from storage.sheets import append_lead
from datetime import datetime

test_lead = {
    'date_discovered': datetime.now().strftime('%Y-%m-%d'),
    'lead_name': 'Test User',
    'headline_role': 'CEO',
    'profile_url': 'https://linkedin.com/in/test',
    'email': 'test@example.com',
    'company': 'TestCo',
    'source': 'Test',
    'lead_temperature': 'Hot',
    'qualification_status': 'QUALIFIED'
}

success = append_lead(test_lead)
print('Sheets append:', 'SUCCESS' if success else 'FAILED (or not implemented)')
EOF
```
**Expected**: Check Google Sheet Master tab for new row

### Sheets Read Test
```bash
python3 -c "from storage.sheets import get_queued_leads; leads = get_queued_leads(); print(f'Queued leads: {len(leads)}')"
```

---

## ✅ Database Tests

### Insert LinkedIn Invite
```bash
python3 <<EOF
from storage.database import insert_linkedin_invite
import config

success = insert_linkedin_invite(
    session_id=config.SESSION_ID,
    provider_id='test123',
    lead_name='Test Lead',
    linkedin_url='https://linkedin.com/in/test',
    icebreaker_msg='Test icebreaker',
    campaign_id=config.CAMPAIGN_ID
)
print('Insert success:', success)
EOF
```

### Query Conversation History
```bash
python3 -c "from storage.database import get_conversation_history; history = get_conversation_history('test123'); print(f'Messages: {len(history)}')"
```

---

## ✅ Webhook Server Test

### Start Webhook Server
```bash
# Terminal 1
python3 run_webhooks.py
```

### Test Webhook Endpoint
```bash
# Terminal 2
curl -X POST http://localhost:8080/health
```
**Expected**: `{"status": "healthy", "service": "webhook_server"}`

### Test Connection Webhook
```bash
curl -X POST http://localhost:8080/webhook/connection-accepted \
  -H "Content-Type: application/json" \
  -d '{"provider_id": "test123", "conversation_id": "conv456"}'
```
**Expected**: `{"status": "ok"}`

---

## 🎯 Acceptance Criteria

### ✅ System is READY when:

1. **Infrastructure**:
   - [x] PostgreSQL connected
   - [x] All 4 tables created
   - [x] AI client working (Nvidia MiniMax)
   - [x] SerpAPI working

2. **Minimum Viable Scrapers**:
   - [x] At least 1 scraper implemented (Apollo recommended)
   - [x] Returns normalized lead dicts
   - [x] Deduplication working

3. **Enrichment Pipeline**:
   - [x] Research agent working (SerpAPI + AI)
   - [x] Qualification gate scoring 7 gates
   - [x] Message generator creating LinkedIn + Email

4. **Workflows**:
   - [x] WF-1 runs without errors
   - [x] WF-2 enriches leads
   - [x] WF-3 generates outreach CSV

5. **Data Flow**:
   - [x] Leads written to Google Sheets OR local CSV
   - [x] PostgreSQL logging working
   - [x] No unhandled exceptions

### ✅ System is PRODUCTION-READY when:

6. **Multiple Scrapers**:
   - [x] 3+ scrapers implemented
   - [x] 50+ raw leads per run

7. **Quality Control**:
   - [x] Rejection rate 70-80%
   - [x] All qualified leads have personalized messages
   - [x] No generic templates

8. **Outreach**:
   - [x] Email sender working (Gmail API)
   - [x] Daily limits enforced
   - [x] Send delays working (0-7 min)

9. **Reply Handling**:
   - [x] Webhook server running
   - [x] Connection handler working
   - [x] Message handler classifying replies
   - [x] CRM logging working

10. **Monitoring**:
    - [x] Logs written to file
    - [x] Telegram alerts configured
    - [x] Database backup automated

---

## 🐛 Common Issues & Fixes

### "ModuleNotFoundError"
```bash
pip install -r /app/backend/requirements.txt
```

### "PostgreSQL connection refused"
```bash
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### "Google Sheets permission denied"
1. Create service account in Google Cloud Console
2. Download JSON key
3. Add to .env as GOOGLE_SERVICE_ACCOUNT_JSON
4. Share Google Sheet with service account email

### "SerpAPI no results"
- Check API key in .env
- Verify credit balance at serpapi.com
- Try different search query

### "AI generation failed"
- Verify Nvidia API key is correct
- Check if key has credits
- Test with simple prompt first

### "No leads scraped"
- Normal if scrapers not implemented yet
- Check logs for specific errors
- Implement Apollo scraper first (highest quality)

---

## 📊 Test Results Log

Use this to track your testing progress:

```
Date: ____________

INFRASTRUCTURE:
[ ] PostgreSQL connected
[ ] AI client working
[ ] SerpAPI working

SCRAPERS IMPLEMENTED:
[ ] Apollo
[ ] Reddit
[ ] Product Hunt
[ ] YC Companies
[ ] Crunchbase
[ ] GitHub
[ ] IndieHackers
[ ] G2/Capterra
[ ] Vibe
[ ] Facebook

ENRICHMENT AGENTS:
[ ] Research Agent
[ ] Persona Agent
[ ] Qualification Gate
[ ] Posts Scraper
[ ] Icebreaker Agent
[ ] Message Generator

WORKFLOWS:
[ ] WF-1 (Acquisition)
[ ] WF-2 (Enrichment)
[ ] WF-3 (Outreach)
[ ] WF-4 (Reply Handling)
[ ] WF-5 (CRM Logging)

INTEGRATIONS:
[ ] Google Sheets
[ ] PostgreSQL logging
[ ] Gmail sending
[ ] Telegram alerts
[ ] Webhook server

METRICS FROM LAST RUN:
- Raw leads scraped: _____
- Qualified leads: _____
- Rejection rate: _____%
- LinkedIn CSV generated: [ ]
- Emails sent: _____
- No errors: [ ]

NOTES:
_________________________________
_________________________________
_________________________________
```

---

**Ready to start testing? Begin with the Pre-Flight Checks! 🚀**
