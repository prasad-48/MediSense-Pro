"""Application configuration using pydantic-settings."""
from typing import Literal
import warnings

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "MediSense-Pro"
    app_version: str = "0.1.0"
    environment: Literal["dev", "staging", "prod"] = "dev"
    debug: bool = False

    # API
    api_title: str = "MediSense-Pro API"
    api_description: str = "Enterprise AI Healthcare Platform"
    api_docs_enabled: bool = True

    # Database
    database_url: str = (
        "postgresql+psycopg://postgres:Prasad%2354321@localhost:5432/medisense_pro"
    )

    # Logging
    log_level: str = "INFO"
    log_file_path: str = "./logs/app.log"

    # Security
    secret_key: str = "change-me"
    cors_origins: list[str] = ["http://localhost:3000"]

    # JWT
    jwt_secret_key: str = "change-me-for-production-secret-key-at-least-32-chars"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    @field_validator("database_url")
    @classmethod
    def validate_database_url(cls, value: str) -> str:
        """Validate PostgreSQL connection string."""
        if not value.startswith(("postgresql://", "postgresql+psycopg://")):
            raise ValueError("DATABASE_URL must be a PostgreSQL connection string.")
        return value

    @field_validator("secret_key")
    @classmethod
    def validate_secret_key(cls, value: str) -> str:
        """Warn if default secret key is used."""
        if value == "change-me":
            warnings.warn(
                "SECRET_KEY is using the default value. "
                "Set SECRET_KEY in .env for production.",
                stacklevel=2,
            )
        return value

    @field_validator("jwt_secret_key")
    @classmethod
    def validate_jwt_secret_key(cls, value: str) -> str:
        """Warn if default JWT secret is used."""
        if value.startswith("change-me"):
            warnings.warn(
                "JWT_SECRET_KEY is using the default value. "
                "Set JWT_SECRET_KEY in .env for production.",
                stacklevel=2,
            )
        return value


_settings: Settings | None = None


def get_settings() -> Settings:
    """Return application settings singleton."""
    global _settings

    if _settings is None:
        _settings = Settings()

    return _settings