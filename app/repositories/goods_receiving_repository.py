from __future__ import annotations

from typing import Optional
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.models.goods_receiving import (
    GoodsReceiving,
    GRNStatus,
)


class GoodsReceivingRepository:

    @staticmethod
    def create(
        db: Session,
        goods_receiving: GoodsReceiving,
    ) -> GoodsReceiving:
        db.add(goods_receiving)
        db.commit()
        db.refresh(goods_receiving)
        return goods_receiving

    @staticmethod
    def get_by_id(
        db: Session,
        grn_id: UUID,
    ) -> Optional[GoodsReceiving]:

        stmt = (
            select(GoodsReceiving)
            .options(
                selectinload(GoodsReceiving.items)
            )
            .where(GoodsReceiving.id == grn_id)
        )

        return db.scalar(stmt)

    @staticmethod
    def get_by_grn_number(
        db: Session,
        grn_number: str,
    ) -> Optional[GoodsReceiving]:

        stmt = (
            select(GoodsReceiving)
            .where(
                GoodsReceiving.grn_number == grn_number
            )
        )

        return db.scalar(stmt)

    @staticmethod
    def list(
        db: Session,
        skip: int = 0,
        limit: int = 20,
    ):

        stmt = (
            select(GoodsReceiving)
            .options(
                selectinload(
                    GoodsReceiving.purchase_order
                )
            )
            .order_by(
                GoodsReceiving.created_at.desc()
            )
            .offset(skip)
            .limit(limit)
        )

        return db.scalars(stmt).all()

    @staticmethod
    def count(db: Session) -> int:

        stmt = (
            select(func.count())
            .select_from(GoodsReceiving)
        )

        return db.scalar(stmt) or 0

    @staticmethod
    def update(
        db: Session,
        goods_receiving: GoodsReceiving,
    ):

        db.commit()
        db.refresh(goods_receiving)

        return goods_receiving

    @staticmethod
    def delete(
        db: Session,
        goods_receiving: GoodsReceiving,
    ):

        db.delete(goods_receiving)
        db.commit()

    @staticmethod
    def update_status(
        db: Session,
        goods_receiving: GoodsReceiving,
        status: GRNStatus,
    ):

        goods_receiving.status = status

        db.commit()
        db.refresh(goods_receiving)

        return goods_receiving