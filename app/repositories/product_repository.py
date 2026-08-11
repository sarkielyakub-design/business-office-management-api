from uuid import UUID

from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Product)
            .order_by(Product.name.asc())
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        product_id: UUID,
    ):
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    @staticmethod
    def get_by_sku(
        db: Session,
        sku: str,
    ):
        return (
            db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    @staticmethod
    def get_by_barcode(
        db: Session,
        barcode: str,
    ):
        return (
            db.query(Product)
            .filter(Product.barcode == barcode)
            .first()
        )

    @staticmethod
    def get_by_category(
        db: Session,
        category_id: UUID,
    ):
        return (
            db.query(Product)
            .filter(Product.category_id == category_id)
            .all()
        )

    @staticmethod
    def get_by_office(
        db: Session,
        office_id: UUID,
    ):
        return (
            db.query(Product)
            .filter(Product.office_id == office_id)
            .all()
        )

    @staticmethod
    def create(
        db: Session,
        product: Product,
    ):
        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def update(
        db: Session,
        product: Product,
    ):
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete(
        db: Session,
        product: Product,
    ):
        db.delete(product)
        db.commit()

    @staticmethod
    def get_low_stock(db: Session):
        products = db.query(Product).all()

        return [
            product
            for product in products
            if product.current_stock <= product.minimum_stock
        ]

    @staticmethod
    def search(
        db: Session,
        keyword: str,
    ):
        return (
            db.query(Product)
            .filter(Product.name.ilike(f"%{keyword}%"))
            .all()
        )