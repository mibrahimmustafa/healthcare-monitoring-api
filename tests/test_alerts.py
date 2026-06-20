import pytest


@pytest.mark.asyncio
async def test_list_alerts(client):
    response = await client.get("/api/v1/alerts/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_acknowledge_alert(client):
    # Create patient and critical vitals to generate an alert
    patient_resp = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-A-001",
            "first_name": "Alert",
            "last_name": "Test",
            "date_of_birth": "1980-01-01",
            "gender": "male",
        },
    )
    patient_id = patient_resp.json()["id"]
    await client.post(
        "/api/v1/vitals/",
        json={
            "patient_id": patient_id,
            "heart_rate": 150,
            "oxygen_saturation": 85,
        },
    )

    # Get alerts
    alerts_resp = await client.get("/api/v1/alerts/?severity=critical")
    assert alerts_resp.status_code == 200
    alerts = alerts_resp.json()
    assert len(alerts) > 0

    # Acknowledge
    ack_resp = await client.post(
        f"/api/v1/alerts/{alerts[0]['id']}/acknowledge?user=doctor_ahmed"
    )
    assert ack_resp.status_code == 200