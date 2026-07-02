"""Audit Log model."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class AuditLog(Base):
    """Audit log entity for tracking user actions."""

    __tablename__ = "audit_logs"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False, index=True
    )

    # Action Details
    user_id: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    action: Mapped[str] = mapped_column(String(100), nullable=False, index=True)  # create, read, update, delete
    entity_type: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True
    )  # Patient, Doctor, Appointment, etc.
    entity_id: Mapped[UUID] = mapped_column(nullable=False, index=True)

    # Change Details
    old_values: Mapped[str] = mapped_column(Text, nullable=True)  # JSON serialized
    new_values: Mapped[str] = mapped_column(Text, nullable=True)  # JSON serialized
    changes_description: Mapped[str] = mapped_column(Text, nullable=True)

    # Context
    ip_address: Mapped[str] = mapped_column(String(45), nullable=True)  # IPv6 compatible
    user_agent: Mapped[str] = mapped_column(String(500), nullable=True)

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<AuditLog(id={self.id}, user_id={self.user_id}, action={self.action}, entity_type={self.entity_type})>"
