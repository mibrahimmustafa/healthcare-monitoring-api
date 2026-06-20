"""Patient Pydantic schemas."""
from datetime import date, datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict

from app.models.patient import Gender


class PatientBase(BaseModel):
    medical_record_number: str = Field(..., min_length=1, max_length=50)
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    date_of_birth: date
    gender: Gender
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None
    blood_type: str | None = None
    allergies: str | None = None


class PatientCreate(PatientBase):
    pass


class PatientUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None
    blood_type: str | None = None
    allergies: str | None = None


class PatientResponse(PatientBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)