"""
TODO: Research Agent (Step 4a)

Implementation:
1. SerpAPI search: "{company}" recent news funding
2. If no LinkedIn URL: search "{lead_name}" "{company}" site:linkedin.com
3. AI prompt: Summarize company, recent news, market challenges (<100 words)
4. Temperature: 0.2 (factual)
5. Return lead with: trigger_context, company_summary, market_challenges
"""

from typing import Dict, Any
from utils.serp_client import serp_client
from utils.ai_client import ai_client
from utils.logger import setup_logger

logger = setup_logger(__name__)

def enrich_with_research(lead: Dict[str, Any]) -> Dict[str, Any]:
    """
    Enrich lead with company research and recent news.
    
    Args:
        lead: Lead dict with company, headline_role, profile_url
    
    Returns:
        Lead dict with trigger_context, company_summary, market_challenges
    """
    # TODO: Implement research agent
    logger.warning(f"Research agent not yet implemented for {lead.get('lead_name', 'Unknown')}")
    
    # Stub: Return lead unchanged
    lead['trigger_context'] = "[TODO: AI research]"
    lead['company_summary'] = "[TODO: Company description]"
    lead['market_challenges'] = "[TODO: Market challenges]"
    
    return lead
    
    # Implementation:
    # company = lead.get('company', '')
    # lead_name = lead.get('lead_name', '')
    # 
    # # Search 1: Company news
    # news_results = serp_client.search(f'"{company}" recent news funding', num_results=5)
    # news_snippets = [r.get('snippet', '') for r in news_results]
    # 
    # # Search 2: LinkedIn profile (if missing)
    # if not lead.get('profile_url'):
    #     linkedin_url = serp_client.search_linkedin(lead_name, company)
    #     lead['profile_url'] = linkedin_url
    # 
    # # AI summarization
    # prompt = f"""
    # You are a B2B sales research assistant. Summarize the following:
    # 
    # Company: {company}
    # Role: {lead.get('headline_role', '')}
    # Recent news: {' '.join(news_snippets)}
    # 
    # Provide:
    # 1. One-sentence company description
    # 2. Recent news/funding events (if any)
    # 3. Likely current challenges or priorities
    # 
    # Keep under 100 words total. Be specific, not generic.
    # """
    # 
    # response = ai_client.generate(prompt, temperature=0.2)
    # 
    # # Parse response into fields
    # lead['trigger_context'] = response  # Full summary
    # lead['company_summary'] = extract_first_sentence(response)
    # lead['market_challenges'] = extract_challenges(response)
    # 
    # return lead
