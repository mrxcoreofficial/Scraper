"""
TODO: Webhook Server (FastAPI)

Implementation:
1. FastAPI app with 2 POST routes
2. HMAC-SHA256 signature validation
3. Background task processing
4. Dispatch to handlers

Routes:
- POST /webhook/connection-accepted
- POST /webhook/linkedin-message
"""

from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
import hmac
import hashlib
import config
from utils.logger import setup_logger

# Import handlers
from listeners.connection_handler import handle_connection_accepted
from listeners.message_handler import handle_message_received

logger = setup_logger(__name__)

app = FastAPI(title="B2B Outbound Webhook Server")

def verify_signature(payload: bytes, signature: str) -> bool:
    """
    Verify Unipile webhook signature.
    """
    # TODO: Implement signature verification
    # expected = hmac.new(
    #     config.UNIPILE_WEBHOOK_SECRET.encode(),
    #     payload,
    #     hashlib.sha256
    # ).hexdigest()
    # return hmac.compare_digest(expected, signature)
    return True  # Stub: Skip verification for now

@app.post("/webhook/connection-accepted")
async def connection_accepted_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Handle LinkedIn connection accepted event.
    """
    # TODO: Implement full webhook handler
    logger.info("Connection accepted webhook received")
    
    payload = await request.body()
    # signature = request.headers.get('X-Unipile-Signature', '')
    # 
    # if not verify_signature(payload, signature):
    #     raise HTTPException(status_code=401, detail="Invalid signature")
    
    data = await request.json()
    provider_id = data.get('provider_id', '')
    conversation_id = data.get('conversation_id', '')
    
    # Process in background
    background_tasks.add_task(handle_connection_accepted, provider_id, conversation_id)
    
    return {"status": "ok"}

@app.post("/webhook/linkedin-message")
async def message_received_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Handle LinkedIn message received event.
    """
    # TODO: Implement full webhook handler
    logger.info("LinkedIn message webhook received")
    
    payload = await request.body()
    data = await request.json()
    
    provider_id = data.get('provider_id', '')
    message_body = data.get('message_body', '')
    conversation_id = data.get('conversation_id', '')
    
    # Process in background
    background_tasks.add_task(handle_message_received, provider_id, message_body, conversation_id)
    
    return {"status": "ok"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "webhook_server"}
