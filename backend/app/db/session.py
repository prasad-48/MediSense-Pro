"""SQLAlchemy engine and session management."""
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.core.config import get_settings

# Declarative base for models
Base = declarative_base()

# Engine and session will be initialized after settings are loaded
_engine = None
_SessionLocal = None


def init_db() -> None:
    """Initialize database engine and session factory."""
    global _engine, _SessionLocal

    settings = get_settings()

    _engine = create_engine(
        settings.database_url,
        echo=settings.debug,
        pool_pre_ping=True,
    )

    _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)


def get_engine():
    """Get database engine."""
    if _engine is None:
        init_db()
    return _engine


def get_session_factory():
    """Get session factory."""
    if _SessionLocal is None:
        init_db()
    return _SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Dependency injection for database sessions.
    
    Yields:
        SQLAlchemy session.
    """
    session_factory = get_session_factory()
    db = session_factory()
    try:
        yield db
    finally:
        db.close()


# Shortcuts for convenience
@property
def engine():
    """Lazy-loaded engine reference."""
    return get_engine()

