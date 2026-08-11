from __future__ import annotations

from datetime import datetime
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.purchase_order import (
    PurchaseOrder,
    PurchaseOrderStatus,
)
from app.repositories.purchase_order_repository import PurchaseOrderRepository
from app.repositories.supplier_repository import SupplierRepository
from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderUpdate,
)


class PurchaseOrderService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = PurchaseOrderRepository(db)
        self.supplier_repository = SupplierRepository(db)

    def generate_po_number(self) -> str:
        year = datetime.now().year
        count = self.repository.count() + 1
        return f"PO-{year}-{count:05d}"

    def create_purchase_order(
        self,
        payload: PurchaseOrderCreate,
        created_by_id: UUID,
    ) -> PurchaseOrder:

        supplier = self.supplier_repository.get_by_id(
            payload.supplier_id
        )

        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Supplier not found.",
            )

        purchase_order = PurchaseOrder(
            po_number=self.generate_po_number(),
            supplier_id=payload.supplier_id,
            order_date=payload.order_date,
            expected_delivery_date=payload.expected_delivery_date,
            notes=payload.notes,
            discount=payload.discount,
            tax=payload.tax,
            subtotal=0,
            total_amount=0,
            created_by_id=created_by_id,
            status=PurchaseOrderStatus.DRAFT,
        )

        return self.repository.create(purchase_order)

    def get_purchase_order(
        self,
        purchase_order_id: UUID,
    ) -> PurchaseOrder:

        purchase_order = self.repository.get_by_id(
            purchase_order_id
        )

        if not purchase_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Purchase order not found.",
            )

        return purchase_order

    def list_purchase_orders(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        return {
            "items": self.repository.list(skip, limit),
            "total": self.repository.count(),
        }

    def search_purchase_orders(
        self,
        keyword: str,
        skip: int = 0,
        limit: int = 20,
    ):
        return self.repository.search(
            keyword,
            skip,
            limit,
        )

    def update_purchase_order(
        self,
        purchase_order_id: UUID,
        payload: PurchaseOrderUpdate,
    ) -> PurchaseOrder:

        purchase_order = self.get_purchase_order(
            purchase_order_id
        )

        if purchase_order.status == PurchaseOrderStatus.COMPLETED:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Completed purchase orders cannot be edited.",
            )

        data = payload.model_dump(exclude_unset=True)

        for key, value in data.items():
            setattr(purchase_order, key, value)

        return self.repository.update(purchase_order)

    def approve_purchase_order(
        self,
        purchase_order_id: UUID,
        approved_by_id: UUID,
    ):

        purchase_order = self.get_purchase_order(
            purchase_order_id
        )

        purchase_order.approved_by_id = approved_by_id

        return self.repository.approve(
            purchase_order,
        )

    def reject_purchase_order(
        self,
        purchase_order_id: UUID,
    ):
        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        return self.repository.reject(
            purchase_order,
        )

    def mark_as_ordered(
        self,
        purchase_order_id: UUID,
    ):
        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        return self.repository.order(
            purchase_order,
        )

    def complete_purchase_order(
        self,
        purchase_order_id: UUID,
    ):
        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        return self.repository.complete(
            purchase_order,
        )

    def cancel_purchase_order(
        self,
        purchase_order_id: UUID,
    ):
        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        return self.repository.cancel(
            purchase_order,
        )

    def delete_purchase_order(
        self,
        purchase_order_id: UUID,
    ):

        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        if purchase_order.status != PurchaseOrderStatus.DRAFT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only draft purchase orders can be deleted.",
            )

        self.repository.delete(
            purchase_order,
        )