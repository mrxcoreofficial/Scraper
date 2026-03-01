# Autonomous B2B Outbound Lead Generation System

## 🎯 Overview

A fully autonomous B2B outbound system for **Software Development & AI Automation agencies** that:
- Scrapes leads from **10+ sources** (Apollo, Product Hunt, Crunchbase, GitHub, Reddit, IndieHackers, G2, Capterra, YC Companies, Vibe, Job Boards)
- Enriches leads with AI-powered research using **Nvidia MiniMax 2.5**
- Qualifies leads through **7-gate scoring system** (only hot, intentful, serious buyers)
- Generates personalized outreach messages
- Handles LinkedIn + Email campaigns
- Auto-responds to replies with AI
- Books meetings on Calendly
- Logs everything to CRM

## 🏗️ Architecture

### 5 Core Workflows

```
WF-1: Lead Acquisition (10 parallel scrapers)
    ↓
WF-2: AI Enrichment + Qualification (7-gate system)
    ↓
WF-3: Outreach Sender (LinkedIn + Email)
    ↓
WF-4: Connection & Reply Handling (Webhooks)
    ↓
WF-5: CRM Logging + Meeting Scheduling
```

### Technology Stack

- **AI**: Nvidia API + MiniMax 2.5 (via OpenAI-compatible endpoint)
- **Web Research**: SerpAPI
- **Scrapers**: Apify, Selenium, PRAW (Reddit), BeautifulSoup
- **Databases**: PostgreSQL (conversations) + Google Sheets (lead master DB)
- **Outreach**: Gmail API (OAuth2), Manual LinkedIn (to avoid bans)
- **Scheduling**: APScheduler (daily cron jobs)
- **Alerts**: Telegram Bot

## 📁 Project Structure

```
backend/
├── config.py                    # All environment configuration
├── main.py                      # Master orchestrator (WF1 → WF2 → WF3)
├── run_webhooks.py             # Webhook server (WF4 + WF5)
│
├── campaign_config/            # ✨ DYNAMIC ICP & OFFER FILES ✨
│   ├── ICP.json               # Target customer profile (editable)
│   └── OFFER.json             # Your services & value props (editable)
│
├── workflows/
│   ├── wf1_acquisition.py     # Lead scraping orchestration
│   ├── wf2_enrichment.py      # AI enrichment pipeline
│   ├── wf3_outreach.py        # Message sending
│   ├── wf4_reply_handler.py   # Webhook routing
│   └── wf5_crm.py             # CRM + Calendly integration
│
├── scrapers/
│   ├── apollo_scraper.py      # Apify Apollo scraper
│   ├── yc_scraper.py          # YC Companies (Selenium)
│   ├── vibe_scraper.py        # Vibe Prospecting (Selenium)
│   ├── facebook_scraper.py    # Facebook pages (SerpAPI)
│   ├── producthunt_scraper.py # Product Hunt API
│   ├── crunchbase_scraper.py  # Crunchbase (ScrapingBee)
│   ├── github_scraper.py      # GitHub trending repos
│   ├── reddit_scraper.py      # Reddit (PRAW)
│   ├── indiehackers_scraper.py # IndieHackers (Apify)
│   └── g2_capterra_scraper.py # G2/Capterra reviews
│
├── enrichment/
│   ├── research_agent.py      # SerpAPI + AI research
│   ├── persona_agent.py       # Psychographic profiling
│   ├── qualification_gate.py  # 7-gate scoring
│   ├── posts_scraper.py       # Recent social posts
│   ├── icebreaker_agent.py    # Personalized openers
│   └── message_generator.py   # LinkedIn + Email messages
│
├── scoring/
│   └── receptiveness_scorer.py # 1-10 receptiveness rating
│
├── outreach/
│   ├── linkedin_sender.py     # Manual LinkedIn helper
│   └── email_sender.py        # Gmail OAuth sender
│
├── listeners/
│   ├── webhook_server.py      # FastAPI webhook app
│   ├── connection_handler.py  # Auto-DM on connection
│   └── message_handler.py     # AI reply routing
│
├── storage/
│   ├── database.py            # PostgreSQL operations
│   └── sheets.py              # Google Sheets API
│
└── utils/
    ├── ai_client.py           # Nvidia MiniMax wrapper
    ├── serp_client.py         # SerpAPI wrapper
    ├── delays.py              # Human-like delays
    └── logger.py              # Logging setup
```

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
cd /app/backend
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.template` to `.env` and fill in your API keys:

```bash
cp .env.template .env
nano .env  # Add your keys
```

**Required Keys:**
- Nvidia API key (already provided)
- SerpAPI key
- Gmail OAuth credentials
- PostgreSQL connection
- Google Sheets service account JSON
- Telegram bot token
- Apify token (for Apollo + IndieHackers)
- ScrapingBee API key (for Crunchbase)
- Reddit API credentials (for PRAW)

### 3. Setup Databases

**PostgreSQL**: Install and create database:
```bash
sudo apt-get install postgresql
sudo -u postgres createdb outbound_leads
```

**Google Sheets**: Create a new sheet with these tabs:
- Master
- LN_Sent_History
- Email_Sent_History
- Warm_Leads
- Rejected
- Unresearched_Leads
- Unknown_Replies

### 4. Customize ICP & Offer

Edit these files to match YOUR agency:
```bash
nano campaign_config/ICP.json    # Your ideal customer profile
nano campaign_config/OFFER.json  # Your services & pricing
```

**These files drive the entire lead qualification system!**

### 5. Run Database Setup

```bash
python -c "from storage.database import setup_database; setup_database()"
```

### 6. Test Individual Components

```bash
# Test AI client
python -c "from utils.ai_client import ai_client; print(ai_client.generate('Say hello', temperature=0.7))"

# Test SerpAPI
python -c "from utils.serp_client import serp_client; print(serp_client.search('AI automation agencies', num_results=3))"
```

## 🎮 Running the System

### Daily Pipeline (WF1 → WF2 → WF3)

**Option 1: Scheduled (Mon-Fri 9 AM)**
```bash
python main.py
```

**Option 2: Run Now**
```bash
python main.py --run-now
```

### Webhook Server (WF4 + WF5)

**Must be running continuously:**
```bash
python run_webhooks.py
```

## 📊 Daily Limits (Editable in .env)

```
MAX_LN_INVITES_PER_DAY=30
MAX_EMAILS_PER_DAY=50
MAX_RESEARCH_CALLS_PER_DAY=500
```

## 🔥 Key Features

### 1. Dynamic ICP Configuration

The system reads `campaign_config/ICP.json` at runtime. Change your target:
- Industries (SaaS, FinTech, HealthTech, etc.)
- Company size (10-500 employees)
- Roles (CEO, CTO, VP Engineering, etc.)
- Buying signals (funding, hiring, product launches)
- Pain points to target

**No code changes needed!** Just update the JSON file.

### 2. 7-Gate Qualification System

Every lead passes through 7 gates:
1. **Intent to Buy** (≥6/10): Active vendor search signals
2. **Pain Validated** (≥6/10): Real, current problems (not theoretical)
3. **Urgency/Timing** (≥5/10): Reason to act now (funding, launch, deadline)
4. **Decision-Maker Power** (≥7/10): Can this person say yes?
5. **Low Resistance** (≥5/10): Easy to reach (active on social, not Fortune 500)
6. **Budget Indicators** (≥5/10): VC-backed, revenue signals, hiring budget roles
7. **Recent Activity** (≥5/10): Posted/engaged in last 30 days

**Rejection Rate: 70-80%** (only the best leads pass)

### 3. AI-Powered Enrichment

For each qualified lead:
- **Research Agent**: Company context, recent news, market challenges (SerpAPI + AI)
- **Persona Agent**: Psychographic profile (desires, fears, pain points, mindset)
- **Posts Scraper**: Recent LinkedIn/Twitter activity
- **Icebreaker Agent**: 25-word personalized opener
- **Message Generator**: LinkedIn invite + cold email (both under 80 words)
- **Receptiveness Scorer**: 1-10 rating with justification

### 4. Safe LinkedIn Approach

**We do NOT use automation APIs** (they cause bans). Instead:
- System generates CSV of qualified leads + messages
- You manually send invites (or use safe browser automation)
- System handles follow-up DMs + replies via webhooks

### 5. 10+ Lead Sources

**B2B Databases:**
- Apollo (via Apify)
- Vibe Prospecting (Selenium)

**Tech Founders:**
- Product Hunt (GraphQL API)
- GitHub Trending (repos + developers)
- IndieHackers (Apify)

**Funding/Growth Signals:**
- Crunchbase (ScrapingBee)
- YC Companies (Selenium)

**Intent Signals:**
- Reddit (r/SaaS, r/Entrepreneur, r/startups via PRAW)
- G2/Capterra reviews (ScraperAPI - complaints = buying intent)
- Job boards (hiring = growth = budget)

**Social Discovery:**
- Facebook business pages (SerpAPI)
- Twitter/X (via SerpAPI - avoids X's paid API)

## 🛡️ Error Handling

- **Per-lead failure isolation**: One lead fails → skip it, continue to next
- **Scraper resilience**: One source down → continue with others
- **AI retry logic**: 3 attempts with exponential backoff (2s → 4s → 8s)
- **Rate limit management**: Auto-delays between calls
- **Comprehensive logging**: All errors logged to `logs/outbound_system.log`

## 📈 Workflow Triggers

| Workflow | Trigger | Frequency |
|---|---|---|
| WF-1 | Cron (9 AM Mon-Fri) | Daily |
| WF-2 | Called by WF-1 | After acquisition |
| WF-3 | Called by WF-2 | After enrichment |
| WF-4 | Webhook (real-time) | Continuous |
| WF-5 | Called by WF-4 | On meeting intent |

## 🔧 Maintenance

### Weekly Tasks
- Review `Warm_Leads` tab (leads that scored 4-5 on 1-2 gates)
- Check `Unknown_Replies` tab (webhook events with no matching lead)
- Monitor API credit usage (SerpAPI, Apify, ScrapingBee)

### Monthly Tasks
- Update ICP.json if target customer changes
- Export database backup: `python -c "from storage.database import export_backup; export_backup()"`
- Review rejected leads for pattern analysis

## 🎯 Expected Results

**Daily Pipeline:**
- 100-300 raw leads scraped (10 sources)
- 20-60 leads pass qualification (70-80% rejection rate)
- 15-30 LinkedIn invites sent (within daily limit)
- 20-50 cold emails sent (within daily limit)

**Quality Metrics:**
- Only leads with **real buying intent** pass through
- All leads have **validated decision-maker authority**
- Messages are **personalized** (not templates)
- **Zero generic spray-and-pray** outreach

## 🚨 Important Notes

### LinkedIn Safety
- **DO NOT** use automation APIs (Phantombuster, etc.) - they get accounts banned
- Manual sending or safe browser automation only
- Respect 30 invites/day limit
- Use 0-7 minute delays between sends

### AI Rate Limits
- Nvidia API: ~60 requests/minute
- SerpAPI: 1 credit per search (~8 credits/lead)
- Budget for 500 research calls/day

### Database Backup
- PostgreSQL backup exported to `/app/backend/database_backup.sql`
- Commit to GitHub for version control
- Restore with: `psql -U postgres -d outbound_leads < database_backup.sql`

## 📞 Troubleshooting

**Issue: AI calls failing**
→ Check Nvidia API key in .env
→ Verify model name: `minimaxai/minimax-m2.5`

**Issue: No leads found**
→ Check API keys for scrapers (Apify, SerpAPI, etc.)
→ Review logs: `tail -f logs/outbound_system.log`

**Issue: PostgreSQL connection error**
→ Verify database exists: `psql -l`
→ Check credentials in .env

**Issue: Google Sheets not updating**
→ Verify service account has Editor access
→ Check GOOGLE_SHEET_ID in .env

## 🎓 Next Steps

1. **Week 1**: Run 10 leads/day, test all workflows
2. **Week 2**: Scale to 30 leads/day
3. **Week 3**: Add custom scraper for your specific niche
4. **Week 4**: Full automation at 50+ qualified leads/day

## 📝 License

Proprietary - For internal use only.

---

**Built with**: Python 3.11, FastAPI, PostgreSQL, MongoDB, Google Sheets, Nvidia MiniMax 2.5

**Author**: AI Automation Agency
**Version**: 1.0.0
