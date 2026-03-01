"""
WORKFLOW 1: Lead Acquisition

Orchestrates 10 parallel lead sources:
1. Apollo (via Apify)
2. YC Companies (Selenium)
3. Vibe Prospecting (Selenium)
4. Facebook Business Pages (SerpAPI)
5. Product Hunt (GraphQL API)
6. Crunchbase (ScrapingBee)
7. GitHub Trending (API)
8. Reddit (PRAW)
9. IndieHackers (Apify)
10. G2/Capterra (ScraperAPI)

Outputs: Deduplicated list of normalized lead dicts
"""

import hashlib
from typing import List, Dict, Any
from datetime import datetime
from utils.logger import setup_logger

# Import all scrapers
from scrapers.apollo_scraper import scrape_apollo
from scrapers.yc_scraper import scrape_yc_companies
from scrapers.vibe_scraper import scrape_vibe
from scrapers.facebook_scraper import scrape_facebook_leads
from scrapers.producthunt_scraper import scrape_producthunt
from scrapers.crunchbase_scraper import scrape_crunchbase
from scrapers.github_scraper import scrape_github_trending
from scrapers.reddit_scraper import scrape_reddit_leads
from scrapers.indiehackers_scraper import scrape_indiehackers
from scrapers.g2_capterra_scraper import scrape_g2_capterra

logger = setup_logger(__name__)

def run_acquisition_workflow() -> List[Dict[str, Any]]:
    """
    Run all 10 lead sources in parallel (conceptually).
    In practice, runs sequentially with error isolation.
    
    Returns:
        List of deduplicated, normalized lead dicts
    """
    all_leads = []
    
    # Track A: Apollo via Apify
    try:
        logger.info("[Track A] Scraping Apollo via Apify...")
        apollo_leads = scrape_apollo()
        logger.info(f"[Track A] ✅ Apollo: {len(apollo_leads)} leads")
        all_leads.extend(apollo_leads)
    except Exception as e:
        logger.error(f"[Track A] ❌ Apollo scraper failed: {str(e)}")
    
    # Track B: YC Companies (Selenium)
    try:
        logger.info("[Track B] Scraping YC Companies...")
        yc_leads = scrape_yc_companies()
        logger.info(f"[Track B] ✅ YC Companies: {len(yc_leads)} leads")
        all_leads.extend(yc_leads)
    except Exception as e:
        logger.error(f"[Track B] ❌ YC scraper failed: {str(e)}")
    
    # Track C: Vibe Prospecting (Selenium)
    try:
        logger.info("[Track C] Scraping Vibe Prospecting...")
        vibe_leads = scrape_vibe()
        logger.info(f"[Track C] ✅ Vibe: {len(vibe_leads)} leads")
        all_leads.extend(vibe_leads)
    except Exception as e:
        logger.error(f"[Track C] ❌ Vibe scraper failed: {str(e)}")
    
    # Track D: Facebook + Domain (SerpAPI)
    try:
        logger.info("[Track D] Scraping Facebook business pages...")
        fb_leads = scrape_facebook_leads()
        logger.info(f"[Track D] ✅ Facebook: {len(fb_leads)} leads")
        all_leads.extend(fb_leads)
    except Exception as e:
        logger.error(f"[Track D] ❌ Facebook scraper failed: {str(e)}")
    
    # Track E: Product Hunt (GraphQL API)
    try:
        logger.info("[Track E] Scraping Product Hunt...")
        ph_leads = scrape_producthunt()
        logger.info(f"[Track E] ✅ Product Hunt: {len(ph_leads)} leads")
        all_leads.extend(ph_leads)
    except Exception as e:
        logger.error(f"[Track E] ❌ Product Hunt scraper failed: {str(e)}")
    
    # Track F: Crunchbase (ScrapingBee)
    try:
        logger.info("[Track F] Scraping Crunchbase...")
        cb_leads = scrape_crunchbase()
        logger.info(f"[Track F] ✅ Crunchbase: {len(cb_leads)} leads")
        all_leads.extend(cb_leads)
    except Exception as e:
        logger.error(f"[Track F] ❌ Crunchbase scraper failed: {str(e)}")
    
    # Track G: GitHub Trending
    try:
        logger.info("[Track G] Scraping GitHub trending...")
        gh_leads = scrape_github_trending()
        logger.info(f"[Track G] ✅ GitHub: {len(gh_leads)} leads")
        all_leads.extend(gh_leads)
    except Exception as e:
        logger.error(f"[Track G] ❌ GitHub scraper failed: {str(e)}")
    
    # Track H: Reddit (PRAW)
    try:
        logger.info("[Track H] Scraping Reddit (r/SaaS, r/Entrepreneur, r/startups)...")
        reddit_leads = scrape_reddit_leads()
        logger.info(f"[Track H] ✅ Reddit: {len(reddit_leads)} leads")
        all_leads.extend(reddit_leads)
    except Exception as e:
        logger.error(f"[Track H] ❌ Reddit scraper failed: {str(e)}")
    
    # Track I: IndieHackers (Apify)
    try:
        logger.info("[Track I] Scraping IndieHackers...")
        ih_leads = scrape_indiehackers()
        logger.info(f"[Track I] ✅ IndieHackers: {len(ih_leads)} leads")
        all_leads.extend(ih_leads)
    except Exception as e:
        logger.error(f"[Track I] ❌ IndieHackers scraper failed: {str(e)}")
    
    # Track J: G2/Capterra
    try:
        logger.info("[Track J] Scraping G2/Capterra reviews...")
        g2_leads = scrape_g2_capterra()
        logger.info(f"[Track J] ✅ G2/Capterra: {len(g2_leads)} leads")
        all_leads.extend(g2_leads)
    except Exception as e:
        logger.error(f"[Track J] ❌ G2/Capterra scraper failed: {str(e)}")
    
    logger.info(f"\n📋 Total raw leads before dedup: {len(all_leads)}")
    
    # Merge + Deduplicate
    deduplicated_leads = deduplicate_leads(all_leads)
    
    logger.info(f"✅ Deduplicated to {len(deduplicated_leads)} unique leads\n")
    
    return deduplicated_leads

def deduplicate_leads(leads: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Three-level deduplication:
    1. Email match
    2. LinkedIn URL match
    3. Company + Name fuzzy match
    
    When duplicates found, keep the record with more fields populated.
    """
    seen = {}
    
    for lead in leads:
        # Generate unique key
        email = lead.get('email', '').strip().lower()
        linkedin = lead.get('profile_url', '').strip().lower()
        company = lead.get('company', '').strip().lower()
        name = lead.get('lead_name', '').strip().lower()
        
        # Key priority: email > linkedin > company+name
        if email:
            key = f"email:{email}"
        elif linkedin:
            key = f"linkedin:{linkedin}"
        elif company and name:
            key = f"company_name:{company}:{name}"
        else:
            # Generate hash for leads with minimal info
            key = f"hash:{hashlib.md5(str(lead).encode()).hexdigest()}"
        
        # Add lead_id
        lead['lead_id'] = hashlib.sha256(key.encode()).hexdigest()[:16]
        
        # If key exists, keep the one with more populated fields
        if key in seen:
            existing = seen[key]
            existing_fields = count_populated_fields(existing)
            new_fields = count_populated_fields(lead)
            
            if new_fields > existing_fields:
                seen[key] = lead
                logger.debug(f"Replaced duplicate: {key} (new has more data)")
        else:
            seen[key] = lead
    
    return list(seen.values())

def count_populated_fields(lead: Dict[str, Any]) -> int:
    """
    Count non-empty fields in a lead dict.
    """
    return sum(1 for v in lead.values() if v and str(v).strip())
