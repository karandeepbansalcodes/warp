"""Application configuration via environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Agent Dashboard"
    database_url: str = "sqlite+aiosqlite:///./agent_dashboard.db"
    test_database_url: str = "sqlite+aiosqlite:///./test_agent_dashboard.db"
    debug: bool = True

    model_config = {"env_prefix": "APP_"}


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
