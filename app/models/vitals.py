"""Vitals database model."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
import enum

from app.db.session import Base


class AlertLevel(str, enum.Enum):
    normal = "normal"
    warning = "warning"
    critical = "critical"


class Vitals(Base):
    __tablename__ = "vitals"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, index=True)

    heart_rate = Column(Float)
    systolic_bp = Column(Float) 
    diastolic_bp = Column(Float)
    temperature = Column(Float)
    oxygen_saturation = Column(Float)
    respiratory_rate = Column(Float)
    blood_glucose = Column(Float)

    alert_level = Column(Enum(AlertLevel), default=AlertLevel.normal)
    notes = Column(String)

    recorded_at = Column(DateTime, default=datetime.utcnow, index=True)
    created_at = Column(DateTime, default=datetime.utc()   )
    recorded_at = Column(DateTime, default=datetime.utcnow, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)