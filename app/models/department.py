from uuid import UUID

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.db.mixins import UUIDMixin, TimestampMixin, ActiveMixin


class Department(
    Base,
    UUIDMixin,
    TimestampMixin,
    ActiveMixin,
):
    __tablename__ = "departments"

    office_id: Mapped[UUID] = mapped_column(
        ForeignKey("offices.id", ondelete="CASCADE"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    office = relationship(
        "Office",
        back_populates="departments",
    )
    staff = relationship(
    "Staff",
    back_populates="department",
)