from datetime import date, datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class AttendanceBase(BaseModel):
    staff_id: UUID
    attendance_date: date
    remarks: Optional[str] = None


class AttendanceCreate(AttendanceBase):
    pass


class AttendanceUpdate(BaseModel):
    attendance_date: Optional[date] = None
    remarks: Optional[str] = None
    status: Optional[str] = None
    total_hours: Optional[float] = None
    overtime_hours: Optional[float] = None


class ClockInRequest(BaseModel):
    staff_id: UUID


class ClockOutRequest(BaseModel):
    staff_id: UUID


class AttendanceResponse(BaseModel):
    id: UUID

    staff_id: UUID

    attendance_date: date

    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None

    break_start: Optional[datetime] = None
    break_end: Optional[datetime] = None

    total_hours: float
    overtime_hours: float

    status: str

    remarks: Optional[str] = None

    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )


class AttendanceListResponse(BaseModel):
    total: int
    items: list[AttendanceResponse]


class AttendanceSummary(BaseModel):
    total_present: int
    total_absent: int
    total_late: int
    total_half_day: int
    total_leave: int
    total_remote: int