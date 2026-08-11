from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.product_category import (
    ProductCategoryCreate,
    ProductCategoryUpdate,
    ProductCategoryResponse,
)

from app.services.product_category_service import ProductCategoryService


router = APIRouter(
    prefix="/product-categories",
    tags=["Product Categories"],
)


@router.get(
    "/",
    response_model=list[ProductCategoryResponse],
)
def list_categories(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product_category.view")
    ),
):
    return ProductCategoryService.list_categories(db)


@router.get(
    "/{category_id}",
    response_model=ProductCategoryResponse,
)
def get_category(
    category_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product_category.view")
    ),
):
    return ProductCategoryService.get_category(
        db,
        category_id,
    )


@router.post(
    "/",
    response_model=ProductCategoryResponse,
    status_code=201,
)
def create_category(
    request: ProductCategoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product_category.create")
    ),
):
    return ProductCategoryService.create_category(
        db,
        request,
    )


@router.put(
    "/{category_id}",
    response_model=ProductCategoryResponse,
)
def update_category(
    category_id: UUID,
    request: ProductCategoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product_category.update")
    ),
):
    return ProductCategoryService.update_category(
        db,
        category_id,
        request,
    )


@router.delete(
    "/{category_id}",
)
def delete_category(
    category_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("product_category.delete")
    ),
):
    return ProductCategoryService.delete_category(
        db,
        category_id,
    )