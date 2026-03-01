"""
TODO: Icebreaker Agent (Step 4e)

Implementation:
1. AI prompt: Write ONE personalized opener (<25 words)
2. Must reference specific detail (trigger_context or recent post)
3. Curious tone, not salesy
4. Temperature: 0.8 (creative)
5. Return lead with: icebreaker
"""

from typing import Dict, Any
from utils.ai_client import ai_client
from utils.logger import setup_logger

logger = setup_logger(__name__)

def generate_icebreaker(lead: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate a personalized icebreaker line.
    
    Args:
        lead: Lead dict with trigger_context, persona_pain_points, recent_post_1
    
    Returns:
        Lead with icebreaker field
    """
    # TODO: Implement icebreaker agent
    logger.warning(f"Icebreaker agent not yet implemented for {lead.get('lead_name', 'Unknown')}")
    
    # Stub
    lead['icebreaker'] = f"Saw your work at {lead.get('company', 'your company')} - curious about your approach."
    
    return lead
    
    # Implementation:
    # trigger = lead.get('trigger_context', '')
    # pain = lead.get('persona_pain_points', '')
    # post = lead.get('recent_post_1', '')
    # company = lead.get('company', '')
    # 
    # prompt = f"""
    # Write ONE icebreaker line for a LinkedIn connection request.
    # 
    # Context:
    # - Company: {company}
    # - Recent trigger: {trigger}
    # - Pain points: {pain}
    # - Recent post: {post}
    # 
    # Rules:
    # - Under 25 words
    # - Reference something SPECIFIC (not "I came across your profile")
    # - Curious, peer-to-peer tone (not salesy)
    # - No pitch
    # 
    # Good examples:
    # "Saw your take on AI agents for sales - we're building similar for enrichment."
    # "Congrats on the Series A. Curious how you're scaling outbound without an SDR army."
    # 
    # Return ONLY the icebreaker line, nothing else.
    # """
    # 
    # icebreaker = ai_client.generate(prompt, temperature=0.8)
    # icebreaker = icebreaker.strip()[:150]  # Hard limit
    # 
    # lead['icebreaker'] = icebreaker
    # return lead
