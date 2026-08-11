from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.purchase_order import PurchaseOrder, PurchaseOrderStatus
from app.models.purchase_order_item import PurchaseOrderItem
from app.repositories.purchase_order_item_repository import PurchaseOrderItemRepository
from app.schemas.purchase_order_item import (
    PurchaseOrderItemCreate,
    PurchaseOrderItemUpdate,
)


class PurchaseOrderItemService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = PurchaseOrderItemRepository(db)

    def get_purchase_order(
        self,
        purchase_order_id: UUID,
    ) -> PurchaseOrder:

        purchase_order = self.db.get(
            PurchaseOrder,
            purchase_order_id,
        )

        if not purchase_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Purchase order not found.",
            )

        return purchase_order

    def get_product(
        self,
        product_id: UUID,
    ) -> Product:

        product = self.db.get(Product, product_id)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )

        return product

    def calculate_line_total(
        self,
        quantity: Decimal,
        unit_price: Decimal,
        discount: Decimal,
        tax: Decimal,
    ) -> Decimal:

        return (quantity * unit_price) - discount + tax

    def recalculate_purchase_order(
        self,
        purchase_order: PurchaseOrder,
    ):

        subtotal = Decimal("0.00")

        for item in purchase_order.items:
            subtotal += item.line_total

        purchase_order.subtotal = subtotal

        purchase_order.total_amount = (
            subtotal
            - purchase_order.discount
            + purchase_order.tax
        )

        self.db.commit()
        self.db.refresh(purchase_order)

    def create_item(
        self,
        purchase_order_id: UUID,
        payload: PurchaseOrderItemCreate,
    ):

        purchase_order = self.get_purchase_order(
            purchase_order_id,
        )

        if purchase_order.status == PurchaseOrderStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail="Completed purchase orders cannot be modified.",
            )

        self.get_product(payload.product_id)

        existing = self.db.scalar(
            select(PurchaseOrderItem).where(
                PurchaseOrderItem.purchase_order_id == purchase_order_id,
                PurchaseOrderItem.product_id == payload.product_id,
            )
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Product already exists in this purchase order.",
            )

        line_total = self.calculate_line_total(
            payload.quantity,
            payload.unit_price,
            payload.discount,
            payload.tax,
        )

        item = PurchaseOrderItem(
            purchase_order_id=purchase_order_id,
            product_id=payload.product_id,
            quantity=payload.quantity,
            unit_price=payload.unit_price,
            discount=payload.discount,
            tax=payload.tax,
            line_total=line_total,
        )

        item = self.repository.create(item)

        self.db.refresh(purchase_order)

        self.recalculate_purchase_order(
            purchase_order,
        )

        return item

    def update_item(
        self,
        item_id: UUID,
        payload: PurchaseOrderItemUpdate,
    ):

        item = self.repository.get_by_id(item_id)

        if not item:
            raise HTTPException(
                status_code=404,
                detail="Purchase order item not found.",
            )

        purchase_order = item.purchase_order

        if purchase_order.status == PurchaseOrderStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail="Completed purchase orders cannot be modified.",
            )

        data = payload.model_dump(exclude_unset=True)

        for key, value in data.items():
            setattr(item, key, value)

        item.line_total = self.calculate_line_total(
            item.quantity,
            item.unit_price,
            item.discount,
            item.tax,
        )

        item = self.repository.update(item)

        self.db.refresh(purchase_order)

        self.recalculate_purchase_order(
            purchase_order,
        )

        return item

    def delete_item(
        self,
        item_id: UUID,
    ):

        item = self.repository.get_by_id(item_id)

        if not item:
            raise HTTPException(
                status_code=404,
                detail="Purchase order item not found.",
            )

        purchase_order = item.purchase_order

        if purchase_order.status == PurchaseOrderStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail="Completed purchase orders cannot be modified.",
            )

        self.repository.delete(item)

        self.db.refresh(purchase_order)

        self.recalculate_purchase_order(
            purchase_order,
        )

    def list_items(
        self,
        purchase_order_id: UUID,
    ):
        return self.repository.get_by_purchase_order(
            purchase_order_id,
        )