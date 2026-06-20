"""Vitals routes."""
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.db.session import get_db
from app.models.vitals import Vitals
from app.models.patient import Patient
from app.schemas.vitals import VitalsCreate, VitalsResponse
from app.services.alert_service import AlertService

router = APIRouter()


@router.post("/", response_model=VitalsResponse, status_code=status.HTTP_201_CREATED)
async def create_vitals(
    vitals: VitalsCreate,
    db: AsyncSession = Depends(get_db),
):
    # Verify patient exists
    result = await db.execute(select(Patient).where(Patient.id == vitals.patient_id))
    if not result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found",
        )

    db_vitals = Vitals(**vitals.dict())
    db.add(db_vitals)
    await db.commit()
    await db.refresh(db_vitals)

    # Evaluate vitals and generate alerts
    alert_service = AlertService(db)
    await alert_service.evaluate_vitals(db_vitals)
    await db.refresh(db_vitals)

    return db_vitals


@router.get("/patient/{patient_id}", response_model=List[VitalsResponse])
async def get_patient_vitals(
    patient_id: int,
    days: int = Query(7, ge=1, le=365),
    db: AsyncSession = Depends(get_db),
):
    since = datetime.utcnow() - timedelta(days=days)
    result = await db.execute(
        select(Vitals)
        .where(Vitals.patient_id == patient_id)
        .where(Vitals.recorded_at >= since)
        .order_by(Vitals.recorded_at.desc())
    )
    return result.scalars().all()


@router.get("/latest/patient/{patient_id}", response_model=VitalsResponse)
async def get_latest_vitals(patient_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Vitals)
        .where(Vitals.patient_id == patient_id)
        .order_by(Vitals.recorded_at.desc())
        .limit(1)
    )
    vitals = result.scalar_one_or_none()
    if not vitals:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No vitals found for this patient",
        )
    return vitals