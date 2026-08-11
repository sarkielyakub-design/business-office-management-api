from __future__ import annotations

from decimal import Decimal
from typing import Optional
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.stock_transaction import (
    StockTransaction,
    StockTransactionType,
)
from app.repositories.stock_transaction_repository import (
    StockTransactionRepository,
)
from app.schemas.stock_transaction import (
    StockTransactionCreate,
    StockTransactionUpdate,
)


class StockTransactionService:

    # =========================================================
    # LIST
    # =========================================================

    @staticmethod
    def list_transactions(db: Session):
        return StockTransactionRepository.get_all(db)

    # =========================================================
    # GET
    # =========================================================

    @staticmethod
    def get_transaction(
        db: Session,
        transaction_id: UUID,
    ):
        transaction = StockTransactionRepository.get_by_id(
            db,
            transaction_id,
        )

        if not transaction:
            raise HTTPException(
                status_code=404,
                detail="Stock transaction not found.",
            )

        return transaction

    # =========================================================
    # CREATE
    # =========================================================

    @staticmethod
    def create_transaction(
        db: Session,
        request: StockTransactionCreate,
    ):
        if request.quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=request.product_id,
            office_id=request.office_id,
            staff_id=request.staff_id,
            transaction_type=request.transaction_type,
            quantity=request.quantity,
            unit_cost=request.unit_cost,
            reference=request.reference,
            remarks=request.remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )

    # =========================================================
    # UPDATE
    # =========================================================

    @staticmethod
    def update_transaction(
        db: Session,
        transaction_id: UUID,
        request: StockTransactionUpdate,
    ):
        transaction = StockTransactionRepository.get_by_id(
            db,
            transaction_id,
        )

        if not transaction:
            raise HTTPException(
                status_code=404,
                detail="Stock transaction not found.",
            )

        data = request.model_dump(
            exclude_unset=True
        )

        for key, value in data.items():
            setattr(transaction, key, value)

        return StockTransactionRepository.update(
            db,
            transaction,
        )

    # =========================================================
    # DELETE
    # =========================================================

    @staticmethod
    def delete_transaction(
        db: Session,
        transaction_id: UUID,
    ):
        transaction = StockTransactionRepository.get_by_id(
            db,
            transaction_id,
        )

        if not transaction:
            raise HTTPException(
                status_code=404,
                detail="Stock transaction not found.",
            )

        StockTransactionRepository.delete(
            db,
            transaction,
        )

        return {
            "message": "Stock transaction deleted successfully."
        }

    # =========================================================
    # PRODUCT TRANSACTIONS
    # =========================================================

    @staticmethod
    def get_product_transactions(
        db: Session,
        product_id: UUID,
    ):
        return StockTransactionRepository.get_by_product(
            db,
            product_id,
        )

    # =========================================================
    # OFFICE TRANSACTIONS
    # =========================================================

    @staticmethod
    def get_office_transactions(
        db: Session,
        office_id: UUID,
    ):
        return StockTransactionRepository.get_by_office(
            db,
            office_id,
        )

    # =========================================================
    # INVENTORY BUSINESS HELPERS
    # =========================================================

    @staticmethod
    def stock_in(
        db: Session,
        *,
        product_id: UUID,
        quantity: Decimal,
        performed_by_id: UUID,
        reference_number: str,
        office_id: Optional[UUID] = None,
        warehouse_id: Optional[UUID] = None,
        unit_cost: Optional[Decimal] = None,
        remarks: Optional[str] = None,
    ):
        if quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=product_id,
            transaction_type=StockTransactionType.STOCK_IN,
            quantity=quantity,
            staff_id=performed_by_id,
            reference=reference_number,
            office_id=office_id,
            unit_cost=unit_cost or Decimal("0.00"),
            remarks=remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )

    @staticmethod
    def stock_out(
        db: Session,
        *,
        product_id: UUID,
        quantity: Decimal,
        performed_by_id: UUID,
        reference_number: str,
        office_id: Optional[UUID] = None,
        warehouse_id: Optional[UUID] = None,
        remarks: Optional[str] = None,
    ):
        if quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=product_id,
            transaction_type=StockTransactionType.STOCK_OUT,
            quantity=quantity,
            staff_id=performed_by_id,
            reference=reference_number,
            office_id=office_id,
            unit_cost=Decimal("0.00"),
            remarks=remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )

    @staticmethod
    def adjustment(
        db: Session,
        *,
        product_id: UUID,
        quantity: Decimal,
        performed_by_id: UUID,
        reference_number: str,
        office_id: Optional[UUID] = None,
        remarks: Optional[str] = None,
    ):
        if quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=product_id,
            transaction_type=StockTransactionType.ADJUSTMENT,
            quantity=quantity,
            staff_id=performed_by_id,
            reference=reference_number,
            office_id=office_id,
            unit_cost=Decimal("0.00"),
            remarks=remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )

    @staticmethod
    def transfer(
        db: Session,
        *,
        product_id: UUID,
        quantity: Decimal,
        performed_by_id: UUID,
        reference_number: str,
        office_id: Optional[UUID] = None,
        source_office_id: Optional[UUID] = None,
        destination_office_id: Optional[UUID] = None,
        remarks: Optional[str] = None,
    ):
        if quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=product_id,
            transaction_type=StockTransactionType.TRANSFER,
            quantity=quantity,
            staff_id=performed_by_id,
            reference=reference_number,
            office_id=office_id,
            source_office_id=source_office_id,
            destination_office_id=destination_office_id,
            unit_cost=Decimal("0.00"),
            remarks=remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )

    @staticmethod
    def purchase_return(
        db: Session,
        *,
        product_id: UUID,
        quantity: Decimal,
        performed_by_id: UUID,
        reference_number: str,
        office_id: Optional[UUID] = None,
        remarks: Optional[str] = None,
    ):
        if quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Quantity must be greater than zero.",
            )

        transaction = StockTransaction(
            product_id=product_id,
            transaction_type=StockTransactionType.RETURN,
            quantity=quantity,
            staff_id=performed_by_id,
            reference=reference_number,
            office_id=office_id,
            unit_cost=Decimal("0.00"),
            remarks=remarks,
        )

        return StockTransactionRepository.create(
            db,
            transaction,
        )