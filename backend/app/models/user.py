"""User model for authentication."""
from uuid import UUID

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base
from app.models.base import BaseModel


class User(Base, BaseModel):
    """User entity for authentication and authorization."""

    __tablename__ = "users"

    # Personal Information
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)

    # Authentication
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    # Authorization
    role: Mapped[str] = mapped_column(
        String(50), nullable=False, default="staff", index=True
    )  # admin, doctor, staff

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"
