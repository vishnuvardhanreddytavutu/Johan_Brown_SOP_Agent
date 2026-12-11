
import os
from pathlib import Path

from dotenv import load_dotenv

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from the project folder
load_dotenv(BASE_DIR / ".env")

# Project configuration
APP_NAME = os.getenv(
    "APP_NAME",
    "College Mental Wellness SOP Agent"
)

APP_ENV = os.getenv("APP_ENV", "development")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock")


def get_project_info():
    """Return basic project configuration."""
    return {
        "app_name": APP_NAME,
        "environment": APP_ENV,
        "log_level": LOG_LEVEL,
        "llm_provider": LLM_PROVIDER,
        "project_directory": str(BASE_DIR),
    }
