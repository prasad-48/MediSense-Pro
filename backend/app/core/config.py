"""Application configuration using pydantic-settings."""
from typing import Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "MediSense-Pro"
    app_version: str = "0.1.0"
    environment: Literal["dev", "staging", "prod"] = "dev"
    debug: bool = False

    # Core API settings
    api_title: str = "MediSense-Pro API"
    api_description: str = "Enterprise AI healthcare platform"
    api_docs_enabled: bool = True

    # Database
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/medisense_pro"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Logging
    log_level: str = "INFO"
    log_file_path: str = "./logs/app.log"

    # Security
    secret_key: str = "change-me"
    cors_origins: list[str] = ["http://localhost:3000"]

    # JWT Authentication
    jwt_secret_key: str = "change-me-for-production-secret-key-at-least-32-chars"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    class Config:
        """Pydantic settings configuration."""

        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    @field_validator("database_url")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Validate database URL format."""
        if not v.startswith(("postgresql://", "postgresql+psycopg://")):
            raise ValueError("database_url must be a PostgreSQL connection string")
        return v

    @field_validator("redis_url")
    @classmethod
    def validate_redis_url(cls, v: str) -> str:
        """Validate Redis URL format."""
        if not v.startswith("redis://"):
            raise ValueError("redis_url must be a Redis connection string")
        return v

    @field_validator("secret_key")
    @classmethod
    def validate_secret_key(cls, v: str) -> str:
        """Validate secret key is not default."""
        if v == "change-me":
            import warnings

            warnings.warn(
                "SECRET_KEY is using default value 'change-me'. Set SECRET_KEY in .env for production.",
                stacklevel=2,
            )
        return v

    @field_validator("jwt_secret_key")
    @classmethod
    def validate_jwt_secret_key(cls, v: str) -> str:
        """Validate JWT secret key."""
        if v.startswith("change-me"):
            import warnings

            warnings.warn(
                "JWT_SECRET_KEY is using default value. Set JWT_SECRET_KEY in .env for production.",
                stacklevel=2,
            )
        return v


_settings: Settings | None = None


def get_settings() -> Settings:
    """Get the application settings singleton."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
