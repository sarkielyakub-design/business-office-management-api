from decimal import Decimal
from enum import Enum

from sqlalchemy import (
    Column,
    Enum as SqlEnum,
    ForeignKey,
    Numeric,
    String,
    Text,
)

from sqlalchemy.orm import relationship

from app.db.base import Base
from app.db.mixins import (
    UUIDMixin,
    TimestampMixin,
)


class StockTransactionType(str, Enum):
    STOCK_IN = "STOCK_IN"
    STOCK_OUT = "STOCK_OUT"
    ADJUSTMENT = "ADJUSTMENT"
    TRANSFER = "TRANSFER"
    RETURN = "RETURN"
    DAMAGE = "DAMAGE"


class StockTransaction(
    Base,
    UUIDMixin,
    TimestampMixin,
):
    __tablename__ = "stock_transactions"

    product_id = Column(
        ForeignKey(
            "products.id",
            ondelete="RESTRICT",
        ),
        nullable=False,
        index=True,
    )

    office_id = Column(
        ForeignKey(
            "offices.id",
            ondelete="RESTRICT",
        ),
        nullable=False,
        index=True,
    )

    staff_id = Column(
        ForeignKey(
            "staff.id",
            ondelete="SET NULL",
        ),
        nullable=True,
        index=True,
    )

    transaction_type = Column(
        SqlEnum(StockTransactionType),
        nullable=False,
    )

    quantity = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    unit_cost = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    reference = Column(
        String(100),
        nullable=True,
    )

    remarks = Column(
        Text,
        nullable=True,
    )

    # Transfer source office
    source_office_id = Column(
        ForeignKey(
            "offices.id",
            ondelete="RESTRICT",
        ),
        nullable=True,
        index=True,
    )

    # Transfer destination office
    destination_office_id = Column(
        ForeignKey(
            "offices.id",
            ondelete="RESTRICT",
        ),
        nullable=True,
        index=True,
    )

    # Product relationship
    product = relationship(
        "Product",
        back_populates="stock_transactions",
    )

    # Main office relationship
    office = relationship(
        "Office",
        back_populates="stock_transactions",
        foreign_keys=[office_id],
    )

    # Source office relationship
    source_office = relationship(
        "Office",
        back_populates="source_stock_transactions",
        foreign_keys=[source_office_id],
    )

    # Destination office relationship
    destination_office = relationship(
        "Office",
        back_populates="destination_stock_transactions",
        foreign_keys=[destination_office_id],
    )

    # Staff relationship
    staff = relationship(
        "Staff",
        back_populates="stock_transactions",
    )