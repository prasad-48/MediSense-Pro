"""FastAPI application factory and lifecycle configuration."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger
from sqlalchemy import text

from app.api.router import api_router
from app.api import health as health_router
from app.core.config import get_settings
from app.core.logging import configure_logging, log_database_connection
from app.db.init_db import init_db
from app.db.session import get_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle events."""
    settings = get_settings()
    logger.info(f"Starting {settings.app_name} ({settings.environment})")

    init_db()

    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            conn.commit()
        log_database_connection("Connected to PostgreSQL")
    except Exception as exc:
        log_database_connection(f"PostgreSQL connection failed: {exc}")
        logger.warning("Database startup check failed.")

    yield

    logger.info("Shutting down application")
    try:
        get_engine().dispose()
    except Exception as exc:
        logger.error(f"Error disposing database engine: {exc}")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    settings = get_settings()

    configure_logging()

    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.app_version,
        docs_url="/docs" if settings.api_docs_enabled else None,
        redoc_url="/redoc" if settings.api_docs_enabled else None,
        openapi_url="/openapi.json" if settings.api_docs_enabled else None,
        lifespan=lifespan,
    )

    app.include_router(health_router.router)
    app.include_router(api_router)

    return app


app = create_app()
