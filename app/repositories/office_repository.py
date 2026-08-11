from uuid import UUID

from sqlalchemy.orm import Session

from app.models.office import Office


class OfficeRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Office)
            .order_by(Office.name.asc())
        )

    @staticmethod
    def get_by_id(
        db: Session,
        office_id: UUID,
    ):
        return (
            db.query(Office)
            .filter(Office.id == office_id)
            .first()
        )

    @staticmethod
    def get_by_code(
        db: Session,
        code: str,
    ):
        return (
            db.query(Office)
            .filter(Office.code == code)
            .first()
        )

    @staticmethod
    def get_by_name(
        db: Session,
        name: str,
    ):
        return (
            db.query(Office)
            .filter(Office.name == name)
            .first()
        )

    @staticmethod
    def get_head_office(db: Session):
        return (
            db.query(Office)
            .filter(Office.is_head_office.is_(True))
            .first()
        )

    @staticmethod
    def create(
        db: Session,
        office: Office,
    ):
        db.add(office)
        db.commit()
        db.refresh(office)
        return office

    @staticmethod
    def update(
        db: Session,
        office: Office,
    ):
        db.commit()
        db.refresh(office)
        return office

    @staticmethod
    def delete(
        db: Session,
        office: Office,
    ):
        db.delete(office)
        db.commit()