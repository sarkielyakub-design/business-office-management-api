from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.stock_transaction import (
    StockTransactionCreate,
    StockTransactionUpdate,
    StockTransactionResponse,
)

from app.services.stock_transaction_service import (
    StockTransactionService,
)

router = APIRouter(
    prefix="/stock-transactions",
    tags=["Stock Transactions"],
)


@router.get(
    "/",
    response_model=list[StockTransactionResponse],
)
def list_transactions(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.view")
    ),
):
    return StockTransactionService.list_transactions(db)


@router.get(
    "/{transaction_id}",
    response_model=StockTransactionResponse,
)
def get_transaction(
    transaction_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.view")
    ),
):
    return StockTransactionService.get_transaction(
        db,
        transaction_id,
    )


@router.post(
    "/",
    response_model=StockTransactionResponse,
    status_code=201,
)
def create_transaction(
    request: StockTransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.create")
    ),
):
    return StockTransactionService.create_transaction(
        db,
        request,
    )


@router.put(
    "/{transaction_id}",
    response_model=StockTransactionResponse,
)
def update_transaction(
    transaction_id: UUID,
    request: StockTransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.update")
    ),
):
    return StockTransactionService.update_transaction(
        db,
        transaction_id,
        request,
    )


@router.delete(
    "/{transaction_id}",
)
def delete_transaction(
    transaction_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.delete")
    ),
):
    return StockTransactionService.delete_transaction(
        db,
        transaction_id,
    )


@router.get(
    "/product/{product_id}",
    response_model=list[StockTransactionResponse],
)
def product_transactions(
    product_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.view")
    ),
):
    return StockTransactionService.get_product_transactions(
        db,
        product_id,
    )


@router.get(
    "/office/{office_id}",
    response_model=list[StockTransactionResponse],
)
def office_transactions(
    office_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("stock.view")
    ),
):
    return StockTransactionService.get_office_transactions(
        db,
        office_id,
    )