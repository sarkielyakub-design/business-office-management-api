from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission
from app.schemas.supplier import (
    SupplierCreate,
    SupplierListResponse,
    SupplierResponse,
    SupplierUpdate,
)
from app.services.supplier_service import SupplierService

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"],
)


@router.get(
    "",
    response_model=SupplierListResponse,
    dependencies=[Depends(require_permission("supplier.view"))],
)
def get_suppliers(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.list_suppliers(skip, limit)


@router.get(
    "/search",
    dependencies=[Depends(require_permission("supplier.view"))],
)
def search_suppliers(
    keyword: str,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.search_suppliers(keyword, skip, limit)


@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse,
    dependencies=[Depends(require_permission("supplier.view"))],
)
def get_supplier(
    supplier_id: UUID,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.get_supplier(supplier_id)


@router.post(
    "",
    response_model=SupplierResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_permission("supplier.create"))],
)
def create_supplier(
    payload: SupplierCreate,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.create_supplier(payload)


@router.put(
    "/{supplier_id}",
    response_model=SupplierResponse,
    dependencies=[Depends(require_permission("supplier.update"))],
)
def update_supplier(
    supplier_id: UUID,
    payload: SupplierUpdate,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.update_supplier(
        supplier_id,
        payload,
    )


@router.delete(
    "/{supplier_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_permission("supplier.delete"))],
)
def delete_supplier(
    supplier_id: UUID,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    service.delete_supplier(supplier_id)


@router.patch(
    "/{supplier_id}/activate",
    response_model=SupplierResponse,
    dependencies=[Depends(require_permission("supplier.update"))],
)
def activate_supplier(
    supplier_id: UUID,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.activate_supplier(supplier_id)


@router.patch(
    "/{supplier_id}/deactivate",
    response_model=SupplierResponse,
    dependencies=[Depends(require_permission("supplier.update"))],
)
def deactivate_supplier(
    supplier_id: UUID,
    db: Session = Depends(get_db),
):
    service = SupplierService(db)
    return service.deactivate_supplier(supplier_id)