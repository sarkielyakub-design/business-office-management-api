from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderListResponse,
    PurchaseOrderResponse,
    PurchaseOrderUpdate,
)
from app.services.purchase_order_service import PurchaseOrderService
from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/purchase-orders",
    tags=["Purchase Orders"],
)


@router.get(
    "",
    response_model=PurchaseOrderListResponse,
)
def list_purchase_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)
    return service.list_purchase_orders(skip, limit)


@router.get(
    "/search",
)
def search_purchase_orders(
    keyword: str,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)
    return service.search_purchase_orders(
        keyword,
        skip,
        limit,
    )


@router.get(
    "/{purchase_order_id}",
    response_model=PurchaseOrderResponse,
)
def get_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)
    return service.get_purchase_order(
        purchase_order_id,
    )


@router.post(
    "",
    response_model=PurchaseOrderResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_purchase_order(
    payload: PurchaseOrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    service = PurchaseOrderService(db)

    return service.create_purchase_order(
        payload,
        current_user.id,
    )


@router.put(
    "/{purchase_order_id}",
    response_model=PurchaseOrderResponse,
)
def update_purchase_order(
    purchase_order_id: UUID,
    payload: PurchaseOrderUpdate,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    return service.update_purchase_order(
        purchase_order_id,
        payload,
    )


@router.patch(
    "/{purchase_order_id}/approve",
    response_model=PurchaseOrderResponse,
)
def approve_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    service = PurchaseOrderService(db)

    return service.approve_purchase_order(
        purchase_order_id,
        current_user.id,
    )


@router.patch(
    "/{purchase_order_id}/reject",
    response_model=PurchaseOrderResponse,
)
def reject_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    return service.reject_purchase_order(
        purchase_order_id,
    )


@router.patch(
    "/{purchase_order_id}/ordered",
    response_model=PurchaseOrderResponse,
)
def mark_as_ordered(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    return service.mark_as_ordered(
        purchase_order_id,
    )


@router.patch(
    "/{purchase_order_id}/completed",
    response_model=PurchaseOrderResponse,
)
def complete_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    return service.complete_purchase_order(
        purchase_order_id,
    )


@router.patch(
    "/{purchase_order_id}/cancel",
    response_model=PurchaseOrderResponse,
)
def cancel_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    return service.cancel_purchase_order(
        purchase_order_id,
    )


@router.delete(
    "/{purchase_order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_purchase_order(
    purchase_order_id: UUID,
    db: Session = Depends(get_db),
):
    service = PurchaseOrderService(db)

    service.delete_purchase_order(
        purchase_order_id,
    )