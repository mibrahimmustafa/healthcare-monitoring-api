# Healthcare Monitoring API 🏥

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Production-grade **RESTful API** for patient vitals tracking, monitoring, and automated alert generation in healthcare environments.

## ✨ Features

- **👤 Patient Management**: Full CRUD operations with MRN-based unique identification.
- **📊 Vitals Tracking**: Real-time recording of vital signs (heart rate, BP, temperature, O2 sat, etc.).
- **🚨 Smart Alerts**: Automatic threshold-based alert generation with severity classification.
- **🔐 JWT Authentication**: Secure endpoints with role-based access control.
- **📈 Prometheus Metrics**: Built-in `/metrics` endpoint for observability.
- **🐳 Production-Ready**: Docker Compose setup with PostgreSQL, Prometheus, and Grafana.
- **✅ Comprehensive Tests**: Full pytest test suite with >80% coverage.

## 🏗️ Architecture

┌──────────────────────────────────────────────┐ │ FastAPI Application │ │ ┌────────────────────────────────────────┐ │ │ │ /auth /patients /vitals /alerts│ │ │ └────────────────────────────────────────┘ │ └──────────────┬───────────────────────────────┘ │ ┌──────────────▼───────────────────────────────┐ │ Service Layer │ │ ┌──────────────┐ ┌──────────────────────┐ │ │ │ AlertService │ │ PatientService │ │ │ │ (Thresholds) │ │ (Business Logic) │ │ │ └──────────────┘ └──────────────────────┘ │ └──────────────┬───────────────────────────────┘ │ ┌──────────────▼───────────────────────────────┐ │ PostgreSQL Database │ │ ┌─────────┐ ┌─────────┐ ┌─────────┐ │ │ │Patients │ │ Vitals │ │ Alerts │ │ │ └─────────┘ └─────────┘ └─────────┘ │ └──────────────────────────────────────────────┘


## 🚀 Quick Start

### Option 1: Docker Compose (Recommended)

```bash
git clone https://github.com/mibrahimmustafa/healthcare-monitoring-api.git
cd healthcare-monitoring-api
cp .env.example .env
docker-compose -f docker/docker-compose.yml up -d
Access:

API: http://localhost:8080
Swagger Docs: http://localhost:8080/docs
Prometheus: http://localhost:9090
Grafana: http://localhost:3000 (admin/admin)
Option 2: Local Development
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up PostgreSQL
createdb healthcare
cp .env.example .env
# Edit .env with your database credentials

# Run the application
uvicorn app.main:app --reload
📚 API Endpoints
Authentication
# Login
curl -X POST http://localhost:8080/api/v1/auth/login \
  -d "username=admin&password=admin123"
Patients
# Create patient
curl -X POST http://localhost:8080/api/v1/patients/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "medical_record_number": "MRN-001",
    "first_name": "Ahmed",
    "last_name": "Al-Saud",
    "date_of_birth": "1985-05-15",
    "gender": "male"
  }'

# List patients
curl http://localhost:8080/api/v1/patients/?limit=50

# Search patients
curl "http://localhost:8080/api/v1/patients/?search=Ahmed"
Vitals
# Record vitals
curl -X POST http://localhost:8080/api/v1/vitals/ \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "heart_rate": 75,
    "systolic_bp": 120,
    "diastolic_bp": 80,
    "temperature": 36.8,
    "oxygen_saturation": 98
  }'

# Get latest vitals for a patient
curl http://localhost:8080/api/v1/vitals/latest/patient/1

# Get vitals history (last 7 days)
curl "http://localhost:8080/api/v1/vitals/patient/1?days=7"
Alerts
# List critical alerts
curl "http://localhost:8080/api/v1/alerts/?severity=critical"

# Acknowledge an alert
curl -X POST "http://localhost:8080/api/v1/alerts/1/acknowledge?user=doctor

# Resolve an alert
curl -X POST "http://localhost:8080/api/v1/alerts/1/resolve"
🚨 Alert Thresholds
The system automatically generates alerts based on these thresholds:

Vital Sign	Normal	Warning	Critical
Heart Rate	60-100 bpm	50-60 or 100-120 bpm	<50 or >120 bpm
Systolic BP	90-140 mmHg	140-180 mmHg	>180 mmHg
Diastolic BP	60-90 mmHg	90-120 mmHg	>120 mmHg
Oxygen Saturation	≥92%	N/A	<92%
Temperature	36-37.5°C	37.5-39.5°C	>39.5°C or <35°C
Respiratory Rate	12-20 /min	20-30 /min	>30 /min
🧪 Testing
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=app --cov-report=html

# Run specific test file
pytest tests/test_patients.py -v
📦 Project Structure
healthcare-monitoring-api/
├── app/
│   ├── core/           # Configuration & logging
│   │   ├── config.py
│   │   └── logging.py
│   ├── db/             # Database session
│   │   └── session.py
│   ├── models/         # SQLAlchemy models
│   │   ├── patient.py
│   │   ├── vitals.py
│   │   └── alert.py
│   ├── schemas/        # Pydantic schemas
│   │   ├── patient.py
│   │   └── vitals.py
│   ├── routes/         # API endpoints
│   │   ├── auth.py
│   │   ├── patients.py
│   │   ├── vitals.py
│   │   └── alerts.py
│   ├── services/       # Business logic
│   │   └── alert_service.py
│   └── main.py         # FastAPI app
├── tests/              # Test suite
│   ├── conftest.py
│   ├── test_patients.py
│   ├── test_vitals.py
│   └── test_alerts.py
├── docker/             # Docker configuration
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── prometheus.yml
├── requirements.txt
├── .env.example
└── README.md
🛠️ Tech Stack
Backend: FastAPI, Pydantic, Uvicorn
Database: PostgreSQL 16, SQLAlchemy 2.0 (async), asyncpg
Authentication: JWT (python-jose)
Observability: Prometheus client, Grafana
Testing: pytest, pytest-asyncio, httpx
Logging: Loguru, structlog
🔐 Security
JWT-based authentication with configurable expiration
Password hashing with bcrypt (via passlib)
CORS middleware for cross-origin requests
SQL injection protection via SQLAlchemy ORM
Pydantic validation for all inputs
HIPAA-aware design (audit logs ready)
📊 Monitoring
The API exposes Prometheus metrics at /metrics:

http_requests_total{method, endpoint, status} — Request counter
http_request_duration_seconds{method, endpoint} — Request latency
Custom business metrics can be added in app/main.py
🚢 Deployment
Production Checklist
 Change SECRET_KEY in .env (use openssl rand -hex 32)
 Update demo users in app/routes/auth.py with real authentication
 Enable HTTPS via reverse proxy (nginx, Traefik, or cloud LB)
 Set up database backups (pg_dump or managed service)
 Configure log aggregation (ELK, Loki, or cloud equivalent)
 Enable Sentry for error tracking
 Set up CI/CD pipeline for automated deployments
Kubernetes
# Build image
docker build -f docker/Dockerfile -t healthcare-api:1.0.0 .

# Push to registry
docker tag healthcare-api:1.0.0 <your-registry>/healthcare-api:1.0.0
docker push <your-registry>/healthcare-api:1.0.0

# Deploy with Helm or Kustomize (not included in this repo)
📜 License
MIT License — see LICENSE for details.

👤 Author
Mohamed Abdelrahman

🌐 mohamedabdelrahman.net
💼 LinkedIn
📧 m.ibrahim.mustafa@gmail.com

### 29. `LICENSE`

MIT License

Copyright (c) 2025 Mohamed Abdelrahman

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

