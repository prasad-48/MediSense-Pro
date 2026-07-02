"""Vital Signs model."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.base import BaseModel


class Vital(Base, BaseModel):
    """Vital signs entity."""

    __tablename__ = "vitals"

    # Foreign Key
    patient_id: Mapped[UUID] = mapped_column(ForeignKey("patients.id"), nullable=False, index=True)

    # Vital Signs
    systolic_bp: Mapped[int] = mapped_column(nullable=False)  # Systolic blood pressure
    diastolic_bp: Mapped[int] = mapped_column(nullable=False)  # Diastolic blood pressure
    pulse: Mapped[int] = mapped_column(nullable=False)  # Heart rate (beats per minute)
    oxygen_saturation: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)  # SpO2 percentage
    temperature: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)  # Celsius
    respiratory_rate: Mapped[int] = mapped_column(nullable=False)  # Breaths per minute

    # Additional Information
    measurement_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
    notes: Mapped[str] = mapped_column(String(255), nullable=True)

    # Relationships
    patient: Mapped["Patient"] = relationship(
        "Patient",
        back_populates="vitals",
        foreign_keys=[patient_id],
    )

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<Vital(id={self.id}, patient_id={self.patient_id}, bp={self.systolic_bp}/{self.diastolic_bp}, pulse={self.pulse})>"
