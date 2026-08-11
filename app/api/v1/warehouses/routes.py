from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseResponse,
    WarehouseUpdate,
)

from app.services.warehouse_service import (
    WarehouseService,
)

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"],
)


@router.get(
    "",
    response_model=list[WarehouseResponse],
)
def list_warehouses(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return WarehouseService.list_warehouses(
        db,
        skip,
        limit,
    )


@router.get(
    "/search",
    response_model=list[WarehouseResponse],
)
def search_warehouses(
    keyword: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return WarehouseService.search_warehouses(
        db,
        keyword,
        skip,
        limit,
    )


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
)
def get_warehouse(
    warehouse_id: UUID,
    db: Session = Depends(get_db),
):
    return WarehouseService.get_warehouse(
        db,
        warehouse_id,
    )


@router.post(
    "",
    response_model=WarehouseResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_warehouse(
    payload: WarehouseCreate,
    db: Session = Depends(get_db),
):
    return WarehouseService.create_warehouse(
        db,
        payload,
    )


@router.put(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
)
def update_warehouse(
    warehouse_id: UUID,
    payload: WarehouseUpdate,
    db: Session = Depends(get_db),
):
    return WarehouseService.update_warehouse(
        db,
        warehouse_id,
        payload,
    )


@router.patch(
    "/{warehouse_id}/activate",
    response_model=WarehouseResponse,
)
def activate_warehouse(
    warehouse_id: UUID,
    db: Session = Depends(get_db),
):
    return WarehouseService.activate_warehouse(
        db,
        warehouse_id,
    )


@router.patch(
    "/{warehouse_id}/deactivate",
    response_model=WarehouseResponse,
)
def deactivate_warehouse(
    warehouse_id: UUID,
    db: Session = Depends(get_db),
):
    return WarehouseService.deactivate_warehouse(
        db,
        warehouse_id,
    )


@router.delete(
    "/{warehouse_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_warehouse(
    warehouse_id: UUID,
    db: Session = Depends(get_db),
):
    WarehouseService.delete_warehouse(
        db,
        warehouse_id,
    )