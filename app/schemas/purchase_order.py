from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.purchase_order import PurchaseOrderStatus


class PurchaseOrderBase(BaseModel):
    supplier_id: UUID
    order_date: date
    expected_delivery_date: Optional[date] = None
    discount: Decimal = Decimal("0.00")
    tax: Decimal = Decimal("0.00")
    notes: Optional[str] = None


class PurchaseOrderCreate(PurchaseOrderBase):
    pass


class PurchaseOrderUpdate(BaseModel):
    supplier_id: Optional[UUID] = None
    order_date: Optional[date] = None
    expected_delivery_date: Optional[date] = None
    status: Optional[PurchaseOrderStatus] = None
    discount: Optional[Decimal] = None
    tax: Optional[Decimal] = None
    notes: Optional[str] = None


class PurchaseOrderResponse(PurchaseOrderBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    po_number: str
    status: PurchaseOrderStatus
    subtotal: Decimal
    total_amount: Decimal
    created_by_id: UUID
    approved_by_id: Optional[UUID]
    created_at: datetime
    updated_at: datetime


class PurchaseOrderListResponse(BaseModel):
    items: list[PurchaseOrderResponse]
    total: int