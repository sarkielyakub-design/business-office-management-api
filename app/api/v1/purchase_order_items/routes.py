from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.purchase_order_item import (
    PurchaseOrderItemCreate,
    PurchaseOrderItemListResponse,
    PurchaseOrderItemResponse,
    PurchaseOrderItemUpdate,
)
from app.services.purchase_order_item_service import (
    PurchaseOrderItemService,
)

router = APIRouter(
    prefix="/purchase-orders/{purchase_order_id}/items",
    tags=["Purchase Order Items"],
)


@router.get(
    "",
    response_model=PurchaseOrderItemListResponse,
)
def list_items(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderItemService(db)

    items = service.list_items(purchase_order_id)

    return {
        "items": items,
        "total": len(items),
    }


@router.post(
    "",
    response_model=PurchaseOrderItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    purchase_order_id: UUID,
    payload: PurchaseOrderItemCreate,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderItemService(db)

    return service.create_item(
        purchase_order_id,
        payload,
    )


@router.put(
    "/{item_id}",
    response_model=PurchaseOrderItemResponse,
)
def update_item(
    purchase_order_id: UUID,
    item_id: UUID,
    payload: PurchaseOrderItemUpdate,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderItemService(db)

    return service.update_item(
        item_id,
        payload,
    )


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_item(
    purchase_order_id: UUID,
    item_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderItemService(db)

    service.delete_item(item_id)