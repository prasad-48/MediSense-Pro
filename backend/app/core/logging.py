"""Loguru logging configuration."""
import sys
from pathlib import Path

from loguru import logger

from app.core.config import get_settings


def configure_logging() -> None:
    """Configure loguru for console and file output."""
    settings = get_settings()

    # Remove default handler
    logger.remove()

    # Console handler
    logger.add(
        sys.stdout,
        format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=settings.log_level,
        colorize=True,
    )

    # File handler with rotation
    log_dir = Path(settings.log_file_path).parent
    log_dir.mkdir(parents=True, exist_ok=True)

    logger.add(
        settings.log_file_path,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=settings.log_level,
        rotation="00:00",
        retention="7 days",
    )

    logger.info(f"Logging configured for {settings.environment} environment")


def log_database_connection(status: str) -> None:
    """Log database connection status."""
    logger.info(f"Database connection: {status}")
