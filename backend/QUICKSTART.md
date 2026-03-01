# 🚀 Quick Start Guide - B2B Outbound System

## ⚡ Get Running in 30 Minutes

### Step 1: Configure API Keys (5 min)

Copy the template and add your keys:
```bash
cd /app/backend
cp .env.template .env
nano .env
```

**Minimum required for testing:**
- `NVIDIA_API_KEY` (already provided: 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)
- `SERPAPI_KEY` (get free at serpapi.com - 100 searches/month free)
- `POSTGRES_PASSWORD` (set your own)

**Optional (add later):**
- Apify, ScrapingBee, Reddit, Product Hunt, Gmail, etc.

### Step 2: Install PostgreSQL (5 min)

```bash
# Install PostgreSQL
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib

# Create database
sudo -u postgres psql -c "CREATE DATABASE outbound_leads;"
sudo -u postgres psql -c "CREATE USER your_user WITH PASSWORD 'your_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE outbound_leads TO your_user;"

# Update .env with your credentials
```

### Step 3: Setup Database Tables (1 min)

```bash
cd /app/backend
python3 -c "from storage.database import setup_database; setup_database()"
```

Expected output: "Database setup complete - all tables created"

### Step 4: Test AI Integration (2 min)

```bash
python3 -c "from utils.ai_client import ai_client; print(ai_client.generate('Say hello in one sentence', temperature=0.7))"
```

Should return a greeting from MiniMax 2.5.

### Step 5: Test SerpAPI (2 min)

```bash
python3 -c "from utils.serp_client import serp_client; results = serp_client.search('AI automation agencies', num_results=3); print(f'Found {len(results)} results')"
```

Should return 3 search results.

### Step 6: Customize Your ICP & Offer (10 min)

Edit these files to match YOUR agency:

```bash
nano campaign_config/ICP.json    # Your ideal customer profile
nano campaign_config/OFFER.json  # Your services & pricing
```

**Critical fields in ICP.json:**
- `industries` - What industries do you target?
- `roles` - What job titles do you sell to?
- `buying_signals` - What triggers make a lead hot?
- `apollo_keywords` - What searches to run on Apollo?

**Critical fields in OFFER.json:**
- `services.core_offerings` - What do you actually sell?
- `value_propositions` - Your unique value
- `case_studies` - Proof that you deliver results

### Step 7: Run Your First Pipeline (5 min)

```bash
python3 main.py --run-now
```

**What happens:**
1. Scrapes leads from 10 sources (most are stubs, will add TODO warnings)
2. Enriches with AI (research, persona, qualification)
3. Generates personalized messages
4. Exports LinkedIn CSV for manual sending

**Expected output:**
- Warnings: "Scraper X not yet implemented" (that's normal)
- At least 1-2 leads processed (depending on which scrapers you've implemented)
- CSV generated: `/app/backend/linkedin_outreach_YYYYMMDD_HHMMSS.csv`

---

## 🎯 Implementation Priority

You now have the **complete system architecture**. Here's the recommended order to implement the TODO stubs:

### Phase 1: MVP (1-2 days) - Get First Qualified Leads

**Priority: CRITICAL**

1. **Apollo Scraper** (`scrapers/apollo_scraper.py`)
   - Highest quality B2B leads
   - Use Apify REST API
   - See implementation guide in file

2. **Google Sheets Storage** (`storage/sheets.py`)
   - Required for all workflows
   - Implement: `append_lead()`, `get_queued_leads()`
   - Use Google Service Account

3. **Research Agent** (`enrichment/research_agent.py`)
   - SerpAPI + AI summarization
   - Required for qualification

4. **Qualification Gate** (`enrichment/qualification_gate.py`)
   - 7-gate scoring system
   - Critical for lead quality

5. **Message Generators** (`enrichment/message_generator.py`)
   - LinkedIn + Email message creation
   - Uses icebreaker + persona

**Test:** Run pipeline with Apollo only → Should output 20-50 qualified leads with messages

### Phase 2: Scale Scraping (3-4 days) - Add More Lead Sources

**Priority: HIGH**

6. **Reddit Scraper** (`scrapers/reddit_scraper.py`) - PRAW API, easy to implement
7. **Product Hunt Scraper** (`scrapers/producthunt_scraper.py`) - GraphQL API
8. **YC Companies Scraper** (`scrapers/yc_scraper.py`) - Selenium
9. **Crunchbase Scraper** (`scrapers/crunchbase_scraper.py`) - ScrapingBee

**Test:** Run pipeline → Should output 100-300 raw leads, 30-80 qualified

### Phase 3: Outreach & Engagement (2-3 days)

**Priority: MEDIUM**

10. **Email Sender** (`outreach/email_sender.py`) - Gmail OAuth2
11. **Persona Agent** (`enrichment/persona_agent.py`) - Better message personalization
12. **Posts Scraper** (`enrichment/posts_scraper.py`) - Social engagement signals
13. **Icebreaker Agent** (`enrichment/icebreaker_agent.py`) - Personalized openers

**Test:** Run WF-3 → Should send 20-50 cold emails automatically

### Phase 4: Reply Handling (3-4 days)

**Priority: LOW (only needed after outreach starts)

**

14. **Webhook Server** (`listeners/webhook_server.py`) - FastAPI + signature validation
15. **Connection Handler** (`listeners/connection_handler.py`) - Auto-DM
16. **Message Handler** (`listeners/message_handler.py`) - AI reply routing
17. **CRM Logging** (`workflows/wf5_crm.py`) - Meeting intent tracking

### Phase 5: Nice-to-Have Sources (1-2 days)

**Priority: OPTIONAL**

18. **GitHub Scraper** (`scrapers/github_scraper.py`)
19. **IndieHackers Scraper** (`scrapers/indiehackers_scraper.py`)
20. **G2/Capterra Scraper** (`scrapers/g2_capterra_scraper.py`)
21. **Vibe Prospecting** (`scrapers/vibe_scraper.py`)
22. **Facebook Scraper** (`scrapers/facebook_scraper.py`)

---

## 📊 What You Have Now

✅ **Complete System Architecture**
- 10 scraper stubs with implementation guides
- 6 enrichment agent stubs with AI prompts
- 5 workflow orchestrators
- Database setup (PostgreSQL + Google Sheets)
- Webhook server skeleton

✅ **Working Infrastructure**
- AI client (Nvidia MiniMax 2.5)
- SerpAPI client
- PostgreSQL connection pool
- Logging system
- Delay utilities (rate limiting)

✅ **Configuration Management**
- Dynamic ICP/Offer files (edit without code changes)
- Environment variables (.env)
- Editable daily limits

✅ **Documentation**
- README.md (system overview)
- IMPLEMENTATION_GUIDE.md (detailed specs)
- QUICKSTART.md (this file)
- Inline code comments with TODO markers

---

## 🧪 Testing Individual Components

### Test a Scraper

```bash
python3 -c "from scrapers.apollo_scraper import scrape_apollo; leads = scrape_apollo(); print(f'Scraped {len(leads)} leads')"
```

### Test an Enrichment Agent

```bash
python3 <<EOF
from enrichment.research_agent import enrich_with_research

test_lead = {
    'lead_name': 'John Doe',
    'company': 'Acme Corp',
    'headline_role': 'CTO',
    'profile_url': '',
    'email': 'john@acme.com'
}

enriched = enrich_with_research(test_lead)
print('Trigger Context:', enriched.get('trigger_context', ''))
EOF
```

### Test Qualification Gate

```bash
python3 <<EOF
from enrichment.qualification_gate import qualify_lead

test_lead = {
    'lead_name': 'Jane Smith',
    'headline_role': 'CEO',
    'company': 'TechStartup',
    'trigger_context': 'Just raised Series A, hiring engineers',
    'persona_pain_points': 'Scaling challenges'
}

qualified = qualify_lead(test_lead)
print('Temperature:', qualified.get('lead_temperature'))
print('Status:', qualified.get('qualification_status'))
EOF
```

---

## 🔧 Troubleshooting

### Issue: "NVIDIA_API_KEY not configured"
→ Check .env file, make sure key is present and no quotes

### Issue: "SerpAPI key not configured"
→ Sign up at serpapi.com, copy API key to .env

### Issue: "PostgreSQL connection failed"
→ Check if PostgreSQL is running: `sudo systemctl status postgresql`
→ Verify credentials in .env match your setup

### Issue: "Module not found"
→ Install dependencies: `pip install -r requirements.txt`

### Issue: "Google Sheets permission denied"
→ Create service account, share sheet with service account email

### Issue: "All scrapers returning empty"
→ Normal if you haven't implemented them yet
→ Start with Apollo scraper (highest priority)

---

## 📈 Expected Results (After Full Implementation)

**Daily Pipeline (1 hour runtime):**
- 100-300 raw leads scraped
- 30-80 qualified leads (70-80% rejection rate)
- 20-50 outreach messages generated
- All logged to Google Sheets + PostgreSQL

**Quality Metrics:**
- Only leads with **real buying intent**
- All leads have **decision-maker authority**
- Messages are **highly personalized** (not templates)
- Zero generic spray-and-pray

**Lead Sources Breakdown:**
- Apollo: 40-60 leads (highest quality)
- Reddit: 20-30 leads (high intent)
- Product Hunt: 15-25 leads (tech-savvy founders)
- YC Companies: 20-40 leads (VC-backed)
- Crunchbase: 15-25 leads (recently funded)
- Others: 10-50 leads combined

---

## 🎓 Learning Path

### Day 1: Foundation
- Understand system architecture (read README.md)
- Setup PostgreSQL + .env
- Test AI client + SerpAPI

### Day 2-3: First Scraper
- Implement Apollo scraper
- Test WF-1 (acquisition)
- Verify deduplication works

### Day 4-5: Enrichment Pipeline
- Implement Research Agent
- Implement Qualification Gate
- Test WF-2 (enrichment)

### Day 6-7: Message Generation
- Implement Message Generators
- Test full WF-1 → WF-2 → WF-3 pipeline
- Review generated LinkedIn CSV

### Week 2: Scale
- Add Reddit, Product Hunt, YC scrapers
- Run daily pipeline
- Monitor quality metrics

### Week 3: Automation
- Implement Email Sender
- Setup webhook server
- Test reply handling

### Week 4: Optimization
- Add remaining scrapers
- Fine-tune qualification gates
- Analyze rejection patterns

---

## 💡 Pro Tips

1. **Start Small**: Implement Apollo scraper only first, verify end-to-end works
2. **Test Often**: Run pipeline after each new scraper to verify it integrates correctly
3. **Monitor Quality**: Check `why_qualified` field to understand what makes leads pass
4. **Iterate ICP**: If rejection rate is too high (>90%), loosen gate thresholds
5. **Manual Review**: Check `Warm_Leads` tab weekly for marginally-failed leads
6. **Daily Limits**: Start with 10 invites/day, scale up weekly
7. **CSV First**: Don't automate LinkedIn until you've tested messages manually
8. **Backup Often**: Run `export_backup()` weekly, commit to GitHub

---

## 📞 Need Help?

Check these files:
- **README.md** - System overview
- **IMPLEMENTATION_GUIDE.md** - Detailed implementation specs for each module
- **Inline code comments** - Every TODO stub has implementation outline

Remember: This is a **complete architecture** with **clear implementation paths**. You're not starting from scratch - you're filling in well-documented TODOs.

**Good luck building! 🚀**
