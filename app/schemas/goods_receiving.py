from __future__ import annotations

from datetime import date, datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.goods_receiving import GRNStatus


class GoodsReceivingBase(BaseModel):
    purchase_order_id: UUID
    received_date: date
    remarks: Optional[str] = None


class GoodsReceivingCreate(GoodsReceivingBase):
    pass


class GoodsReceivingUpdate(BaseModel):
    received_date: Optional[date] = None
    remarks: Optional[str] = None
    status: Optional[GRNStatus] = None


class GoodsReceivingResponse(GoodsReceivingBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    grn_number: str
    status: GRNStatus
    received_by_id: UUID
    created_at: datetime
    updated_at: datetime


class GoodsReceivingListResponse(BaseModel):
    items: list[GoodsReceivingResponse]
    total: int