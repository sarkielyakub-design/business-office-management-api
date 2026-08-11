from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product import Product

from app.repositories.product_repository import ProductRepository
from app.repositories.product_category_repository import ProductCategoryRepository
from app.repositories.office_repository import OfficeRepository

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
)


class ProductService:

    @staticmethod
    def list_products(db: Session):
        return ProductRepository.get_all(db)

    @staticmethod
    def get_product(
        db: Session,
        product_id: UUID,
    ):
        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found.",
            )

        return product

    @staticmethod
    def create_product(
        db: Session,
        request: ProductCreate,
    ):
        category = ProductCategoryRepository.get_by_id(
            db,
            request.category_id,
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found.",
            )

        office = OfficeRepository.get_by_id(
            db,
            request.office_id,
        )

        if not office:
            raise HTTPException(
                status_code=404,
                detail="Office not found.",
            )

        if ProductRepository.get_by_sku(
            db,
            request.sku,
        ):
            raise HTTPException(
                status_code=400,
                detail="SKU already exists.",
            )

        if (
            request.barcode
            and ProductRepository.get_by_barcode(
                db,
                request.barcode,
            )
        ):
            raise HTTPException(
                status_code=400,
                detail="Barcode already exists.",
            )

        product = Product(
            category_id=request.category_id,
            office_id=request.office_id,
            name=request.name,
            sku=request.sku,
            barcode=request.barcode,
            unit=request.unit,
            description=request.description,
            cost_price=request.cost_price,
            selling_price=request.selling_price,
            minimum_stock=request.minimum_stock,
            image=request.image,
        )

        return ProductRepository.create(
            db,
            product,
        )

    @staticmethod
    def update_product(
        db: Session,
        product_id: UUID,
        request: ProductUpdate,
    ):
        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found.",
            )

        data = request.model_dump(
            exclude_unset=True
        )

        if "sku" in data:
            existing = ProductRepository.get_by_sku(
                db,
                data["sku"],
            )

            if existing and existing.id != product.id:
                raise HTTPException(
                    status_code=400,
                    detail="SKU already exists.",
                )

        if (
            "barcode" in data
            and data["barcode"]
        ):
            existing = ProductRepository.get_by_barcode(
                db,
                data["barcode"],
            )

            if existing and existing.id != product.id:
                raise HTTPException(
                    status_code=400,
                    detail="Barcode already exists.",
                )

        if "category_id" in data:
            category = ProductCategoryRepository.get_by_id(
                db,
                data["category_id"],
            )

            if not category:
                raise HTTPException(
                    status_code=404,
                    detail="Category not found.",
                )

        if "office_id" in data:
            office = OfficeRepository.get_by_id(
                db,
                data["office_id"],
            )

            if not office:
                raise HTTPException(
                    status_code=404,
                    detail="Office not found.",
                )

        for key, value in data.items():
            setattr(product, key, value)

        return ProductRepository.update(
            db,
            product,
        )

    @staticmethod
    def delete_product(
        db: Session,
        product_id: UUID,
    ):
        product = ProductRepository.get_by_id(
            db,
            product_id,
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found.",
            )

        ProductRepository.delete(
            db,
            product,
        )

        return {
            "message": "Product deleted successfully."
        }

    @staticmethod
    def search_products(
        db: Session,
        keyword: str,
    ):
        return ProductRepository.search(
            db,
            keyword,
        )

    @staticmethod
    def low_stock_products(
        db: Session,
    ):
        return ProductRepository.get_low_stock(
            db,
        )