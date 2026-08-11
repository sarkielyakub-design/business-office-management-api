from uuid import UUID
from sqlalchemy.orm import Session

from app.models.role import Role


class RoleRepository:

    @staticmethod
    def get_all(db: Session):
        return db.query(Role).order_by(Role.name).all()

    @staticmethod
    def get_by_id(db: Session, role_id: UUID):
        return db.query(Role).filter(Role.id == role_id).first()

    @staticmethod
    def get_by_name(db: Session, name: str):
        return db.query(Role).filter(Role.name == name).first()

    @staticmethod
    def create(db: Session, role: Role):
        db.add(role)
        db.commit()
        db.refresh(role)
        return role

    @staticmethod
    def update(db: Session, role: Role):
        db.commit()
        db.refresh(role)
        return role

    @staticmethod
    def delete(db: Session, role: Role):
        db.delete(role)
        db.commit()