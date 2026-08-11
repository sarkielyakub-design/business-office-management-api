from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.schemas.goods_receiving import (
    GoodsReceivingCreate,
    GoodsReceivingUpdate,
    GoodsReceivingResponse,
)

from app.services.goods_receiving_service import (
    GoodsReceivingService,
)

from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/goods-receivings",
    tags=["Goods Receiving"],
)
@router.get(
    "/",
    response_model=list[GoodsReceivingResponse],
)
def list_goods_receivings(
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.list_grns(db)
@router.get(
    "/{grn_id}",
    response_model=GoodsReceivingResponse,
)
def get_goods_receiving(
    grn_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.get_grn(
        db,
        grn_id,
    )
@router.post(
    "/",
    response_model=GoodsReceivingResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_goods_receiving(
    request: GoodsReceivingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return GoodsReceivingService.create_grn(
        db,
        request,
        current_user,
    )
@router.put(
    "/{grn_id}",
    response_model=GoodsReceivingResponse,
)
def update_goods_receiving(
    grn_id: UUID,
    request: GoodsReceivingUpdate,
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.update_grn(
        db,
        grn_id,
        request,
    )
@router.patch(
    "/{grn_id}/complete",
    response_model=GoodsReceivingResponse,
)
def complete_goods_receiving(
    grn_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.complete_grn(
        db,
        grn_id,
    )
@router.patch(
    "/{grn_id}/cancel",
    response_model=GoodsReceivingResponse,
)
def cancel_goods_receiving(
    grn_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.cancel_grn(
        db,
        grn_id,
    )
@router.delete(
    "/{grn_id}",
)
def delete_goods_receiving(
    grn_id: UUID,
    db: Session = Depends(get_db),
):
    return GoodsReceivingService.delete_grn(
        db,
        grn_id,
    )