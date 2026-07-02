"""Database initialization utilities."""
from sqlalchemy import text

from app.db.session import Base, engine, get_engine


def create_all_tables() -> None:
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)


def drop_all_tables() -> None:
    """Drop all database tables. Use with caution."""
    Base.metadata.drop_all(bind=engine)


def init_db() -> None:
    """Initialize database with all tables."""
    create_all_tables()


def check_db_connection() -> bool:
    """Check database connection."""
    try:
        db_engine = get_engine()
        with db_engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            conn.commit()
        return True
    except Exception:
        return False
