from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class StockTransactionType(str, Enum):
    STOCK_IN = "STOCK_IN"
    STOCK_OUT = "STOCK_OUT"
    ADJUSTMENT = "ADJUSTMENT"
    TRANSFER = "TRANSFER"
    RETURN = "RETURN"
    DAMAGE = "DAMAGE"


class StockTransactionBase(BaseModel):
    product_id: UUID
    office_id: UUID
    staff_id: Optional[UUID] = None

    transaction_type: StockTransactionType

    quantity: Decimal
    unit_cost: Decimal = Decimal("0.00")

    reference: Optional[str] = None
    remarks: Optional[str] = None


class StockTransactionCreate(StockTransactionBase):
    pass


class StockTransactionUpdate(BaseModel):
    reference: Optional[str] = None
    remarks: Optional[str] = None


class StockTransactionResponse(BaseModel):
    id: UUID

    product_id: UUID
    office_id: UUID
    staff_id: Optional[UUID]

    transaction_type: StockTransactionType

    quantity: Decimal
    unit_cost: Decimal

    reference: Optional[str]
    remarks: Optional[str]

    created_at: Optional[datetime]

    model_config = ConfigDict(
        from_attributes=True
    )


class StockTransactionListResponse(BaseModel):
    total: int
    items: list[StockTransactionResponse]