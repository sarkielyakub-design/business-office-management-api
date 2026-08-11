from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProductCategoryBase(BaseModel):
    name: str
    description: Optional[str] = None


class ProductCategoryCreate(ProductCategoryBase):
    pass


class ProductCategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class ProductCategoryResponse(ProductCategoryBase):
    id: UUID
    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )


class ProductCategoryListResponse(BaseModel):
    total: int
    items: list[ProductCategoryResponse]