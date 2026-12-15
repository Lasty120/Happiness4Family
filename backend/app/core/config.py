"""Core configuration module for the Happiness 4 Family backend."""

from functools import lru_cache
import logging
from typing import List

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""

    app_name: str = "Happiness 4 Family API"
    app_version: str = "0.1.0"
    log_level: str = "INFO"
    database_url: str = (
        "postgresql+psycopg://postgres:postgres@localhost:5432/happiness_4_family"
    )
    cors_origins: List[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    @field_validator("database_url")
    @classmethod
    def normalize_database_url(cls, value: str) -> str:
        """Normalizes PostgreSQL connection schemes to the installed sync psycopg driver.

        Args:
            value (str): Raw database connection URL from environment configuration.

        Returns:
            str: Connection string compatible with synchronous SQLAlchemy engine.
        """
        if value.startswith("postgresql+asyncpg://"):
            logger.warning(
                "Switching postgresql+asyncpg scheme to postgresql+psycopg for sync SQLAlchemy engine."
            )
            return value.replace("postgresql+asyncpg://", "postgresql+psycopg://", 1)
        if value.startswith("postgresql://"):
            return value.replace("postgresql://", "postgresql+psycopg://", 1)
        return value

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Returns cached application settings instance.

    Args:
        None.

    Returns:
        Settings: Loaded and validated configuration settings.
    """
    return Settings()
