from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.db.mixins import (
    UUIDMixin,
    TimestampMixin,
    ActiveMixin,
)


class Office(
    Base,
    UUIDMixin,
    TimestampMixin,
    ActiveMixin,
):
    __tablename__ = "offices"

    name: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
    )

    code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    state: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    address: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    phone: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(120),
        nullable=True,
    )

    is_head_office: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    departments = relationship(
        "Department",
        back_populates="office",
        cascade="all, delete-orphan",
    )

    staff = relationship(
        "Staff",
        back_populates="office",
    )

    products = relationship(
        "Product",
        back_populates="office",
    )

    # Normal stock transactions belonging to this office
    stock_transactions = relationship(
        "StockTransaction",
        back_populates="office",
        foreign_keys="StockTransaction.office_id",
    )

    # Transfers originating from this office
    source_stock_transactions = relationship(
        "StockTransaction",
        back_populates="source_office",
        foreign_keys="StockTransaction.source_office_id",
    )

    # Transfers arriving at this office
    destination_stock_transactions = relationship(
        "StockTransaction",
        back_populates="destination_office",
        foreign_keys="StockTransaction.destination_office_id",
    )

    warehouses = relationship(
        "Warehouse",
        back_populates="office",
    )