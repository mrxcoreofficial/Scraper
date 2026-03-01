"""
TODO: Message Generator (Step 5a + 5b)

Implementation:
Two functions:
1. generate_linkedin_message(): Connection note (≤280 chars)
2. generate_email_message(): Subject (≤8 words) + Body (≤80 words)

Both use icebreaker + persona + offer context.
Temperature: 0.7-0.8 (creative)
"""

from typing import Dict, Any
from utils.ai_client import ai_client
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

def generate_linkedin_message(lead: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate LinkedIn connection request note.
    
    Args:
        lead: Lead dict with icebreaker, persona_desires
    
    Returns:
        Lead with linkedin_intro field
    """
    # TODO: Implement LinkedIn message generator
    logger.warning(f"LinkedIn message generator not yet implemented for {lead.get('lead_name', 'Unknown')}")
    
    # Stub
    icebreaker = lead.get('icebreaker', '')
    lead['linkedin_intro'] = f"{icebreaker} Would love to connect and share ideas."
    
    return lead
    
    # Implementation:
    # icebreaker = lead.get('icebreaker', '')
    # desires = lead.get('persona_desires', '')
    # name = lead.get('lead_name', '').split()[0]  # First name
    # 
    # prompt = f"""
    # Write a LinkedIn connection request note.
    # 
    # Icebreaker: {icebreaker}
    # Their goals: {desires}
    # 
    # Rules:
    # - Maximum 280 characters (LinkedIn hard limit)
    # - Start with the icebreaker
    # - Ask a question OR share relevant insight
    # - Sound human, not templated
    # - No pitch
    # 
    # Return ONLY the message, nothing else.
    # """
    # 
    # message = ai_client.generate(prompt, temperature=0.8)
    # message = message.strip()[:280]  # Enforce limit
    # 
    # lead['linkedin_intro'] = message
    # return lead

def generate_email_message(lead: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate cold email (subject + body).
    
    Args:
        lead: Lead dict with icebreaker, persona_pain_points, company
    
    Returns:
        Lead with email_subject, email_body, ai_generated_outreach_msg
    """
    # TODO: Implement email message generator
    logger.warning(f"Email message generator not yet implemented for {lead.get('lead_name', 'Unknown')}")
    
    # Stub
    lead['email_subject'] = f"Quick question about {lead.get('company', 'your company')}"
    lead['email_body'] = f"Hi {lead.get('lead_name', 'there')},\n\n{lead.get('icebreaker', '')}\n\nWorth a quick call?\n\nBest,\n[Your Name]"
    
    # Combined format
    lead['ai_generated_outreach_msg'] = f"{lead['linkedin_intro']}\n---\nsubject: {lead['email_subject']}\n{lead['email_body']}"
    
    return lead
    
    # Implementation:
    # icebreaker = lead.get('icebreaker', '')
    # pain = lead.get('persona_pain_points', '')
    # company = lead.get('company', '')
    # name = lead.get('lead_name', '').split()[0]
    # 
    # offer = config.load_offer_config()
    # value_props = offer.get('value_propositions', [])
    # 
    # prompt = f"""
    # Write a cold email to a B2B decision-maker.
    # 
    # To: {name} at {company}
    # Context: {icebreaker}
    # Their pain: {pain}
    # 
    # Our value: {value_props[0] if value_props else 'Custom software + AI automation'}
    # 
    # Rules:
    # - Subject: Under 8 words, curiosity-driven (no "Quick question" or "Following up")
    # - Body: Under 80 words
    # - First line personalizes with trigger context
    # - Soft CTA only ("Worth a quick look?")
    # - No attachments, no links in first email
    # 
    # Return JSON:
    # {{
    #   "subject": "...",
    #   "body": "..."
    # }}
    # """
    # 
    # response = ai_client.generate(prompt, temperature=0.7, expect_json=True)
    # 
    # subject = response.get('subject', '').strip()[:100]
    # body = response.get('body', '').strip()
    # 
    # lead['email_subject'] = subject
    # lead['email_body'] = body
    # 
    # # Combined format for sheets
    # linkedin_msg = lead.get('linkedin_intro', '')
    # lead['ai_generated_outreach_msg'] = f"{linkedin_msg}\n---\nsubject: {subject}\n{body}"
    # 
    # return lead
