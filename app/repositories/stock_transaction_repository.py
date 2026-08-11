from uuid import UUID

from sqlalchemy.orm import Session

from app.models.stock_transaction import StockTransaction


class StockTransactionRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(StockTransaction)
            .order_by(
                StockTransaction.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        transaction_id: UUID,
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.id == transaction_id
            )
            .first()
        )

    @staticmethod
    def get_by_product(
        db: Session,
        product_id: UUID,
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.product_id == product_id
            )
            .order_by(
                StockTransaction.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_by_office(
        db: Session,
        office_id: UUID,
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.office_id == office_id
            )
            .order_by(
                StockTransaction.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def create(
        db: Session,
        transaction: StockTransaction,
    ):
        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        return transaction

    @staticmethod
    def update(
        db: Session,
        transaction: StockTransaction,
    ):
        db.commit()
        db.refresh(transaction)
        return transaction

    @staticmethod
    def delete(
        db: Session,
        transaction: StockTransaction,
    ):
        db.delete(transaction)
        db.commit()