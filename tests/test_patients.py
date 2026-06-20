import pytest


@pytest.mark.asyncio
async def test_create_patient(client):
    response = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-001",
            "first_name": "Ahmed",
            "last_name": "Al-Saud",
            "date_of_birth": "1985-05-15",
            "gender": "male",
            "phone": "+966501234567",
            "email": "ahmed@example.com",
            "blood_type": "O+",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["first_name"] == "Ahmed"
    assert data["medical_record_number"] == "MRN-001"
    assert "id" in data


@pytest.mark.asyncio
async def test_get_patient(client):
    create_resp = await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-002",
            "first_name": "Fatima",
            "last_name": "Al-Zahra",
            "date_of_birth": "1990-08-20",
            "gender": "female",
        },
    )
    patient_id = create_resp.json()["id"]

    response = await client.get(f"/api/v1/patients/{patient_id}")
    assert response.status_code == 200
    assert response.json()["first_name"] == "Fatima"


@pytest.mark.asyncio
async def test_list_patients(client):
    response = await client.get("/api/v1/patients/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_search_patients(client):
    await client.post(
        "/api/v1/patients/",
        json={
            "medical_record_number": "MRN-003",
            "first_name": "Mohammed",
            "last_name": "Test",
            "date_of_birth": "1980-01-01",
            "gender": "male",
        },
    )
    response = await client.get("/api/v1/patients/?search=Mohammed")
    assert response.status_code == 200
    assert len(response.json()) >= 1