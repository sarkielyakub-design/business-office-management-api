from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.goods_receiving_item import GoodsReceivingItem

from app.repositories.goods_receiving_repository import (
    GoodsReceivingRepository,
)
from app.repositories.goods_receiving_item_repository import (
    GoodsReceivingItemRepository,
)
from app.repositories.purchase_order_item_repository import (
    PurchaseOrderItemRepository,
)
from app.repositories.product_repository import ProductRepository

from app.schemas.goods_receiving_item import (
    GoodsReceivingItemCreate,
    GoodsReceivingItemUpdate,
)

from app.services.inventory_service import InventoryService
from app.services.stock_transaction_service import StockTransactionService


class GoodsReceivingItemService:

    @staticmethod
    def list_items(
        db: Session,
        grn_id: UUID,
    ):
        return GoodsReceivingItemRepository.list_by_grn(
            db,
            grn_id,
        )

    @staticmethod
    def get_item(
        db: Session,
        item_id: UUID,
    ):
        item = GoodsReceivingItemRepository.get_by_id(
            db,
            item_id,
        )

        if not item:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving item not found.",
            )

        return item

    @staticmethod
    def create_item(
        db: Session,
        grn_id: UUID,
        request: GoodsReceivingItemCreate,
        current_user,
    ):
        # Validate Goods Receiving
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        # Validate Purchase Order Item
        po_item = PurchaseOrderItemRepository.get_by_id(
            db,
            request.purchase_order_item_id,
        )

        if not po_item:
            raise HTTPException(
                status_code=404,
                detail="Purchase order item not found.",
            )

        # Remaining Quantity
        remaining = (
            po_item.quantity
            - po_item.received_quantity
        )

        if request.received_quantity > remaining:
            raise HTTPException(
                status_code=400,
                detail="Received quantity exceeds remaining quantity.",
            )

        # Calculate Accepted Quantity
        accepted = (
            request.received_quantity
            - request.damaged_quantity
            - request.rejected_quantity
        )

        remaining_quantity = (
            remaining
            - request.received_quantity
        )

        # Create Goods Receiving Item
        item = GoodsReceivingItem(
            goods_receiving_id=grn.id,
            purchase_order_item_id=po_item.id,
            ordered_quantity=po_item.quantity,
            received_quantity=request.received_quantity,
            accepted_quantity=accepted,
            damaged_quantity=request.damaged_quantity,
            rejected_quantity=request.rejected_quantity,
            remaining_quantity=remaining_quantity,
        )

        # Update Purchase Order Item
        po_item.received_quantity += request.received_quantity
        po_item.remaining_quantity = remaining_quantity

        # Update Inventory
        product = ProductRepository.get_by_id(
            db,
            po_item.product_id,
        )

        inventory = InventoryService(db)

        inventory.increase_stock(
            product,
            accepted,
        )

        # Create Stock Transaction
        stock = StockTransactionService(db)

        stock.stock_in(
            product_id=product.id,
            quantity=accepted,
            performed_by_id=current_user.id,
            reference_number=grn.grn_number,
            office_id=grn.purchase_order.office_id,
            remarks="Goods received",
        )

        # Save Item
        GoodsReceivingItemRepository.create(
            db,
            item,
        )

        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def update_item(
        db: Session,
        item_id: UUID,
        request: GoodsReceivingItemUpdate,
    ):
        item = GoodsReceivingItemRepository.get_by_id(
            db,
            item_id,
        )

        if not item:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving item not found.",
            )

        for key, value in request.model_dump(
            exclude_unset=True
        ).items():
            setattr(item, key, value)

        return GoodsReceivingItemRepository.update(
            db,
            item,
        )

    @staticmethod
    def delete_item(
        db: Session,
        item_id: UUID,
    ):
        item = GoodsReceivingItemRepository.get_by_id(
            db,
            item_id,
        )

        if not item:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving item not found.",
            )

        GoodsReceivingItemRepository.delete(
            db,
            item,
        )

        return {
            "message": "Goods receiving item deleted successfully."
        }