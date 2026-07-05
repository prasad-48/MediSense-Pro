"""Database initialization utilities."""

from sqlalchemy import text

import app.models  # noqa: F401  Import models to register metadata.
from app.db.session import Base, get_engine


def create_all_tables() -> None:
    """Create all database tables."""
    Base.metadata.create_all(bind=get_engine())


def drop_all_tables() -> None:
    """Drop all database tables."""
    Base.metadata.drop_all(bind=get_engine())


def init_db() -> None:
    """Initialize the database."""
    create_all_tables()


def check_db_connection() -> bool:
    """Check database connectivity."""
    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False