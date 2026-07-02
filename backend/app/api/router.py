"""Central API router aggregator."""
from fastapi import APIRouter

from app.api import auth, health, patients, version

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(health.router)
api_router.include_router(patients.router)
api_router.include_router(version.router)
