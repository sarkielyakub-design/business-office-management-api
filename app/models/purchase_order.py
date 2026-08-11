from __future__ import annotations

import enum
from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Enum, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import TimestampMixin, UUIDMixin
from app.db.session import Base


class PurchaseOrderStatus(str, enum.Enum):
    DRAFT = "draft"
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    ORDERED = "ordered"
    PARTIALLY_RECEIVED = "partially_received"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class PurchaseOrder(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "purchase_orders"

    po_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    supplier_id: Mapped[str] = mapped_column(
        ForeignKey("suppliers.id"),
        nullable=False,
    )

    order_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    expected_delivery_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    status: Mapped[PurchaseOrderStatus] = mapped_column(
        Enum(PurchaseOrderStatus),
        default=PurchaseOrderStatus.DRAFT,
        nullable=False,
    )

    subtotal: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
    )

    discount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
    )

    tax: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
    )

    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        default=0,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_by_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    approved_by_id: Mapped[str | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
    )

    # Supplier
    supplier = relationship(
        "Supplier",
        back_populates="purchase_orders",
    )

    # User who created the PO
    created_by = relationship(
        "User",
        foreign_keys=[created_by_id],
    )

    # User who approved the PO
    approved_by = relationship(
        "User",
        foreign_keys=[approved_by_id],
    )

    # Purchase order items
    items = relationship(
        "PurchaseOrderItem",
        back_populates="purchase_order",
        cascade="all, delete-orphan",
    )

    # Goods receiving records
    goods_receivings = relationship(
        "GoodsReceiving",
        back_populates="purchase_order",
        cascade="all, delete-orphan",
    )