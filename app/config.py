"""Application configuration.

Secrets come from environment variables only. Never commit real values.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("MEAL_PLANNER_DATA_DIR", BASE_DIR / "data"))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-secret-key-change-me")
    DATABASE_URL = os.environ.get("DATABASE_URL", f"sqlite:///{DATA_DIR / 'meal_planner.db'}")
    DATA_DIR = DATA_DIR
    # Session lifetime: 30 days (ACC-1)
    PERMANENT_SESSION_LIFETIME = 30 * 24 * 60 * 60
    # Cookies: secure when running over HTTPS (SEC-1)
    SESSION_COOKIE_SECURE = os.environ.get("SECURE_COOKIES", "0") == "1"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    # Login throttling (ACC-2)
    LOGIN_MAX_ATTEMPTS = 5
    LOGIN_LOCKOUT_SECONDS = 15 * 60
    # AI (used from Phase 8)
    OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_TEXT_MODEL = os.environ.get("OLLAMA_TEXT_MODEL", "")
    OLLAMA_IMAGE_MODEL = os.environ.get("OLLAMA_IMAGE_MODEL", "")


class TestConfig(Config):
    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = True
