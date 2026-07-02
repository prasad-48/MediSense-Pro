"""Data models."""
from app.models.appointment import Appointment
from app.models.audit_log import AuditLog
from app.models.base import BaseModel
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.prediction import Prediction
from app.models.user import User
from app.models.vital import Vital

__all__ = [
    "BaseModel",
    "User",
    "Patient",
    "Doctor",
    "Appointment",
    "Vital",
    "Prediction",
    "AuditLog",
]
