from __future__ import annotations

from typing import Optional

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.purchase_order import (
    PurchaseOrder,
    PurchaseOrderStatus,
)


class PurchaseOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, purchase_order: PurchaseOrder) -> PurchaseOrder:
        self.db.add(purchase_order)
        self.db.commit()
        self.db.refresh(purchase_order)
        return purchase_order

    def get_by_id(self, purchase_order_id):
        return self.db.get(PurchaseOrder, purchase_order_id)

    def get_by_po_number(
        self,
        po_number: str,
    ) -> Optional[PurchaseOrder]:
        stmt = select(PurchaseOrder).where(
            PurchaseOrder.po_number == po_number
        )
        return self.db.scalar(stmt)

    def list(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        stmt = (
            select(PurchaseOrder)
            .order_by(PurchaseOrder.created_at.desc())
            .offset(skip)
            .limit(limit)
        )

        return self.db.scalars(stmt).all()

    def count(self):
        stmt = select(func.count()).select_from(PurchaseOrder)
        return self.db.scalar(stmt)

    def search(
        self,
        keyword: str,
        skip: int = 0,
        limit: int = 20,
    ):
        stmt = (
            select(PurchaseOrder)
            .join(PurchaseOrder.supplier)
            .where(
                or_(
                    PurchaseOrder.po_number.ilike(f"%{keyword}%"),
                )
            )
            .offset(skip)
            .limit(limit)
        )

        return self.db.scalars(stmt).all()

    def update(
        self,
        purchase_order: PurchaseOrder,
    ) -> PurchaseOrder:
        self.db.commit()
        self.db.refresh(purchase_order)
        return purchase_order

    def delete(
        self,
        purchase_order: PurchaseOrder,
    ):
        self.db.delete(purchase_order)
        self.db.commit()

    def update_status(
        self,
        purchase_order: PurchaseOrder,
        status: PurchaseOrderStatus,
    ) -> PurchaseOrder:
        purchase_order.status = status
        self.db.commit()
        self.db.refresh(purchase_order)
        return purchase_order

    def approve(self, purchase_order: PurchaseOrder):
        return self.update_status(
            purchase_order,
            PurchaseOrderStatus.APPROVED,
        )

    def reject(self, purchase_order: PurchaseOrder):
        return self.update_status(
            purchase_order,
            PurchaseOrderStatus.REJECTED,
        )

    def order(self, purchase_order: PurchaseOrder):
        return self.update_status(
            purchase_order,
            PurchaseOrderStatus.ORDERED,
        )

    def complete(self, purchase_order: PurchaseOrder):
        return self.update_status(
            purchase_order,
            PurchaseOrderStatus.COMPLETED,
        )

    def cancel(self, purchase_order: PurchaseOrder):
        return self.update_status(
            purchase_order,
            PurchaseOrderStatus.CANCELLED,
        )