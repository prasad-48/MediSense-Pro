"""Appointment model."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.base import BaseModel


class Appointment(Base, BaseModel):
    """Appointment entity."""

    __tablename__ = "appointments"

    # Foreign Keys
    patient_id: Mapped[UUID] = mapped_column(ForeignKey("patients.id"), nullable=False, index=True)
    doctor_id: Mapped[UUID] = mapped_column(ForeignKey("doctors.id"), nullable=False, index=True)

    # Appointment Details
    appointment_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    appointment_end_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, default="scheduled", index=True
    )  # scheduled, completed, cancelled, no-show
    reason: Mapped[str] = mapped_column(String(255), nullable=True)
    notes: Mapped[str] = mapped_column(Text, nullable=True)

    # Relationships
    patient: Mapped["Patient"] = relationship(
        "Patient",
        back_populates="appointments",
        foreign_keys=[patient_id],
    )
    doctor: Mapped["Doctor"] = relationship(
        "Doctor",
        back_populates="appointments",
        foreign_keys=[doctor_id],
    )

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<Appointment(id={self.id}, patient_id={self.patient_id}, doctor_id={self.doctor_id}, status={self.status})>"
