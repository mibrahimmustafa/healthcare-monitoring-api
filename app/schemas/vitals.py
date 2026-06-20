"""Vitals Pydantic schemas."""
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

from app.models.vitals import AlertLevel


class VitalsBase(BaseModel):
    heart_rate: float | None = Field(None, ge=0, le=300)
    systolic_bp: float | None = Field(None, ge=0, le=300)
    diastolic_bp: float | None = Field(None, ge=0, le=200)
    temperature: float | None = Field(None, ge=20, le=50)
    oxygen_saturation: float | None = Field(None, ge=0, le=100)
    respiratory_rate: float | None = Field(None, ge=0, le=100)
    blood_glucose: float | None = Field(None, ge=0, le=1000)
    notes: str | None = None


class VitalsCreate(VitalsBase):
    patient_id: int


class VitalsResponse(VitalsBase):
    id: int
    patient_id: int
    alert_level: AlertLevel
    recorded_at: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)