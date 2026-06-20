"""Alert database model."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Enum
import enum

from app.db.session import Base


class AlertType(str, enum.Enum):
    high_heart_rate = "high_heart_rate"
    low_heart_rate = "low_heart_rate"
    high_bp = "high_bp"
    low_bp = "low_bp"
    high_temperature = "high_temperature"
    low_oxygen = "low_oxygen"
    abnormal_glucose = "abnormal_glucose"


class AlertSeverity(str, enum.Enum):
    info = "info"
    warning = "warning"
    critical = "critical"


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, index=True)
    vitals_id = Column(Integer, ForeignKey("vitals.id"), nullable=True)

    alert_type = Column(Enum(AlertType), nullable=False)
    severity = Column(Enum(AlertSeverity), nullable=False)
    message = Column(String, nullable=False)

    acknowledged = Column(Boolean, default=False)
    acknowledged_by = Column(String)
    acknowledged_at = Column(DateTime)

    resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime)

    created_at = Column(DateTime, default=datetime.utcnow, index=True)