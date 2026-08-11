from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.schemas.goods_receiving_item import (
    GoodsReceivingItemCreate,
    GoodsReceivingItemUpdate,
    GoodsReceivingItemResponse,
)

from app.services.goods_receiving_item_service import (
    GoodsReceivingItemService,
)

from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/goods-receivings/{grn_id}/items",
    tags=["Goods Receiving Items"],
)
@router.get(
    "/",
    response_model=list[GoodsReceivingItemResponse],
)
def list_items(
    grn_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingItemService.list_items(
        db,
        grn_id,
    )
@router.get(
    "/{item_id}",
    response_model=GoodsReceivingItemResponse,
)
def get_item(
    grn_id: UUID,
    item_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingItemService.get_item(
        db,
        item_id,
    )
@router.post(
    "/",
    response_model=GoodsReceivingItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    grn_id: UUID,
    request: GoodsReceivingItemCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return GoodsReceivingItemService.create_item(
        db,
        grn_id,
        request,
        current_user,
    )
@router.put(
    "/{item_id}",
    response_model=GoodsReceivingItemResponse,
)
def update_item(
    grn_id: UUID,
    item_id: UUID,
    request: GoodsReceivingItemUpdate,
    db: Session = Depends(get_db),
):
    return GoodsReceivingItemService.update_item(
        db,
        item_id,
        request,
    )
@router.delete(
    "/{item_id}",
)
def delete_item(
    grn_id: UUID,
    item_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingItemService.delete_item(
        db,
        item_id,
    )
