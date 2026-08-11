from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product_category import ProductCategory
from app.repositories.product_category_repository import (
    ProductCategoryRepository,
)
from app.schemas.product_category import (
    ProductCategoryCreate,
    ProductCategoryUpdate,
)


class ProductCategoryService:

    @staticmethod
    def list_categories(db: Session):
        return ProductCategoryRepository.get_all(db)

    @staticmethod
    def get_category(
        db: Session,
        category_id: UUID,
    ):
        category = ProductCategoryRepository.get_by_id(
            db,
            category_id,
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Product category not found.",
            )

        return category

    @staticmethod
    def create_category(
        db: Session,
        request: ProductCategoryCreate,
    ):
        existing = ProductCategoryRepository.get_by_name(
            db,
            request.name,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Category already exists.",
            )

        category = ProductCategory(
            name=request.name,
            description=request.description,
        )

        return ProductCategoryRepository.create(
            db,
            category,
        )

    @staticmethod
    def update_category(
        db: Session,
        category_id: UUID,
        request: ProductCategoryUpdate,
    ):
        category = ProductCategoryRepository.get_by_id(
            db,
            category_id,
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Product category not found.",
            )

        data = request.model_dump(exclude_unset=True)

        if "name" in data:
            existing = ProductCategoryRepository.get_by_name(
                db,
                data["name"],
            )

            if existing and existing.id != category.id:
                raise HTTPException(
                    status_code=400,
                    detail="Category name already exists.",
                )

        for key, value in data.items():
            setattr(category, key, value)

        return ProductCategoryRepository.update(
            db,
            category,
        )

    @staticmethod
    def delete_category(
        db: Session,
        category_id: UUID,
    ):
        category = ProductCategoryRepository.get_by_id(
            db,
            category_id,
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Product category not found.",
            )

        if category.products:
            raise HTTPException(
                status_code=400,
                detail="Cannot delete category with existing products.",
            )

        ProductCategoryRepository.delete(
            db,
            category,
        )

        return {
            "message": "Category deleted successfully."
        }