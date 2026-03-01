#!/usr/bin/env python3
"""
MAIN ORCHESTRATOR - Autonomous B2B Outbound System

Runs the daily pipeline:
1. WF-1: Lead Acquisition (10 sources)
2. WF-2: AI Enrichment + Qualification
3. WF-3: Outreach Sender

Usage:
    python main.py              # Scheduled run (9 AM Mon-Fri)
    python main.py --run-now    # Run immediately
"""

import sys
import argparse
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from storage.database import setup_database
from workflows.wf1_acquisition import run_acquisition_workflow
from workflows.wf2_enrichment import run_enrichment_workflow
from workflows.wf3_outreach import run_outreach_workflow
from utils.logger import setup_logger

logger = setup_logger(__name__)

def run_daily_pipeline():
    """
    Execute the full daily pipeline: WF1 → WF2 → WF3
    """
    start_time = datetime.now()
    logger.info("="*80)
    logger.info(f"STARTING DAILY PIPELINE - {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("="*80)
    
    try:
        # WORKFLOW 1: Lead Acquisition
        logger.info("\n🔍 WORKFLOW 1: Lead Acquisition (10 sources)")
        logger.info("-" * 80)
        raw_leads = run_acquisition_workflow()
        logger.info(f"✅ Acquired {len(raw_leads)} deduplicated leads")
        
        if not raw_leads:
            logger.warning("No leads acquired. Pipeline stopped.")
            return
        
        # WORKFLOW 2: AI Enrichment + Qualification
        logger.info("\n🧠 WORKFLOW 2: AI Enrichment + Qualification")
        logger.info("-" * 80)
        qualified_leads = run_enrichment_workflow(raw_leads)
        logger.info(f"✅ Qualified {len(qualified_leads)} hot leads (rejection rate: {100 - (len(qualified_leads)/len(raw_leads)*100):.1f}%)")
        
        if not qualified_leads:
            logger.warning("No qualified leads. Pipeline stopped.")
            return
        
        # WORKFLOW 3: Outreach Sender
        logger.info("\n📧 WORKFLOW 3: Outreach Sender")
        logger.info("-" * 80)
        sent_stats = run_outreach_workflow(qualified_leads)
        logger.info(f"✅ Sent {sent_stats['linkedin_sent']} LinkedIn invites, {sent_stats['emails_sent']} emails")
        
        # Pipeline summary
        duration = (datetime.now() - start_time).total_seconds() / 60
        logger.info("\n" + "="*80)
        logger.info(f"PIPELINE COMPLETE - Duration: {duration:.1f} minutes")
        logger.info("="*80)
        logger.info(f"📊 Summary:")
        logger.info(f"   - Raw leads scraped: {len(raw_leads)}")
        logger.info(f"   - Qualified leads: {len(qualified_leads)}")
        logger.info(f"   - LinkedIn invites sent: {sent_stats['linkedin_sent']}")
        logger.info(f"   - Emails sent: {sent_stats['emails_sent']}")
        logger.info(f"   - Rejection rate: {100 - (len(qualified_leads)/len(raw_leads)*100):.1f}%")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {str(e)}", exc_info=True)
        raise

def main():
    """
    Main entry point.
    """
    parser = argparse.ArgumentParser(description='Autonomous B2B Outbound System')
    parser.add_argument('--run-now', action='store_true', 
                       help='Run pipeline immediately (skip schedule)')
    args = parser.parse_args()
    
    # Setup database on first run
    logger.info("Setting up database...")
    setup_database()
    
    if args.run_now:
        # Run immediately
        logger.info("Running pipeline NOW (--run-now flag)")
        run_daily_pipeline()
    else:
        # Schedule for Mon-Fri at 9 AM
        scheduler = BlockingScheduler()
        scheduler.add_job(
            run_daily_pipeline,
            CronTrigger(day_of_week='mon-fri', hour=9, minute=0),
            id='daily_pipeline',
            name='Daily Lead Generation Pipeline',
            replace_existing=True
        )
        
        logger.info("\n" + "="*80)
        logger.info("📅 SCHEDULER STARTED - Pipeline runs Mon-Fri at 9:00 AM")
        logger.info("="*80)
        logger.info("Press Ctrl+C to exit\n")
        
        try:
            scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            logger.info("Scheduler stopped by user")

if __name__ == "__main__":
    main()
