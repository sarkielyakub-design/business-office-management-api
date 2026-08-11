from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import (
    UUIDMixin,
    TimestampMixin,
    SoftDeleteMixin,
    ActiveMixin,
)
from app.db.session import Base


if TYPE_CHECKING:
    from app.models.user_role import UserRole
    from app.models.staff import Staff


class User(
    Base,
    UUIDMixin,
    TimestampMixin,
    SoftDeleteMixin,
    ActiveMixin,
):
    __tablename__ = "users"

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )

    phone: Mapped[str | None] = mapped_column(
        String(20),
        unique=True,
        nullable=True,
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    is_verified: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    last_login: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    roles: Mapped[list["UserRole"]] = relationship(
        "UserRole",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    staff: Mapped["Staff | None"] = relationship(
        "Staff",
        back_populates="user",
        uselist=False,
    )