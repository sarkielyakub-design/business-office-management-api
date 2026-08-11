from __future__ import annotations

from sqlalchemy import (
    Boolean,
    ForeignKey,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import UUIDMixin, TimestampMixin
from app.db.session import Base


class Warehouse(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "warehouses"

    code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        index=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    office_id: Mapped[str] = mapped_column(
        ForeignKey("offices.id"),
        nullable=False,
        index=True,
    )

    manager_id: Mapped[str | None] = mapped_column(
        ForeignKey("staff.id"),
        nullable=True,
    )

    address: Mapped[str | None] = mapped_column(
        Text,
    )

    phone: Mapped[str | None] = mapped_column(
        String(30),
    )

    email: Mapped[str | None] = mapped_column(
        String(120),
    )

    is_default: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    office = relationship(
        "Office",
        back_populates="warehouses",
    )

    manager = relationship(
        "Staff",
    )