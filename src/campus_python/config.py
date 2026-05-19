import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration loaded from environment variables."""

    DB_PATH = os.getenv("DB_PATH", "clients.db")
    API_KEY = os.getenv("API_KEY", "")
    SMTP_USER = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

    # Parse comma-separated list of recipients
    _recipients_raw = os.getenv("REPORT_RECIPIENTS", "")
    REPORT_RECIPIENTS = [
        email.strip() for email in _recipients_raw.split(",") if email.strip()
    ]
