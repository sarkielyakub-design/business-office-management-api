from __future__ import annotations

import enum
from datetime import date

from sqlalchemy import Date, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import TimestampMixin, UUIDMixin
from app.db.session import Base


class GRNStatus(str, enum.Enum):
    DRAFT = "draft"
    RECEIVED = "received"
    PARTIAL = "partial"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class GoodsReceiving(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "goods_receivings"

    grn_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    purchase_order_id: Mapped[str] = mapped_column(
        ForeignKey("purchase_orders.id"),
        nullable=False,
    )

    received_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    status: Mapped[GRNStatus] = mapped_column(
        Enum(GRNStatus),
        default=GRNStatus.DRAFT,
        nullable=False,
    )

    remarks: Mapped[str | None] = mapped_column(
        Text,
    )

    received_by_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    purchase_order = relationship(
        "PurchaseOrder",
        back_populates="goods_receivings",
    )

    received_by = relationship(
        "User",
    )

    items = relationship(
        "GoodsReceivingItem",
        back_populates="goods_receiving",
        cascade="all, delete-orphan",
    )
    items = relationship(
    "GoodsReceivingItem",
    back_populates="goods_receiving",
    cascade="all, delete-orphan",
)