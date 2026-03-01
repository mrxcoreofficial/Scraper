import psycopg2
from psycopg2 import pool
from psycopg2.extras import RealDictCursor
import config
from utils.logger import setup_logger
from typing import Optional, List, Dict, Any
from datetime import datetime
import json

logger = setup_logger(__name__)

# Connection pool
connection_pool = None

def init_pool():
    """
    Initialize PostgreSQL connection pool.
    """
    global connection_pool
    if connection_pool is None:
        try:
            connection_pool = psycopg2.pool.ThreadedConnectionPool(
                1,  # min connections
                20,  # max connections
                host=config.POSTGRES_HOST,
                port=config.POSTGRES_PORT,
                database=config.POSTGRES_DB,
                user=config.POSTGRES_USER,
                password=config.POSTGRES_PASSWORD
            )
            logger.info("PostgreSQL connection pool created")
        except Exception as e:
            logger.error(f"Failed to create PostgreSQL pool: {str(e)}")
            raise

def get_connection():
    """
    Get a connection from the pool.
    """
    if connection_pool is None:
        init_pool()
    return connection_pool.getconn()

def return_connection(conn):
    """
    Return a connection to the pool.
    """
    connection_pool.putconn(conn)

def setup_database():
    """
    Create all PostgreSQL tables if they don't exist.
    This is called once at system startup.
    """
    init_pool()
    conn = get_connection()
    
    try:
        cur = conn.cursor()
        
        # Table 1: LinkedIn Invite History
        cur.execute("""
            CREATE TABLE IF NOT EXISTS linkedin_invite_history (
                id SERIAL PRIMARY KEY,
                session_id VARCHAR(100),
                provider_id VARCHAR(200),
                lead_name VARCHAR(200),
                linkedin_url TEXT,
                icebreaker_msg TEXT,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                campaign_id VARCHAR(100),
                status VARCHAR(50) DEFAULT 'sent'
            )
        """)
        
        # Table 2: Mail Sent History
        cur.execute("""
            CREATE TABLE IF NOT EXISTS mail_sent_history (
                id SERIAL PRIMARY KEY,
                lead_name VARCHAR(200),
                email VARCHAR(255),
                subject TEXT,
                body TEXT,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                campaign_id VARCHAR(100),
                status VARCHAR(50) DEFAULT 'sent'
            )
        """)
        
        # Table 3: LinkedIn Message History
        cur.execute("""
            CREATE TABLE IF NOT EXISTS linkedin_message_history (
                id SERIAL PRIMARY KEY,
                provider_id VARCHAR(200),
                lead_name VARCHAR(200),
                message_count INTEGER DEFAULT 0,
                inbound_msg TEXT,
                ai_response TEXT,
                reply_category VARCHAR(50),
                replied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                campaign_id VARCHAR(100)
            )
        """)
        
        # Table 4: CRM Contacts
        cur.execute("""
            CREATE TABLE IF NOT EXISTS crm_contacts (
                id SERIAL PRIMARY KEY,
                lead_name VARCHAR(200),
                email VARCHAR(255) UNIQUE,
                linkedin_url TEXT,
                provider_id VARCHAR(200),
                company VARCHAR(200),
                status VARCHAR(50) DEFAULT 'discovery',
                notes TEXT,
                lead_source VARCHAR(100),
                deal_stage VARCHAR(50),
                tags TEXT[],
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create indices for faster lookups
        cur.execute("CREATE INDEX IF NOT EXISTS idx_provider_id ON linkedin_message_history(provider_id)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_crm_email ON crm_contacts(email)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_linkedin_invite_provider ON linkedin_invite_history(provider_id)")
        
        conn.commit()
        logger.info("Database setup complete - all tables created")
        
    except Exception as e:
        conn.rollback()
        logger.error(f"Database setup failed: {str(e)}")
        raise
    finally:
        cur.close()
        return_connection(conn)

# =============================================================================
# INSERT FUNCTIONS
# =============================================================================

def insert_linkedin_invite(session_id: str, provider_id: str, lead_name: str, 
                           linkedin_url: str, icebreaker_msg: str, 
                           campaign_id: str) -> bool:
    """
    Insert a LinkedIn invite record.
    """
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO linkedin_invite_history 
            (session_id, provider_id, lead_name, linkedin_url, icebreaker_msg, campaign_id)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (session_id, provider_id, lead_name, linkedin_url, icebreaker_msg, campaign_id)
        )
        conn.commit()
        logger.info(f"LinkedIn invite logged for {lead_name}")
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to insert LinkedIn invite: {str(e)}")
        return False
    finally:
        cur.close()
        return_connection(conn)

def insert_email_sent(lead_name: str, email: str, subject: str, 
                     body: str, campaign_id: str) -> bool:
    """
    Insert an email sent record.
    """
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO mail_sent_history 
            (lead_name, email, subject, body, campaign_id)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (lead_name, email, subject, body, campaign_id)
        )
        conn.commit()
        logger.info(f"Email logged for {lead_name}")
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to insert email record: {str(e)}")
        return False
    finally:
        cur.close()
        return_connection(conn)

def insert_linkedin_message(provider_id: str, lead_name: str, message_count: int,
                           inbound_msg: str, ai_response: str, 
                           reply_category: str, campaign_id: str) -> bool:
    """
    Insert a LinkedIn message exchange record.
    """
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO linkedin_message_history 
            (provider_id, lead_name, message_count, inbound_msg, ai_response, reply_category, campaign_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (provider_id, lead_name, message_count, inbound_msg, ai_response, reply_category, campaign_id)
        )
        conn.commit()
        logger.info(f"LinkedIn message exchange logged for {lead_name}")
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to insert LinkedIn message: {str(e)}")
        return False
    finally:
        cur.close()
        return_connection(conn)

def get_conversation_history(provider_id: str) -> List[Dict[str, Any]]:
    """
    Get all message exchanges for a provider_id, ordered by time.
    """
    conn = get_connection()
    try:
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            """
            SELECT * FROM linkedin_message_history 
            WHERE provider_id = %s 
            ORDER BY replied_at ASC
            """,
            (provider_id,)
        )
        results = cur.fetchall()
        return [dict(row) for row in results]
    except Exception as e:
        logger.error(f"Failed to get conversation history: {str(e)}")
        return []
    finally:
        cur.close()
        return_connection(conn)

def upsert_crm_contact(lead_name: str, email: str, linkedin_url: str, 
                      provider_id: str, company: str, status: str, 
                      notes: str, lead_source: str, deal_stage: str, 
                      tags: List[str]) -> bool:
    """
    Insert or update a CRM contact record.
    Uses ON CONFLICT to update if email already exists.
    """
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO crm_contacts 
            (lead_name, email, linkedin_url, provider_id, company, status, notes, lead_source, deal_stage, tags, updated_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (email) 
            DO UPDATE SET
                lead_name = EXCLUDED.lead_name,
                linkedin_url = EXCLUDED.linkedin_url,
                provider_id = EXCLUDED.provider_id,
                company = EXCLUDED.company,
                status = EXCLUDED.status,
                notes = crm_contacts.notes || '\n---\n' || EXCLUDED.notes,
                deal_stage = EXCLUDED.deal_stage,
                tags = EXCLUDED.tags,
                updated_at = EXCLUDED.updated_at
            """,
            (lead_name, email, linkedin_url, provider_id, company, status, notes, 
             lead_source, deal_stage, tags, datetime.utcnow())
        )
        conn.commit()
        logger.info(f"CRM contact upserted for {lead_name}")
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to upsert CRM contact: {str(e)}")
        return False
    finally:
        cur.close()
        return_connection(conn)

# Export database backup function
def export_backup(output_path: str = "/app/backend/database_backup.sql"):
    """
    Export PostgreSQL database to SQL file for GitHub backup.
    """
    import subprocess
    try:
        cmd = [
            "pg_dump",
            "-h", config.POSTGRES_HOST,
            "-p", str(config.POSTGRES_PORT),
            "-U", config.POSTGRES_USER,
            "-d", config.POSTGRES_DB,
            "-f", output_path
        ]
        
        env = {"PGPASSWORD": config.POSTGRES_PASSWORD}
        subprocess.run(cmd, env=env, check=True)
        logger.info(f"Database backup exported to {output_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to export database backup: {str(e)}")
        return False
