import os
import json
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# =============================================================================
# AI CONFIGURATION
# =============================================================================
NVIDIA_API_KEY = os.environ.get('NVIDIA_API_KEY', '')
MINIMAX_MODEL = os.environ.get('MINIMAX_MODEL', 'minimaxai/minimax-m2.5')
NVIDIA_BASE_URL = os.environ.get('NVIDIA_BASE_URL', 'https://build.nvidia.com/minimaxai/minimax-m2.5/api/openai/v1')

# =============================================================================
# LEAD SOURCES
# =============================================================================
SERPAPI_KEY = os.environ.get('SERPAPI_KEY', '')
APIFY_TOKEN = os.environ.get('APIFY_TOKEN', '')
APOLLO_ACTOR_ID = os.environ.get('APOLLO_ACTOR_ID', '')

PRODUCT_HUNT_CLIENT_ID = os.environ.get('PRODUCT_HUNT_CLIENT_ID', '')
PRODUCT_HUNT_CLIENT_SECRET = os.environ.get('PRODUCT_HUNT_CLIENT_SECRET', '')
PRODUCT_HUNT_ACCESS_TOKEN = os.environ.get('PRODUCT_HUNT_ACCESS_TOKEN', '')

SCRAPING_BEE_API_KEY = os.environ.get('SCRAPING_BEE_API_KEY', '')

REDDIT_CLIENT_ID = os.environ.get('REDDIT_CLIENT_ID', '')
REDDIT_CLIENT_SECRET = os.environ.get('REDDIT_CLIENT_SECRET', '')
REDDIT_USER_AGENT = os.environ.get('REDDIT_USER_AGENT', 'LeadScraperBot/1.0')

INDIEHACKERS_ACTOR_ID = os.environ.get('INDIEHACKERS_ACTOR_ID', 'jupri/indiehackers')
SCRAPERAPI_KEY = os.environ.get('SCRAPERAPI_KEY', '')

VIBE_USERNAME = os.environ.get('VIBE_USERNAME', '')
VIBE_PASSWORD = os.environ.get('VIBE_PASSWORD', '')

LINKEDIN_EMAIL = os.environ.get('LINKEDIN_EMAIL', '')
LINKEDIN_PASSWORD = os.environ.get('LINKEDIN_PASSWORD', '')

# =============================================================================
# EMAIL CONFIGURATION
# =============================================================================
GMAIL_OAUTH_CLIENT_ID = os.environ.get('GMAIL_OAUTH_CLIENT_ID', '')
GMAIL_OAUTH_CLIENT_SECRET = os.environ.get('GMAIL_OAUTH_CLIENT_SECRET', '')
GMAIL_REFRESH_TOKEN = os.environ.get('GMAIL_REFRESH_TOKEN', '')
SENDER_EMAIL = os.environ.get('SENDER_EMAIL', '')

# =============================================================================
# DATABASES
# =============================================================================
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

POSTGRES_HOST = os.environ.get('POSTGRES_HOST', 'localhost')
POSTGRES_PORT = int(os.environ.get('POSTGRES_PORT', 5432))
POSTGRES_DB = os.environ.get('POSTGRES_DB', 'outbound_leads')
POSTGRES_USER = os.environ.get('POSTGRES_USER', 'postgres')
POSTGRES_PASSWORD = os.environ.get('POSTGRES_PASSWORD', '')

# Google Sheets
try:
    GOOGLE_SERVICE_ACCOUNT_JSON = json.loads(os.environ.get('GOOGLE_SERVICE_ACCOUNT_JSON', '{}'))
except:
    GOOGLE_SERVICE_ACCOUNT_JSON = {}
GOOGLE_SHEET_ID = os.environ.get('GOOGLE_SHEET_ID', '')

# =============================================================================
# NOTIFICATIONS
# =============================================================================
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '')

# =============================================================================
# CALENDLY
# =============================================================================
CALENDLY_LINK = os.environ.get('CALENDLY_LINK', 'https://calendly.com/your-username/30min')

# =============================================================================
# DAILY LIMITS (EDITABLE)
# =============================================================================
MAX_LN_INVITES_PER_DAY = int(os.environ.get('MAX_LN_INVITES_PER_DAY', 30))
MAX_EMAILS_PER_DAY = int(os.environ.get('MAX_EMAILS_PER_DAY', 50))
MAX_RESEARCH_CALLS_PER_DAY = int(os.environ.get('MAX_RESEARCH_CALLS_PER_DAY', 500))

# =============================================================================
# CAMPAIGN & SESSION
# =============================================================================
CAMPAIGN_ID = os.environ.get('CAMPAIGN_ID', 'agency_outbound_v1')
SESSION_ID = os.environ.get('SESSION_ID', 'session_1')

# Webhook Configuration
WEBHOOK_HOST = os.environ.get('WEBHOOK_HOST', '0.0.0.0')
WEBHOOK_PORT = int(os.environ.get('WEBHOOK_PORT', 8080))

# =============================================================================
# ICP & OFFER CONFIGURATION (DYNAMICALLY LOADED)
# =============================================================================
CONFIG_DIR = ROOT_DIR / 'campaign_config'

def load_icp_config():
    """Load ICP configuration from campaign_config/ICP.json"""
    icp_file = CONFIG_DIR / 'ICP.json'
    if icp_file.exists():
        with open(icp_file, 'r') as f:
            return json.load(f)
    return {}

def load_offer_config():
    """Load Offer configuration from campaign_config/OFFER.json"""
    offer_file = CONFIG_DIR / 'OFFER.json'
    if offer_file.exists():
        with open(offer_file, 'r') as f:
            return json.load(f)
    return {}

def get_apollo_search_keywords():
    """Extract Apollo search keywords from ICP config"""
    icp = load_icp_config()
    return icp.get('apollo_keywords', [])

def get_target_industries():
    """Get target industries from ICP"""
    icp = load_icp_config()
    return icp.get('industries', [])

def get_target_roles():
    """Get target roles from ICP"""
    icp = load_icp_config()
    return icp.get('roles', [])
