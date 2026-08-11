from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.db.mixins import UUIDMixin, TimestampMixin


class ProductCategory(
    Base,
    UUIDMixin,
    TimestampMixin,
):
    __tablename__ = "product_categories"

    name = Column(
        String(150),
        nullable=False,
        unique=True,
        index=True,
    )

    description = Column(
        String(500),
        nullable=True,
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan",
    )