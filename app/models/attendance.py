from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.db.mixins import UUIDMixin


class Attendance(UUIDMixin, Base):
    __tablename__ = "attendance"

    staff_id = Column(
        UUID(as_uuid=True),
        ForeignKey("staff.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    attendance_date = Column(
        Date,
        nullable=False,
        index=True,
    )

    clock_in = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    clock_out = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    break_start = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    break_end = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    total_hours = Column(
        Float,
        nullable=False,
        default=0,
    )

    overtime_hours = Column(
        Float,
        nullable=False,
        default=0,
    )

    status = Column(
        String(30),
        nullable=False,
        default="Present",
    )

    remarks = Column(
        Text,
        nullable=True,
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    staff = relationship(
        "Staff",
        back_populates="attendance",
    )