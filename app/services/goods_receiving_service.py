from uuid import UUID
from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.goods_receiving import (
    GoodsReceiving,
    GRNStatus,
)

from app.repositories.goods_receiving_repository import (
    GoodsReceivingRepository,
)
from app.repositories.purchase_order_repository import (
    PurchaseOrderRepository,
)

from app.schemas.goods_receiving import (
    GoodsReceivingCreate,
    GoodsReceivingUpdate,
)


class GoodsReceivingService:

    @staticmethod
    def list_grns(db: Session):
        return GoodsReceivingRepository.list(
            db,
        )

    @staticmethod
    def get_grn(
        db: Session,
        grn_id: UUID,
    ):
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        return grn

    @staticmethod
    def create_grn(
        db: Session,
        request: GoodsReceivingCreate,
        current_user,
    ):

        purchase_order = PurchaseOrderRepository.get_by_id(
            db,
            request.purchase_order_id,
        )

        if not purchase_order:
            raise HTTPException(
                status_code=404,
                detail="Purchase order not found.",
            )

        grn_number = (
            f"GRN-{date.today().strftime('%Y%m%d')}-"
            f"{GoodsReceivingRepository.count(db)+1:05d}"
        )

        grn = GoodsReceiving(
            grn_number=grn_number,
            purchase_order_id=request.purchase_order_id,
            received_date=request.received_date,
            remarks=request.remarks,
            received_by_id=current_user.id,
            status=GRNStatus.DRAFT,
        )

        GoodsReceivingRepository.create(
            db,
            grn,
        )

        db.commit()
        db.refresh(grn)

        return grn

    @staticmethod
    def update_grn(
        db: Session,
        grn_id: UUID,
        request: GoodsReceivingUpdate,
    ):
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        if grn.status == GRNStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail="Completed GRN cannot be edited.",
            )

        for key, value in request.model_dump(
            exclude_unset=True,
        ).items():
            setattr(grn, key, value)

        return GoodsReceivingRepository.update(
            db,
            grn,
        )

    @staticmethod
    def complete_grn(
        db: Session,
        grn_id: UUID,
    ):
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        if not grn.items:
            raise HTTPException(
                status_code=400,
                detail="Cannot complete an empty GRN.",
            )

        grn.status = GRNStatus.COMPLETED

        return GoodsReceivingRepository.update(
            db,
            grn,
        )

    @staticmethod
    def cancel_grn(
        db: Session,
        grn_id: UUID,
    ):
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        if grn.status == GRNStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail="Completed GRN cannot be cancelled.",
            )

        grn.status = GRNStatus.CANCELLED

        return GoodsReceivingRepository.update(
            db,
            grn,
        )

    @staticmethod
    def delete_grn(
        db: Session,
        grn_id: UUID,
    ):
        grn = GoodsReceivingRepository.get_by_id(
            db,
            grn_id,
        )

        if not grn:
            raise HTTPException(
                status_code=404,
                detail="Goods receiving note not found.",
            )

        if grn.status != GRNStatus.DRAFT:
            raise HTTPException(
                status_code=400,
                detail="Only draft GRNs can be deleted.",
            )

        GoodsReceivingRepository.delete(
            db,
            grn,
        )

        return {
            "message": "Goods Receiving deleted successfully."
        }