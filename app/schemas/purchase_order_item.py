from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PurchaseOrderItemBase(BaseModel):
    product_id: UUID
    quantity: Decimal
    unit_price: Decimal
    discount: Decimal = Decimal("0.00")
    tax: Decimal = Decimal("0.00")


class PurchaseOrderItemCreate(PurchaseOrderItemBase):
    pass


class PurchaseOrderItemUpdate(BaseModel):
    quantity: Decimal | None = None
    unit_price: Decimal | None = None
    discount: Decimal | None = None
    tax: Decimal | None = None


class PurchaseOrderItemResponse(PurchaseOrderItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    purchase_order_id: UUID
    line_total: Decimal
    created_at: datetime
    updated_at: datetime


class PurchaseOrderItemListResponse(BaseModel):
    items: list[PurchaseOrderItemResponse]
    total: int