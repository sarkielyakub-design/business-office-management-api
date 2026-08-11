from uuid import UUID

from sqlalchemy.orm import Session

from app.models.product_category import ProductCategory


class ProductCategoryRepository:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(ProductCategory)
            .order_by(ProductCategory.name.asc())
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        category_id: UUID,
    ):
        return (
            db.query(ProductCategory)
            .filter(ProductCategory.id == category_id)
            .first()
        )

    @staticmethod
    def get_by_name(
        db: Session,
        name: str,
    ):
        return (
            db.query(ProductCategory)
            .filter(ProductCategory.name == name)
            .first()
        )

    @staticmethod
    def create(
        db: Session,
        category: ProductCategory,
    ):
        db.add(category)
        db.commit()
        db.refresh(category)
        return category

    @staticmethod
    def update(
        db: Session,
        category: ProductCategory,
    ):
        db.commit()
        db.refresh(category)
        return category

    @staticmethod
    def delete(
        db: Session,
        category: ProductCategory,
    ):
        db.delete(category)
        db.commit()

    @staticmethod
    def exists(
        db: Session,
        name: str,
    ):
        return (
            db.query(ProductCategory)
            .filter(ProductCategory.name == name)
            .first()
            is not None
        )