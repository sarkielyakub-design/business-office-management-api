from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.goods_receiving_item import GoodsReceivingItem


class GoodsReceivingItemRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, item: GoodsReceivingItem):

        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)

        return item

    def get_by_id(self, item_id):

        return self.db.get(
            GoodsReceivingItem,
            item_id,
        )

    def list_by_grn(
        self,
        grn_id,
    ):

        stmt = (
            select(GoodsReceivingItem)
            .where(
                GoodsReceivingItem.goods_receiving_id == grn_id
            )
        )

        return self.db.scalars(stmt).all()

    def update(
        self,
        item,
    ):

        self.db.commit()
        self.db.refresh(item)

        return item

    def delete(
        self,
        item,
    ):

        self.db.delete(item)
        self.db.commit()

    def count(self):

        stmt = (
            select(func.count())
            .select_from(GoodsReceivingItem)
        )

        return self.db.scalar(stmt)