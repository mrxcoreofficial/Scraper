"""
TODO: Qualification Gate (Step 4c)

Implementation:
1. AI prompt: Score 7 gates (1-10 each) with evidence
2. Gates:
   - Intent to Buy (≥6)
   - Pain Validated (≥6)
   - Urgency/Timing (≥5)
   - Decision-Maker Power (≥7)
   - Low Resistance (≥5)
   - Budget Indicators (≥5)
   - Recent Activity (≥5)
3. Temperature: 0.1 (strict)
4. Logic:
   - All gates pass → HOT
   - 1-2 gates fail with 4-5 → WARM
   - 3+ gates fail OR any <4 → REJECTED
5. Return lead with: gate scores, temperature, qualification_status, why_qualified
"""

from typing import Dict, Any
from utils.ai_client import ai_client
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

def qualify_lead(lead: Dict[str, Any]) -> Dict[str, Any]:
    """
    7-gate qualification scoring.
    
    Args:
        lead: Enriched lead dict
    
    Returns:
        Lead with qualification scores and temperature
    """
    # TODO: Implement qualification gate
    logger.warning(f"Qualification gate not yet implemented for {lead.get('lead_name', 'Unknown')}")
    
    # Stub: Auto-pass for testing (change to realistic scoring later)
    lead['intent_score'] = 7
    lead['pain_score'] = 7
    lead['urgency_score'] = 6
    lead['authority_score'] = 8
    lead['resistance_score'] = 4  # Lower is better
    lead['budget_score'] = 6
    lead['activity_score'] = 6
    lead['lead_temperature'] = 'Hot'
    lead['qualification_status'] = 'QUALIFIED'
    lead['why_qualified'] = '[TODO: Auto-generated from gate signals]'
    
    return lead
    
    # Real implementation:
    # icp = config.load_icp_config()
    # offer = config.load_offer_config()
    # 
    # prompt = f"""
    # You are a STRICT B2B lead qualification analyst. Your job is to REJECT leads that will waste time.
    # 
    # Score this lead on 7 gates (1-10). Be harsh. Most leads should fail.
    # 
    # LEAD DATA:
    # Name: {lead.get('lead_name')}
    # Role: {lead.get('headline_role')}
    # Company: {lead.get('company')}
    # Trigger: {lead.get('trigger_context')}
    # Persona: {lead.get('persona_pain_points')}
    # 
    # ICP: {icp.get('industries')}, {icp.get('roles')}
    # 
    # GATES (be strict, reject most):
    # 1. INTENT TO BUY (≥6): Active vendor search, RFP, comparison posts, "looking for" (NOT just interest)
    # 2. PAIN VALIDATED (≥6): Real current pain (complaints, bottlenecks), NOT theoretical
    # 3. URGENCY/TIMING (≥5): Reason to act NOW (funding, launch, deadline, crisis)
    # 4. DECISION-MAKER POWER (≥7): Can say YES (CEO, CTO, VP, Founder, <50 employees)
    # 5. LOW RESISTANCE (≥5): Easy to reach (active LinkedIn, not Fortune 500)
    # 6. BUDGET INDICATORS (≥5): VC-backed, revenue signals, hiring budget roles
    # 7. RECENT ACTIVITY (≥5): Posted/engaged in last 30 days
    # 
    # Return JSON:
    # {{
    #   "gate_1_intent": {{"score": X, "signal": "one sentence evidence"}},
    #   "gate_2_pain": {{"score": X, "signal": "..."}},
    #   "gate_3_urgency": {{"score": X, "signal": "..."}},
    #   "gate_4_authority": {{"score": X, "signal": "..."}},
    #   "gate_5_resistance": {{"score": X, "signal": "..."}},
    #   "gate_6_budget": {{"score": X, "signal": "..."}},
    #   "gate_7_activity": {{"score": X, "signal": "..."}},
    #   "verdict": "QUALIFIED/WARM/REJECTED",
    #   "rejection_reason": "If rejected, why"
    # }}
    # """
    # 
    # response = ai_client.generate(prompt, temperature=0.1, expect_json=True)
    # 
    # # Extract scores
    # scores = {
    #     'intent_score': response.get('gate_1_intent', {}).get('score', 0),
    #     'pain_score': response.get('gate_2_pain', {}).get('score', 0),
    #     'urgency_score': response.get('gate_3_urgency', {}).get('score', 0),
    #     'authority_score': response.get('gate_4_authority', {}).get('score', 0),
    #     'resistance_score': response.get('gate_5_resistance', {}).get('score', 0),
    #     'budget_score': response.get('gate_6_budget', {}).get('score', 0),
    #     'activity_score': response.get('gate_7_activity', {}).get('score', 0)
    # }
    # 
    # # Thresholds
    # thresholds = [6, 6, 5, 7, 5, 5, 5]
    # gate_keys = ['intent_score', 'pain_score', 'urgency_score', 'authority_score', 'resistance_score', 'budget_score', 'activity_score']
    # 
    # failed_gates = 0
    # marginal_fails = 0
    # 
    # for key, threshold in zip(gate_keys, thresholds):
    #     score = scores[key]
    #     if score < threshold:
    #         failed_gates += 1
    #         if score >= 4:
    #             marginal_fails += 1
    # 
    # # Decision logic
    # if failed_gates == 0:
    #     temperature = 'Hot'
    #     status = 'QUALIFIED'
    # elif failed_gates <= 2 and marginal_fails == failed_gates:
    #     temperature = 'Warm'
    #     status = 'WARM'
    # else:
    #     temperature = 'Rejected'
    #     status = 'REJECTED'
    # 
    # # Build why_qualified from signals
    # if status == 'QUALIFIED':
    #     signals = [response.get(f'gate_{i}_...', {}).get('signal', '') for i in range(1, 8)]
    #     why_qualified = ' | '.join(signals)
    # else:
    #     why_qualified = response.get('rejection_reason', '')
    # 
    # lead.update(scores)
    # lead['lead_temperature'] = temperature
    # lead['qualification_status'] = status
    # lead['why_qualified'] = why_qualified
    # 
    # return lead
