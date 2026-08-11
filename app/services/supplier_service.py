from __future__ import annotations

from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.supplier import Supplier
from app.repositories.supplier_repository import SupplierRepository
from app.schemas.supplier import SupplierCreate, SupplierUpdate


class SupplierService:
    def __init__(self, db: Session):
        self.repository = SupplierRepository(db)

    def create_supplier(
        self,
        payload: SupplierCreate,
    ) -> Supplier:

        if self.repository.get_by_supplier_code(payload.supplier_code):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Supplier code already exists.",
            )

        if self.repository.get_by_company_name(payload.company_name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Company name already exists.",
            )

        if payload.email:
            existing = self.repository.get_by_email(payload.email)
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists.",
                )

        supplier = Supplier(**payload.model_dump())

        return self.repository.create(supplier)

    def get_supplier(
        self,
        supplier_id: UUID,
    ) -> Supplier:

        supplier = self.repository.get_by_id(supplier_id)

        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Supplier not found.",
            )

        return supplier

    def list_suppliers(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        suppliers = self.repository.get_all(skip, limit)

        return {
            "items": suppliers,
            "total": self.repository.count(),
        }

    def search_suppliers(
        self,
        keyword: str,
        skip: int = 0,
        limit: int = 20,
    ):
        return self.repository.search(
            keyword,
            skip,
            limit,
        )

    def update_supplier(
        self,
        supplier_id: UUID,
        payload: SupplierUpdate,
    ) -> Supplier:

        supplier = self.get_supplier(supplier_id)

        data = payload.model_dump(exclude_unset=True)

        if (
            "company_name" in data
            and data["company_name"] != supplier.company_name
        ):
            existing = self.repository.get_by_company_name(
                data["company_name"]
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Company name already exists.",
                )

        if (
            "email" in data
            and data["email"] != supplier.email
            and data["email"] is not None
        ):
            existing = self.repository.get_by_email(
                data["email"]
            )

            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists.",
                )

        for key, value in data.items():
            setattr(supplier, key, value)

        return self.repository.update(supplier)

    def delete_supplier(
        self,
        supplier_id: UUID,
    ):

        supplier = self.get_supplier(supplier_id)

        self.repository.delete(supplier)

    def activate_supplier(
        self,
        supplier_id: UUID,
    ) -> Supplier:

        supplier = self.get_supplier(supplier_id)

        return self.repository.activate(supplier)

    def deactivate_supplier(
        self,
        supplier_id: UUID,
    ) -> Supplier:

        supplier = self.get_supplier(supplier_id)

        return self.repository.deactivate(supplier)