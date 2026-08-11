from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mixins import (
    UUIDMixin,
    TimestampMixin,
)
from app.db.session import Base

if TYPE_CHECKING:
    from app.models.role_permission import RolePermission


class Permission(
    Base,
    UUIDMixin,
    TimestampMixin,
):
    __tablename__ = "permissions"

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    roles: Mapped[list["RolePermission"]] = relationship(
        "RolePermission",
        back_populates="permission",
        cascade="all, delete-orphan",
    )