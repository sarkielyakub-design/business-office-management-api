from __future__ import annotations

from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse
from app.repositories.warehouse_repository import (
    WarehouseRepository,
)
from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseUpdate,
)


class WarehouseService:

    @staticmethod
    def list_warehouses(
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ):
        return WarehouseRepository.list(
            db,
            skip,
            limit,
        )

    @staticmethod
    def search_warehouses(
        db: Session,
        keyword: str,
        skip: int = 0,
        limit: int = 100,
    ):
        return WarehouseRepository.search(
            db,
            keyword,
            skip,
            limit,
        )

    @staticmethod
    def get_warehouse(
        db: Session,
        warehouse_id: UUID,
    ):
        warehouse = WarehouseRepository.get_by_id(
            db,
            warehouse_id,
        )

        if not warehouse:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Warehouse not found.",
            )

        return warehouse

    @staticmethod
    def create_warehouse(
        db: Session,
        payload: WarehouseCreate,
    ) -> Warehouse:

        existing = WarehouseRepository.get_by_code(
            db,
            payload.code,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Warehouse code already exists.",
            )

        warehouse = Warehouse(
            code=payload.code,
            name=payload.name,
            office_id=payload.office_id,
            manager_id=payload.manager_id,
            address=payload.address,
            phone=payload.phone,
            email=payload.email,
            is_default=payload.is_default,
            is_active=True,
        )

        return WarehouseRepository.create(
            db,
            warehouse,
        )

    @staticmethod
    def update_warehouse(
        db: Session,
        warehouse_id: UUID,
        payload: WarehouseUpdate,
    ):

        warehouse = WarehouseService.get_warehouse(
            db,
            warehouse_id,
        )

        data = payload.model_dump(
            exclude_unset=True,
        )

        for key, value in data.items():
            setattr(warehouse, key, value)

        return WarehouseRepository.update(
            db,
            warehouse,
        )

    @staticmethod
    def activate_warehouse(
        db: Session,
        warehouse_id: UUID,
    ):

        warehouse = WarehouseService.get_warehouse(
            db,
            warehouse_id,
        )

        warehouse.is_active = True

        return WarehouseRepository.update(
            db,
            warehouse,
        )

    @staticmethod
    def deactivate_warehouse(
        db: Session,
        warehouse_id: UUID,
    ):

        warehouse = WarehouseService.get_warehouse(
            db,
            warehouse_id,
        )

        warehouse.is_active = False

        return WarehouseRepository.update(
            db,
            warehouse,
        )

    @staticmethod
    def delete_warehouse(
        db: Session,
        warehouse_id: UUID,
    ):

        warehouse = WarehouseService.get_warehouse(
            db,
            warehouse_id,
        )

        WarehouseRepository.delete(
            db,
            warehouse,
        )

        return {
            "message": "Warehouse deleted successfully."
        }