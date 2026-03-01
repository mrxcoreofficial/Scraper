"""
WORKFLOW 2: AI Enrichment + Qualification

For each lead from WF-1:
1. Check if lead has rich data (skip contact-only leads)
2. Research Agent (Step 4a)
3. Persona Agent (Step 4b)
4. Qualification Gate (Step 4c) - 7 gates
5. If HOT: Recent Posts (Step 4d), Icebreaker (4e), Messages (5a+5b), Receptiveness (6)
6. Write to Google Sheets

Outputs: List of qualified HOT leads ready for outreach
"""

from typing import List, Dict, Any
from utils.logger import setup_logger
from utils.delays import human_delay

# Import enrichment agents
from enrichment.research_agent import enrich_with_research
from enrichment.persona_agent import build_persona
from enrichment.qualification_gate import qualify_lead
from enrichment.posts_scraper import scrape_recent_posts
from enrichment.icebreaker_agent import generate_icebreaker
from enrichment.message_generator import generate_linkedin_message, generate_email_message
from scoring.receptiveness_scorer import score_receptiveness

# Import storage
from storage.sheets import append_lead, append_to_tab

logger = setup_logger(__name__)

def run_enrichment_workflow(raw_leads: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Enrich and qualify all leads.
    
    Returns:
        List of HOT qualified leads
    """
    qualified_leads = []
    warm_leads = []
    rejected_leads = []
    unresearched_leads = []
    
    for idx, lead in enumerate(raw_leads, 1):
        lead_name = lead.get('lead_name', lead.get('company', 'Unknown'))
        logger.info(f"\n[{idx}/{len(raw_leads)}] Processing: {lead_name}")
        
        try:
            # Step 0: Rich data check
            if not has_rich_data(lead):
                logger.info(f"  → Contact-only lead, auto-approving as Unresearched")
                lead['qualification_status'] = 'auto_approved'
                lead['lead_temperature'] = 'Unresearched'
                lead['why_qualified'] = 'Contact-only lead - auto-approved, pending enrichment'
                unresearched_leads.append(lead)
                append_to_tab('Unresearched_Leads', lead)
                continue
            
            # Step 4a: Research Agent
            logger.info(f"  [4a] Research Agent...")
            lead = enrich_with_research(lead)
            human_delay(1, 3)
            
            # Step 4b: Persona Agent
            logger.info(f"  [4b] Persona Agent...")
            lead = build_persona(lead)
            human_delay(1, 3)
            
            # Step 4c: Qualification Gate (7 gates)
            logger.info(f"  [4c] Qualification Gate (7 gates)...")
            lead = qualify_lead(lead)
            human_delay(0.5, 1.5)
            
            temperature = lead.get('lead_temperature', 'Rejected')
            logger.info(f"  → Temperature: {temperature}")
            
            if temperature == 'Rejected':
                rejected_leads.append(lead)
                append_to_tab('Rejected', lead)
                logger.info(f"  ❌ REJECTED: {lead.get('why_qualified', 'Failed gates')}")
                continue
            
            if temperature == 'Warm':
                warm_leads.append(lead)
                append_to_tab('Warm_Leads', lead)
                logger.info(f"  ⚠️ WARM: Review manually later")
                continue
            
            # HOT LEAD - Continue enrichment
            logger.info(f"  ✅ HOT LEAD - Full enrichment...")
            
            # Step 4d: Recent Posts
            logger.info(f"  [4d] Scraping recent posts...")
            lead = scrape_recent_posts(lead)
            human_delay(1, 2)
            
            # Step 4e: Icebreaker
            logger.info(f"  [4e] Generating icebreaker...")
            lead = generate_icebreaker(lead)
            human_delay(1, 2)
            
            # Step 5a: LinkedIn Message
            logger.info(f"  [5a] Generating LinkedIn message...")
            lead = generate_linkedin_message(lead)
            human_delay(1, 2)
            
            # Step 5b: Email Message
            logger.info(f"  [5b] Generating cold email...")
            lead = generate_email_message(lead)
            human_delay(1, 2)
            
            # Step 6: Receptiveness Score
            logger.info(f"  [6] Scoring receptiveness...")
            lead = score_receptiveness(lead)
            human_delay(0.5, 1)
            
            # Set statuses for WF-3
            lead['ln_invite_status'] = 'queued'
            lead['email_status'] = 'queued'
            lead['message_count'] = 0
            
            # Write to Master sheet
            logger.info(f"  💾 Writing to Master sheet...")
            append_lead(lead)
            human_delay(2, 5)  # Sheets API rate limit
            
            qualified_leads.append(lead)
            logger.info(f"  ✅ QUALIFIED & READY FOR OUTREACH")
            
        except Exception as e:
            logger.error(f"  ❌ Enrichment failed for {lead_name}: {str(e)}")
            continue
    
    # Summary
    logger.info("\n" + "="*80)
    logger.info("📊 ENRICHMENT SUMMARY")
    logger.info("="*80)
    logger.info(f"  Total processed: {len(raw_leads)}")
    logger.info(f"  🔥 HOT (qualified): {len(qualified_leads)}")
    logger.info(f"  🔶 WARM (review): {len(warm_leads)}")
    logger.info(f"  ❌ REJECTED: {len(rejected_leads)}")
    logger.info(f"  ❓ UNRESEARCHED: {len(unresearched_leads)}")
    logger.info(f"  Rejection rate: {len(rejected_leads)/len(raw_leads)*100:.1f}%")
    
    return qualified_leads

def has_rich_data(lead: Dict[str, Any]) -> bool:
    """
    Check if lead has enough data to enrich.
    
    Contact-only leads (just name/email/linkedin) are auto-approved but skipped.
    """
    # Check for any of these enrichment-worthy fields
    has_context = bool(lead.get('trigger_context'))
    has_yc_desc = bool(lead.get('yc_description'))
    has_posts = any([
        lead.get('recent_post_1'),
        lead.get('recent_post_2'),
        lead.get('recent_post_3')
    ])
    has_company_info = bool(lead.get('company_summary')) or bool(lead.get('headline_role'))
    
    return any([has_context, has_yc_desc, has_posts, has_company_info])
