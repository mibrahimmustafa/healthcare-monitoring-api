import pytest


@pytest.mark.asyncio
async def test_create_vitals_critical_alert(client):
    # Create patient
    patient_resp = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-V-001",
            "first_name": "Test",
            "last_name": "Patient",
            "date_of_birth": "1980-01-01",
            "gender": "male",
        },
    )
    patient_id = patient_resp.json()["id"]

    # Submit critical vitals
    response = await client.post(
        "/api/v1/vitals/",
        json={
            "patient_id": patient_id,
            "heart_rate": 140,
            "systolic_bp": 195,
            "diastolic_bp": 130,
            "temperature": 38.5,
            "oxygen_saturation": 88,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["alert_level"] == "critical"


@pytest.mark.asyncio
async def test_create_vitals_normal(client):
    patient_resp = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-V-002",
            "first_name": "Normal",
            "last_name": "Patient",
            "date_of_birth": "1990-01-01",
            "gender": "female",
        },
    )
    patient_id = patient_resp.json()["id"]

    response = await client.post(
        "/api/v1/vitals/",
        json={
            "patient_id": patient_id,
            "heart_rate": 75,
            "systolic_bp": 120,
            "diastolic_bp": 80,
            "temperature": 36.8,
            "oxygen_saturation": 98,
        },
    )
    assert response.status_code == 201
    assert response.json()["alert_level"] == "normal"


@pytest.mark.asyncio
async def test_get_patient_vitals(client):
    patient_resp = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-V-003",
            "first_name": "Test",
            "last_name": "Vitals",
            "date_of_birth": "1985-01-01",
            "gender": "male",
        },
    )
    patient_id = patient_resp.json()["id"]

    # Submit multiple vitals
    for hr in [70, 75, 80]:
        await client.post(
            "/api/v1/vitals/",
            json={"patient_id": patient_id, "heart_rate": hr},
        )

    response = await client.get(f"/api/v1/vitals/patient/{patient_id}")
    assert response.status_code == 200
    assert len(response.json()) == 3