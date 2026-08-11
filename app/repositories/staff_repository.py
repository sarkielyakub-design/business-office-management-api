from uuid import UUID

from sqlalchemy.orm import Session

from app.models.staff import Staff


class StaffRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Staff)
            .order_by(Staff.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        staff_id: UUID,
    ):
        return (
            db.query(Staff)
            .filter(Staff.id == staff_id)
            .first()
        )

    @staticmethod
    def get_by_staff_number(
        db: Session,
        staff_number: str,
    ):
        return (
            db.query(Staff)
            .filter(Staff.staff_number == staff_number)
            .first()
        )

    @staticmethod
    def get_by_email(
        db: Session,
        email: str,
    ):
        return (
            db.query(Staff)
            .filter(Staff.email == email)
            .first()
        )

    @staticmethod
    def get_by_phone(
        db: Session,
        phone: str,
    ):
        return (
            db.query(Staff)
            .filter(Staff.phone == phone)
            .first()
        )

    @staticmethod
    def get_by_office(
        db: Session,
        office_id: UUID,
    ):
        return (
            db.query(Staff)
            .filter(Staff.office_id == office_id)
            .order_by(Staff.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_department(
        db: Session,
        department_id: UUID,
    ):
        return (
            db.query(Staff)
            .filter(Staff.department_id == department_id)
            .order_by(Staff.created_at.desc())
            .all()
        )

    @staticmethod
    def create(
        db: Session,
        staff: Staff,
    ):
        db.add(staff)
        db.commit()
        db.refresh(staff)

        return staff

    @staticmethod
    def update(
        db: Session,
        staff: Staff,
    ):
        db.commit()
        db.refresh(staff)

        return staff

    @staticmethod
    def delete(
        db: Session,
        staff: Staff,
    ):
        db.delete(staff)
        db.commit()

        return {
            "success": True,
            "message": "Staff deleted successfully",
        }