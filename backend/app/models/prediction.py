"""Prediction model."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.base import BaseModel


class Prediction(Base, BaseModel):
    """AI Prediction entity."""

    __tablename__ = "predictions"

    # Foreign Key
    patient_id: Mapped[UUID] = mapped_column(ForeignKey("patients.id"), nullable=False, index=True)

    # Prediction Details
    model_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    model_version: Mapped[str] = mapped_column(String(50), nullable=False)
    prediction_type: Mapped[str] = mapped_column(
        String(100), nullable=False, index=True
    )  # e.g., "risk_assessment", "diagnosis_suggestion"

    # Results
    risk_score: Mapped[float] = mapped_column(Numeric(5, 4), nullable=False)  # 0.0 to 1.0
    confidence: Mapped[float] = mapped_column(Numeric(5, 4), nullable=False)  # 0.0 to 1.0
    prediction_label: Mapped[str] = mapped_column(String(255), nullable=False)
    explanation: Mapped[str] = mapped_column(Text, nullable=True)

    # Metadata
    prediction_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
    input_features: Mapped[str] = mapped_column(Text, nullable=True)  # JSON serialized features

    # Relationships
    patient: Mapped["Patient"] = relationship(
        "Patient",
        back_populates="predictions",
        foreign_keys=[patient_id],
    )

    def __repr__(self) -> str:
        """Return string representation."""
        return f"<Prediction(id={self.id}, patient_id={self.patient_id}, type={self.prediction_type}, risk_score={self.risk_score})>"
