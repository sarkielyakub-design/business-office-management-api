from datetime import date
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr


class StaffBase(BaseModel):
    first_name: str
    middle_name: Optional[str] = None
    last_name: str

    gender: str
    date_of_birth: Optional[date] = None

    email: Optional[EmailStr] = None
    phone: Optional[str] = None

    address: Optional[str] = None

    employment_type: str
    employment_status: str

    hire_date: date

    office_id: UUID
    department_id: UUID

    user_id: Optional[UUID] = None


class StaffCreate(StaffBase):
    pass


class StaffUpdate(BaseModel):
    first_name: Optional[str] = None
    middle_name: Optional[str] = None
    last_name: Optional[str] = None

    gender: Optional[str] = None
    date_of_birth: Optional[date] = None

    email: Optional[EmailStr] = None
    phone: Optional[str] = None

    address: Optional[str] = None

    employment_type: Optional[str] = None
    employment_status: Optional[str] = None

    hire_date: Optional[date] = None

    office_id: Optional[UUID] = None
    department_id: Optional[UUID] = None

    user_id: Optional[UUID] = None

    is_active: Optional[bool] = None


class StaffResponse(StaffBase):
    id: UUID
    staff_number: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class AssignUserRequest(BaseModel):
    user_id: UUID