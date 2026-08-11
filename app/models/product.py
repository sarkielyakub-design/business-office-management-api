from decimal import Decimal

from sqlalchemy import (
    Boolean,
    Column,
    ForeignKey,
    Numeric,
    String,
    Text,
)

from sqlalchemy.orm import relationship

from app.db.base import Base
from app.db.mixins import UUIDMixin, TimestampMixin


class Product(
    Base,
    UUIDMixin,
    TimestampMixin,
):
    __tablename__ = "products"

    category_id = Column(
        ForeignKey(
            "product_categories.id",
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

    name = Column(
        String(200),
        nullable=False,
        index=True,
    )

    sku = Column(
        String(100),
        nullable=False,
        unique=True,
        index=True,
    )

    barcode = Column(
        String(100),
        nullable=True,
        unique=True,
        index=True,
    )

    unit = Column(
        String(50),
        nullable=False,
        default="PCS",
    )

    description = Column(
        Text,
        nullable=True,
    )

    cost_price = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    selling_price = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    current_stock = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    minimum_stock = Column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
    )

    image = Column(
        String(500),
        nullable=True,
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    # Product category
    category = relationship(
        "ProductCategory",
        back_populates="products",
    )

    # Office
    office = relationship(
        "Office",
        back_populates="products",
    )

    # Inventory transactions
    stock_transactions = relationship(
        "StockTransaction",
        back_populates="product",
        cascade="all, delete-orphan",
    )

    # Purchase order items
    purchase_order_items = relationship(
        "PurchaseOrderItem",
        back_populates="product",
    )