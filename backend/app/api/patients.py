"""Patient management API endpoints."""
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from loguru import logger
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.models.patient import Patient
from app.models.user import User
from app.schemas.patient import (
    PatientCreate,
    PatientDeleteResponse,
    PatientListResponse,
    PatientResponse,
    PatientUpdate,
)

router = APIRouter(prefix="/patients", tags=["patients"])


@router.post("", response_model=PatientResponse, status_code=status.HTTP_201_CREATED)
def create_patient(
    patient_data: PatientCreate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Patient:
    """Create a new patient."""
    if db.query(Patient).filter(Patient.email == patient_data.email).first():
        logger.warning(f"Patient creation failed: duplicate email {patient_data.email}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Patient with this email already exists",
        )

    if db.query(Patient).filter(Patient.ssn == patient_data.ssn).first():
        logger.warning(f"Patient creation failed: duplicate ssn {patient_data.ssn}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Patient with this ssn already exists",
        )

    patient = Patient(**patient_data.model_dump())
    db.add(patient)
    db.commit()
    db.refresh(patient)

    logger.info(f"Patient created: {patient.id} by {current_user.email}")
    return patient


@router.get("", response_model=PatientListResponse)
def list_patients(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    search: str | None = Query(default=None, max_length=100),
) -> PatientListResponse:
    """List patients with pagination and optional search."""
    query = db.query(Patient).filter(Patient.is_active.is_(True))

    if search:
        search_term = f"%{search.lower()}%"
        query = query.filter(
            or_(
                Patient.first_name.ilike(search_term),
                Patient.last_name.ilike(search_term),
                Patient.email.ilike(search_term),
            )
        )

    total = query.count()
    patients = query.order_by(Patient.created_at.desc()).offset(offset).limit(limit).all()

    logger.info(f"Patient list requested by {current_user.email} with search={search}")
    return PatientListResponse(items=patients, limit=limit, offset=offset, total=total)


@router.get("/{patient_id}", response_model=PatientResponse)
def get_patient(
    patient_id: UUID,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Patient:
    """Get a patient by id."""
    patient = db.query(Patient).filter(Patient.id == patient_id, Patient.is_active.is_(True)).first()
    if not patient:
        logger.warning(f"Patient lookup failed: {patient_id} by {current_user.email}")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")

    logger.info(f"Patient details fetched: {patient_id} by {current_user.email}")
    return patient


@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient(
    patient_id: UUID,
    patient_data: PatientUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> Patient:
    """Update an existing patient."""
    patient = db.query(Patient).filter(Patient.id == patient_id, Patient.is_active.is_(True)).first()
    if not patient:
        logger.warning(f"Patient update failed: {patient_id} by {current_user.email}")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")

    if patient_data.email and patient_data.email != patient.email:
        existing = db.query(Patient).filter(Patient.email == patient_data.email).first()
        if existing and existing.id != patient.id:
            logger.warning(f"Patient update failed: duplicate email {patient_data.email}")
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Patient with this email already exists",
            )

    if patient_data.ssn and patient_data.ssn != patient.ssn:
        existing = db.query(Patient).filter(Patient.ssn == patient_data.ssn).first()
        if existing and existing.id != patient.id:
            logger.warning(f"Patient update failed: duplicate ssn {patient_data.ssn}")
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Patient with this ssn already exists",
            )

    update_data = patient_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(patient, field, value)

    db.commit()
    db.refresh(patient)

    logger.info(f"Patient updated: {patient.id} by {current_user.email}")
    return patient


@router.delete("/{patient_id}", response_model=PatientDeleteResponse)
def delete_patient(
    patient_id: UUID,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> PatientDeleteResponse:
    """Soft delete a patient."""
    patient = db.query(Patient).filter(Patient.id == patient_id, Patient.is_active.is_(True)).first()
    if not patient:
        logger.warning(f"Patient delete failed: {patient_id} by {current_user.email}")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")

    patient.is_active = False
    db.commit()
    db.refresh(patient)

    logger.info(f"Patient soft deleted: {patient.id} by {current_user.email}")
    return PatientDeleteResponse(message="Patient deleted successfully", patient_id=patient.id)
