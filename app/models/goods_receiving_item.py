from __future__ import annotations

from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import UUIDMixin, TimestampMixin
from app.db.session import Base


class GoodsReceivingItem(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "goods_receiving_items"

    goods_receiving_id: Mapped[str] = mapped_column(
        ForeignKey("goods_receivings.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    purchase_order_item_id: Mapped[str] = mapped_column(
        ForeignKey("purchase_order_items.id"),
        nullable=False,
        index=True,
    )

    ordered_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
    )

    received_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
    )

    accepted_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
        nullable=False,
    )

    damaged_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
        nullable=False,
    )

    rejected_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
        nullable=False,
    )

    remaining_quantity: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
        nullable=False,
    )

    goods_receiving = relationship(
        "GoodsReceiving",
        back_populates="items",
    )

    purchase_order_item = relationship(
        "PurchaseOrderItem",
        back_populates="goods_receiving_items",
    )