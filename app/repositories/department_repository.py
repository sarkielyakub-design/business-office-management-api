from uuid import UUID

from sqlalchemy.orm import Session

from app.models.department import Department


class DepartmentRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Department)
            .order_by(Department.name.asc())
        )

    @staticmethod
    def get_by_id(
        db: Session,
        department_id: UUID,
    ):
        return (
            db.query(Department)
            .filter(Department.id == department_id)
            .first()
        )

    @staticmethod
    def get_by_name(
        db: Session,
        office_id: UUID,
        name: str,
    ):
        return (
            db.query(Department)
            .filter(
                Department.office_id == office_id,
                Department.name == name,
            )
            .first()
        )

    @staticmethod
    def get_by_office(
        db: Session,
        office_id: UUID,
    ):
        return (
            db.query(Department)
            .filter(Department.office_id == office_id)
            .order_by(Department.name.asc())
        )

    @staticmethod
    def create(
        db: Session,
        department: Department,
    ):
        db.add(department)
        db.commit()
        db.refresh(department)
        return department

    @staticmethod
    def update(
        db: Session,
        department: Department,
    ):
        db.commit()
        db.refresh(department)
        return department

    @staticmethod
    def delete(
        db: Session,
        department: Department,
    ):
        db.delete(department)
        db.commit()