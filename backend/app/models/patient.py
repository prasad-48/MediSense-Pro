"""Patient model."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.base import BaseModel


class Patient(Base, BaseModel):
    """Patient entity."""

    __tablename__ = "patients"
    __table_args__ = (
        UniqueConstraint("email", name="uq_patient_email"),
        UniqueConstraint("ssn", name="uq_patient_ssn"),
    )

    # Demographics
    first_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    date_of_birth: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    gender: Mapped[str] = mapped_column(String(10), nullable=True)
    ssn: Mapped[str] = mapped_column(String(11), nullable=False, unique=True)

    # Contact Information
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    address: Mapped[str] = mapped_column(String(255), nullable=True)
    city: Mapped[str] = mapped_column(String(100), nullable=True)
    state: Mapped[str] = mapped_column(String(50), nullable=True)
    zip_code: Mapped[str] = mapped_column(String(10), nullable=True)

    # Emergency Contact
    emergency_contact_name: Mapped[str] = mapped_column(String(255), nullable=True)
    emergency_contact_phone: Mapped[str] = mapped_column(String(20), nullable=True)
    emergency_contact_relationship: Mapped[str] = mapped_column(String(100), nullable=True)

    # Medical Information
    medical_history: Mapped[str] = mapped_column(Text, nullable=True)
    allergies: Mapped[str] = mapped_column(Text, nullable=True)
    current_medications: Mapped[str] = mapped_column(Text, nullable=True)

    # Relationships
    appointments: Mapped[list["Appointment"]] = relationship(
        "Appointment",
        back_populates="patient",
        cascade="all, delete-orphan",
        foreign_keys="Appointment.patient_id",
    )
    vitals: Mapped[list["Vital"]] = relationship(
        "Vital",
        back_populates="patient",
        cascade="all, delete-orphan",
        foreign_keys="Vital.patient_id",
    )
    predictions: Mapped[list["Prediction"]] = relationship(
        "Prediction",
        back_populates="patient",
        cascade="all, delete-orphan",
        foreign_keys="Prediction.patient_id",
    )

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<Patient(id={self.id}, name={self.first_name} {self.last_name}, email={self.email})>"
