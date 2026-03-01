import time
import random

def human_delay(min_sec: float = 1.0, max_sec: float = 3.0):
    """
    Random delay to mimic human behavior and avoid rate limits.
    Used between AI agent calls.
    """
    delay = random.uniform(min_sec, max_sec)
    time.sleep(delay)

def send_delay():
    """
    0-7 minute random delay between outreach sends.
    This is critical for LinkedIn spam detection avoidance.
    Non-negotiable range.
    """
    delay_minutes = random.uniform(0, 7)
    delay_seconds = delay_minutes * 60
    time.sleep(delay_seconds)
