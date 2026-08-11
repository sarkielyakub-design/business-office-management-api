from datetime import date, datetime, timezone
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.attendance import Attendance
from app.repositories.attendance_repository import AttendanceRepository
from app.repositories.staff_repository import StaffRepository
from app.schemas.attendance import (
    AttendanceCreate,
    AttendanceUpdate,
)


class AttendanceService:

    @staticmethod
    def list_attendance(db: Session):
        return AttendanceRepository.get_all(db)

    @staticmethod
    def get_attendance(
        db: Session,
        attendance_id: UUID,
    ):
        attendance = AttendanceRepository.get_by_id(
            db,
            attendance_id,
        )

        if not attendance:
            raise HTTPException(
                status_code=404,
                detail="Attendance record not found.",
            )

        return attendance

    @staticmethod
    def create_attendance(
        db: Session,
        request: AttendanceCreate,
    ):
        staff = StaffRepository.get_by_id(
            db,
            request.staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=404,
                detail="Staff not found.",
            )

        existing = AttendanceRepository.get_today(
            db,
            request.staff_id,
            request.attendance_date,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Attendance already exists for this date.",
            )

        attendance = Attendance(
            staff_id=request.staff_id,
            attendance_date=request.attendance_date,
            remarks=request.remarks,
            status="Present",
            total_hours=0,
            overtime_hours=0,
            is_active=True,
        )

        return AttendanceRepository.create(
            db,
            attendance,
        )

    @staticmethod
    def update_attendance(
        db: Session,
        attendance_id: UUID,
        request: AttendanceUpdate,
    ):
        attendance = AttendanceRepository.get_by_id(
            db,
            attendance_id,
        )

        if not attendance:
            raise HTTPException(
                status_code=404,
                detail="Attendance record not found.",
            )

        for key, value in request.model_dump(
            exclude_unset=True
        ).items():
            setattr(attendance, key, value)

        return AttendanceRepository.update(
            db,
            attendance,
        )

    @staticmethod
    def delete_attendance(
        db: Session,
        attendance_id: UUID,
    ):
        attendance = AttendanceRepository.get_by_id(
            db,
            attendance_id,
        )

        if not attendance:
            raise HTTPException(
                status_code=404,
                detail="Attendance record not found.",
            )

        AttendanceRepository.delete(
            db,
            attendance,
        )

        return {
            "message": "Attendance deleted successfully."
        }

    @staticmethod
    def clock_in(
        db: Session,
        staff_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=404,
                detail="Staff not found.",
            )

        today = date.today()

        attendance = AttendanceRepository.get_today(
            db,
            staff_id,
            today,
        )

        if attendance and attendance.clock_in:
            raise HTTPException(
                status_code=400,
                detail="Staff has already clocked in today.",
            )

        now = datetime.now(timezone.utc)

        if not attendance:
            attendance = Attendance(
                staff_id=staff_id,
                attendance_date=today,
                status="Present",
                total_hours=0,
                overtime_hours=0,
                is_active=True,
                clock_in=now,
            )

            return AttendanceRepository.create(
                db,
                attendance,
            )

        attendance.clock_in = now

        return AttendanceRepository.update(
            db,
            attendance,
        )

    @staticmethod
    def clock_out(
        db: Session,
        staff_id: UUID,
    ):
        attendance = AttendanceRepository.get_today(
            db,
            staff_id,
            date.today(),
        )

        if not attendance:
            raise HTTPException(
                status_code=404,
                detail="No attendance record found for today.",
            )

        if not attendance.clock_in:
            raise HTTPException(
                status_code=400,
                detail="Staff has not clocked in today.",
            )

        if attendance.clock_out:
            raise HTTPException(
                status_code=400,
                detail="Staff has already clocked out.",
            )

        attendance.clock_out = datetime.now(timezone.utc)

        worked_hours = (
            attendance.clock_out
            - attendance.clock_in
        ).total_seconds() / 3600

        attendance.total_hours = round(
            worked_hours,
            2,
        )

        attendance.overtime_hours = round(
            max(worked_hours - 8, 0),
            2,
        )

        return AttendanceRepository.update(
            db,
            attendance,
        )

    @staticmethod
    def get_staff_attendance(
        db: Session,
        staff_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=404,
                detail="Staff not found.",
            )

        return AttendanceRepository.get_by_staff(
            db,
            staff_id,
        )

    @staticmethod
    def get_summary(
        db: Session,
        staff_id: UUID,
    ):
        staff = StaffRepository.get_by_id(
            db,
            staff_id,
        )

        if not staff:
            raise HTTPException(
                status_code=404,
                detail="Staff not found.",
            )

        return AttendanceRepository.attendance_summary(
            db,
            staff_id,
        )