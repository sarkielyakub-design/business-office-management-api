from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    category_id: UUID
    office_id: UUID

    name: str
    sku: str

    barcode: Optional[str] = None
    unit: str = "PCS"

    description: Optional[str] = None

    cost_price: Decimal
    selling_price: Decimal

    minimum_stock: Decimal = Decimal("0.00")

    image: Optional[str] = None


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    category_id: Optional[UUID] = None
    office_id: Optional[UUID] = None

    name: Optional[str] = None
    sku: Optional[str] = None
    barcode: Optional[str] = None
    unit: Optional[str] = None

    description: Optional[str] = None

    cost_price: Optional[Decimal] = None
    selling_price: Optional[Decimal] = None

    minimum_stock: Optional[Decimal] = None

    image: Optional[str] = None

    is_active: Optional[bool] = None


class ProductResponse(BaseModel):
    id: UUID

    category_id: UUID
    office_id: UUID

    name: str
    sku: str
    barcode: Optional[str]

    unit: str

    description: Optional[str]

    cost_price: Decimal
    selling_price: Decimal

    current_stock: Decimal
    minimum_stock: Decimal

    image: Optional[str]

    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )


class ProductListResponse(BaseModel):
    total: int
    items: list[ProductResponse]