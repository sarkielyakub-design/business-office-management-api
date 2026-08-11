from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.attendance import (
    AttendanceCreate,
    AttendanceUpdate,
    AttendanceResponse,
    ClockInRequest,
    ClockOutRequest,
    AttendanceSummary,
)

from app.services.attendance_service import AttendanceService


router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"],
)


@router.get(
    "/",
    response_model=list[AttendanceResponse],
)
def list_attendance(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.view")
    ),
):
    return AttendanceService.list_attendance(db)


@router.get(
    "/{attendance_id}",
    response_model=AttendanceResponse,
)
def get_attendance(
    attendance_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.view")
    ),
):
    return AttendanceService.get_attendance(
        db,
        attendance_id,
    )


@router.post(
    "/",
    response_model=AttendanceResponse,
    status_code=201,
)
def create_attendance(
    request: AttendanceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.create")
    ),
):
    return AttendanceService.create_attendance(
        db,
        request,
    )


@router.put(
    "/{attendance_id}",
    response_model=AttendanceResponse,
)
def update_attendance(
    attendance_id: UUID,
    request: AttendanceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.update")
    ),
):
    return AttendanceService.update_attendance(
        db,
        attendance_id,
        request,
    )


@router.delete(
    "/{attendance_id}",
)
def delete_attendance(
    attendance_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.delete")
    ),
):
    return AttendanceService.delete_attendance(
        db,
        attendance_id,
    )


@router.post(
    "/clock-in",
    response_model=AttendanceResponse,
)
def clock_in(
    request: ClockInRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.clock_in")
    ),
):
    return AttendanceService.clock_in(
        db,
        request.staff_id,
    )


@router.post(
    "/clock-out",
    response_model=AttendanceResponse,
)
def clock_out(
    request: ClockOutRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.clock_out")
    ),
):
    return AttendanceService.clock_out(
        db,
        request.staff_id,
    )


@router.get(
    "/staff/{staff_id}",
    response_model=list[AttendanceResponse],
)
def get_staff_attendance(
    staff_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.view")
    ),
):
    return AttendanceService.get_staff_attendance(
        db,
        staff_id,
    )


@router.get(
    "/summary/{staff_id}",
    response_model=AttendanceSummary,
)
def attendance_summary(
    staff_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("attendance.view")
    ),
):
    return AttendanceService.get_summary(
        db,
        staff_id,
    )