from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.purchase_order_item import PurchaseOrderItem


class PurchaseOrderItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, item: PurchaseOrderItem):
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get_by_id(self, item_id):
        return self.db.get(PurchaseOrderItem, item_id)

    def get_by_purchase_order(
        self,
        purchase_order_id,
    ):
        stmt = (
            select(PurchaseOrderItem)
            .where(
                PurchaseOrderItem.purchase_order_id == purchase_order_id
            )
        )

        return self.db.scalars(stmt).all()

    def update(self, item):
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item):
        self.db.delete(item)
        self.db.commit()

    def count(self):
        stmt = select(func.count()).select_from(PurchaseOrderItem)
        return self.db.scalar(stmt)