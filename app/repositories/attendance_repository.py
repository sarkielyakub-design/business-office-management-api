from datetime import date
from uuid import UUID

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.attendance import Attendance


class AttendanceRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Attendance)
            .order_by(
                Attendance.attendance_date.desc(),
                Attendance.id.desc(),
            )
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        attendance_id: UUID,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.id == attendance_id
            )
            .first()
        )

    @staticmethod
    def get_by_staff(
        db: Session,
        staff_id: UUID,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.staff_id == staff_id
            )
            .order_by(
                Attendance.attendance_date.desc()
            )
            .all()
        )

    @staticmethod
    def get_by_date(
        db: Session,
        attendance_date: date,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.attendance_date == attendance_date
            )
            .all()
        )

    @staticmethod
    def get_today(
        db: Session,
        staff_id: UUID,
        attendance_date: date,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.staff_id == staff_id,
                Attendance.attendance_date == attendance_date,
            )
            .first()
        )

    @staticmethod
    def create(
        db: Session,
        attendance: Attendance,
    ):
        db.add(attendance)
        db.commit()
        db.refresh(attendance)
        return attendance

    @staticmethod
    def update(
        db: Session,
        attendance: Attendance,
    ):
        db.commit()
        db.refresh(attendance)
        return attendance

    @staticmethod
    def delete(
        db: Session,
        attendance: Attendance,
    ):
        db.delete(attendance)
        db.commit()

    @staticmethod
    def get_by_status(
        db: Session,
        status: str,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.status == status,
            )
            .all()
        )

    @staticmethod
    def get_staff_attendance_between_dates(
        db: Session,
        staff_id: UUID,
        start_date: date,
        end_date: date,
    ):
        return (
            db.query(Attendance)
            .filter(
                Attendance.staff_id == staff_id,
                Attendance.attendance_date >= start_date,
                Attendance.attendance_date <= end_date,
            )
            .order_by(
                Attendance.attendance_date,
            )
            .all()
        )

    @staticmethod
    def count_status(
        db: Session,
        staff_id: UUID,
        status: str,
    ) -> int:
        return (
            db.query(func.count(Attendance.id))
            .filter(
                Attendance.staff_id == staff_id,
                Attendance.status == status,
                Attendance.is_active.is_(True),
            )
            .scalar()
            or 0
        )

    @staticmethod
    def attendance_summary(
        db: Session,
        staff_id: UUID,
    ):
        return {
            "total_present": AttendanceRepository.count_status(
                db,
                staff_id,
                "Present",
            ),
            "total_absent": AttendanceRepository.count_status(
                db,
                staff_id,
                "Absent",
            ),
            "total_late": AttendanceRepository.count_status(
                db,
                staff_id,
                "Late",
            ),
            "total_half_day": AttendanceRepository.count_status(
                db,
                staff_id,
                "Half Day",
            ),
            "total_leave": AttendanceRepository.count_status(
                db,
                staff_id,
                "Leave",
            ),
            "total_remote": AttendanceRepository.count_status(
                db,
                staff_id,
                "Remote",
            ),
        }