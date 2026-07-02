"""Version endpoint."""
from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["metadata"])


@router.get("/version", name="get_version")
def version() -> dict:
    """
    Version endpoint.

    Returns:
        Dictionary containing application name and version.
    """
    settings = get_settings()
    return {
        "name": settings.app_name,
        "version": settings.app_version,
    }
