from __future__ import annotations

from typing import Optional
from uuid import UUID

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse


class WarehouseRepository:

    @staticmethod
    def create(
        db: Session,
        warehouse: Warehouse,
    ) -> Warehouse:
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        return warehouse

    @staticmethod
    def get_by_id(
        db: Session,
        warehouse_id: UUID,
    ) -> Optional[Warehouse]:
        return db.get(Warehouse, warehouse_id)

    @staticmethod
    def get_by_code(
        db: Session,
        code: str,
    ) -> Optional[Warehouse]:
        stmt = select(Warehouse).where(
            Warehouse.code == code
        )

        return db.scalar(stmt)

    @staticmethod
    def list(
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ):
        stmt = (
            select(Warehouse)
            .order_by(Warehouse.created_at.desc())
            .offset(skip)
            .limit(limit)
        )

        return db.scalars(stmt).all()

    @staticmethod
    def search(
        db: Session,
        keyword: str,
        skip: int = 0,
        limit: int = 100,
    ):
        search = f"%{keyword}%"

        stmt = (
            select(Warehouse)
            .where(
                or_(
                    Warehouse.code.ilike(search),
                    Warehouse.name.ilike(search),
                    Warehouse.phone.ilike(search),
                    Warehouse.email.ilike(search),
                )
            )
            .order_by(Warehouse.created_at.desc())
            .offset(skip)
            .limit(limit)
        )

        return db.scalars(stmt).all()

    @staticmethod
    def count(db: Session) -> int:
        stmt = (
            select(func.count())
            .select_from(Warehouse)
        )

        return db.scalar(stmt) or 0

    @staticmethod
    def update(
        db: Session,
        warehouse: Warehouse,
    ) -> Warehouse:
        db.commit()
        db.refresh(warehouse)
        return warehouse

    @staticmethod
    def delete(
        db: Session,
        warehouse: Warehouse,
    ) -> None:
        db.delete(warehouse)
        db.commit()