"""Patient request and response schemas."""
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PatientBase(BaseModel):
    """Shared patient fields."""

    first_name: str = Field(..., min_length=1, max_length=255)
    last_name: str = Field(..., min_length=1, max_length=255)
    date_of_birth: datetime
    gender: str | None = Field(default=None, max_length=10)
    ssn: str = Field(..., min_length=11, max_length=11)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=20)
    address: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, max_length=50)
    zip_code: str | None = Field(default=None, max_length=10)
    emergency_contact_name: str | None = Field(default=None, max_length=255)
    emergency_contact_phone: str | None = Field(default=None, max_length=20)
    emergency_contact_relationship: str | None = Field(default=None, max_length=100)
    medical_history: str | None = None
    allergies: str | None = None
    current_medications: str | None = None


class PatientCreate(PatientBase):
    """Schema for creating a patient."""


class PatientUpdate(BaseModel):
    """Schema for updating a patient."""

    first_name: str | None = Field(default=None, min_length=1, max_length=255)
    last_name: str | None = Field(default=None, min_length=1, max_length=255)
    date_of_birth: datetime | None = None
    gender: str | None = Field(default=None, max_length=10)
    ssn: str | None = Field(default=None, min_length=11, max_length=11)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=20)
    address: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, max_length=50)
    zip_code: str | None = Field(default=None, max_length=10)
    emergency_contact_name: str | None = Field(default=None, max_length=255)
    emergency_contact_phone: str | None = Field(default=None, max_length=20)
    emergency_contact_relationship: str | None = Field(default=None, max_length=100)
    medical_history: str | None = None
    allergies: str | None = None
    current_medications: str | None = None

    model_config = ConfigDict(extra="forbid")


class PatientResponse(PatientBase):
    """Schema for returning patient details."""

    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PatientListResponse(BaseModel):
    """Schema for paginated patient listings."""

    items: list[PatientResponse]
    limit: int
    offset: int
    total: int


class PatientDeleteResponse(BaseModel):
    """Schema for successful patient deletion."""

    message: str
    patient_id: UUID
