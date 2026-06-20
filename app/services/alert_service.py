"""Alert generation service — analyzes vitals and creates alerts."""
import logging
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.vitals import Vitals, AlertLevel
from app.models.alert import Alert, AlertType, AlertSeverity
from app.schemas.vitals import VitalsCreate

logger = logging.getLogger(__name__)


class AlertService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def evaluate_vitals(self, vitals: Vitals) -> list[Alert]:
        alerts = []
        alert_level = AlertLevel.normal

        # Heart rate check
        if vitals.heart_rate:
            if vitals.heart_rate > 120 or vitals.heart_rate < 50:
                alert_level = AlertLevel.critical
                alerts.append(await self._create_alert(
                    vitals,
                    AlertType.high_heart_rate if vitals.heart_rate > 120 else AlertType.low_heart_rate,
                    AlertSeverity.critical,
                    f"Heart rate {'high' if vitals.heart_rate > 120 else 'low'}: {vitals.heart_rate} bpm",
                ))
            elif vitals.heart_rate > 100 or vitals.heart_rate < 60:
                alert_level = max(alert_level, AlertLevel.warning)

        # Blood pressure check
        if vitals.systolic_bp and vitals.diastolic_bp:
            if vitals.systolic_bp > 180 or vitals.diastolic_bp > 120:
                alert_level = AlertLevel.critical
                alerts.append(await self._create_alert(
                    vitals,
                    AlertType.high_bp,
                    AlertSeverity.critical,
                    f"Hypertensive crisis: {vitals.systolic_bp}/{vitals.diastolic_bp}",
                ))
            elif vitals.systolic_bp > 140 or vitals.diastolic_bp > 90:
                alert_level = max(alert_level, AlertLevel.warning)

        # Oxygen saturation check
        if vitals.oxygen_saturation and vitals.oxygen_saturation < 92:
            alert_level = AlertLevel.critical
            alerts.append(await self._create_alert(
                vitals,
                AlertType.low_oxygen,
                AlertSeverity.critical,
                f"Low oxygen saturation: {vitals.oxygen_saturation}%",
            ))

        # Temperature check
        if vitals.temperature and (vitals.temperature > 39.5 or vitals.temperature < 35):
            alert_level = max(alert_level, AlertLevel.warning)

        vitals.alert_level = alert_level
        await self.db.commit()
        return alerts

    async def _create_alert(
        self,
        vitals: Vitals,
        alert_type: AlertType,
        severity: AlertSeverity,
        message: str,
    ) -> Alert:
        alert = Alert(
            patient_id=vitals.patient_id,
            vitals_id=vitals.id,
            alert_type=alert_type,
            severity=severity,
            message=message,
        )
        self.db.add(alert)
        await self.db.flush()
        logger.warning(f"Alert created: {alert_type.value} for patient {vitals.patient_id}")
        return alert