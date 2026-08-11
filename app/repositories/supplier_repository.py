from __future__ import annotations

from typing import Optional

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.supplier import Supplier


class SupplierRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, supplier: Supplier) -> Supplier:
        self.db.add(supplier)
        self.db.commit()
        self.db.refresh(supplier)
        return supplier

    def get_by_id(self, supplier_id):
        return self.db.get(Supplier, supplier_id)

    def get_by_supplier_code(
        self,
        supplier_code: str,
    ) -> Optional[Supplier]:
        stmt = select(Supplier).where(
            Supplier.supplier_code == supplier_code
        )
        return self.db.scalar(stmt)

    def get_by_company_name(
        self,
        company_name: str,
    ) -> Optional[Supplier]:
        stmt = select(Supplier).where(
            Supplier.company_name == company_name
        )
        return self.db.scalar(stmt)

    def get_by_email(
        self,
        email: str,
    ) -> Optional[Supplier]:
        stmt = select(Supplier).where(
            Supplier.email == email
        )
        return self.db.scalar(stmt)

    def get_all(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        stmt = (
            select(Supplier)
            .order_by(Supplier.company_name)
            .offset(skip)
            .limit(limit)
        )

        return self.db.scalars(stmt).all()

    def count(self) -> int:
        stmt = select(func.count()).select_from(Supplier)
        return self.db.scalar(stmt)

    def search(
        self,
        keyword: str,
        skip: int = 0,
        limit: int = 20,
    ):
        stmt = (
            select(Supplier)
            .where(
                or_(
                    Supplier.company_name.ilike(f"%{keyword}%"),
                    Supplier.contact_person.ilike(f"%{keyword}%"),
                    Supplier.phone.ilike(f"%{keyword}%"),
                    Supplier.email.ilike(f"%{keyword}%"),
                    Supplier.supplier_code.ilike(f"%{keyword}%"),
                )
            )
            .offset(skip)
            .limit(limit)
        )

        return self.db.scalars(stmt).all()

    def update(
        self,
        supplier: Supplier,
    ) -> Supplier:
        self.db.commit()
        self.db.refresh(supplier)
        return supplier

    def delete(
        self,
        supplier: Supplier,
    ):
        self.db.delete(supplier)
        self.db.commit()

    def activate(
        self,
        supplier: Supplier,
    ) -> Supplier:
        supplier.is_active = True
        self.db.commit()
        self.db.refresh(supplier)
        return supplier

    def deactivate(
        self,
        supplier: Supplier,
    ) -> Supplier:
        supplier.is_active = False
        self.db.commit()
        self.db.refresh(supplier)
        return supplier