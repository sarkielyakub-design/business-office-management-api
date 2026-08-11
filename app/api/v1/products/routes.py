from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)

from app.services.product_service import ProductService


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get(
    "/",
    response_model=list[ProductResponse],
)
def list_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.view")
    ),
):
    return ProductService.list_products(db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.view")
    ),
):
    return ProductService.get_product(
        db,
        product_id,
    )


@router.post(
    "/",
    response_model=ProductResponse,
    status_code=201,
)
def create_product(
    request: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.create")
    ),
):
    return ProductService.create_product(
        db,
        request,
    )


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
)
def update_product(
    product_id: UUID,
    request: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.update")
    ),
):
    return ProductService.update_product(
        db,
        product_id,
        request,
    )


@router.delete(
    "/{product_id}",
)
def delete_product(
    product_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.delete")
    ),
):
    return ProductService.delete_product(
        db,
        product_id,
    )


@router.get(
    "/search/{keyword}",
    response_model=list[ProductResponse],
)
def search_products(
    keyword: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.view")
    ),
):
    return ProductService.search_products(
        db,
        keyword,
    )


@router.get(
    "/low-stock",
    response_model=list[ProductResponse],
)
def low_stock_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product.view")
    ),
):
    return ProductService.low_stock_products(db)