"""Health check endpoint."""
from datetime import datetime

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", name="health_check")
def health() -> dict:
    """
    Health check endpoint.

    Returns:
        Dictionary containing status, timestamp, and version.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
    }
