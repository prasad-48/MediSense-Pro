"""Doctor model."""
from uuid import UUID

from sqlalchemy import String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.base import BaseModel


class Doctor(Base, BaseModel):
    """Doctor entity."""

    __tablename__ = "doctors"
    __table_args__ = (UniqueConstraint("license_number", name="uq_doctor_license"),)

    # Personal Information
    first_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)

    # Professional Information
    specialty: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    department: Mapped[str] = mapped_column(String(100), nullable=False)
    license_number: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    years_of_experience: Mapped[int] = mapped_column(default=0, nullable=False)

    # Relationships
    appointments: Mapped[list["Appointment"]] = relationship(
        "Appointment",
        back_populates="doctor",
        cascade="all, delete-orphan",
        foreign_keys="Appointment.doctor_id",
    )

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<Doctor(id={self.id}, name={self.first_name} {self.last_name}, specialty={self.specialty})>"
