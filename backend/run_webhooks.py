#!/usr/bin/env python3
"""
WEBHOOK SERVER - Real-time Reply & Connection Handling

Runs WF-4 (Connection/Message Handling) + WF-5 (CRM/Scheduling)

This server must run continuously to handle:
- LinkedIn connection accepted events
- LinkedIn message received events

Usage:
    python run_webhooks.py
"""

import uvicorn
from listeners.webhook_server import app
import config
from storage.database import setup_database
from utils.logger import setup_logger

logger = setup_logger(__name__)

if __name__ == "__main__":
    # Setup database
    logger.info("Setting up database...")
    setup_database()
    
    logger.info("="*80)
    logger.info("🌐 WEBHOOK SERVER STARTING")
    logger.info("="*80)
    logger.info(f"Host: {config.WEBHOOK_HOST}")
    logger.info(f"Port: {config.WEBHOOK_PORT}")
    logger.info(f"\nEndpoints:")
    logger.info(f"  - POST /webhook/connection-accepted")
    logger.info(f"  - POST /webhook/linkedin-message")
    logger.info("\nPress Ctrl+C to exit\n")
    
    uvicorn.run(
        app, 
        host=config.WEBHOOK_HOST, 
        port=config.WEBHOOK_PORT,
        log_level="info"
    )
