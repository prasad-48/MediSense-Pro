"""FastAPI application factory and lifecycle configuration."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger
from sqlalchemy import text

from app.api.router import api_router
from app.core.config import get_settings
from app.core.logging import configure_logging, log_database_connection
from app.db.session import init_db, get_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle events."""
    # Startup
    settings = get_settings()
    logger.info(f"Starting MediSense-Pro API ({settings.environment})")

    # Initialize database
    init_db()

    # Test database connection
    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            conn.commit()
        log_database_connection("✓ Connected to PostgreSQL")
    except Exception as e:
        log_database_connection(f"✗ Failed to connect to PostgreSQL: {e}")
        logger.warning("Database connection failed - continuing in offline mode")

    logger.info("Infrastructure initialized")

    yield

    # Shutdown
    logger.info("Shutting down MediSense-Pro API")
    try:
        engine = get_engine()
        engine.dispose()
    except Exception as e:
        logger.error(f"Error disposing database connection: {e}")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    settings = get_settings()

    # Configure logging
    configure_logging()

    # Create FastAPI app
    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.app_version,
        docs_url="/docs" if settings.api_docs_enabled else None,
        redoc_url="/redoc" if settings.api_docs_enabled else None,
        openapi_url="/openapi.json" if settings.api_docs_enabled else None,
        lifespan=lifespan,
    )

    # Register routers
    app.include_router(api_router)

    return app


# Application instance for uvicorn
app = create_app()
