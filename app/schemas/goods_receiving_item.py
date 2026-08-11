from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class GoodsReceivingItemBase(BaseModel):
    purchase_order_item_id: UUID
    received_quantity: Decimal
    damaged_quantity: Decimal = Decimal("0.00")
    rejected_quantity: Decimal = Decimal("0.00")


class GoodsReceivingItemCreate(GoodsReceivingItemBase):
    pass


class GoodsReceivingItemUpdate(BaseModel):
    received_quantity: Decimal | None = None
    damaged_quantity: Decimal | None = None
    rejected_quantity: Decimal | None = None


class GoodsReceivingItemResponse(GoodsReceivingItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    goods_receiving_id: UUID
    ordered_quantity: Decimal
    accepted_quantity: Decimal
    remaining_quantity: Decimal
    created_at: datetime
    updated_at: datetime


class GoodsReceivingItemListResponse(BaseModel):
    items: list[GoodsReceivingItemResponse]
    total: int