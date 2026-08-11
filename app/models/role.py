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
    from app.models.role_permission import RolePermission


class Role(
    Base,
    UUIDMixin,
    TimestampMixin,
    SoftDeleteMixin,
    ActiveMixin,
):
    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    users: Mapped[list["UserRole"]] = relationship(
        "UserRole",
        back_populates="role",
        cascade="all, delete-orphan",
    )

    permissions: Mapped[list["RolePermission"]] = relationship(
        "RolePermission",
        back_populates="role",
        cascade="all, delete-orphan",
    )