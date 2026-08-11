from uuid import UUID

from pydantic import BaseModel, ConfigDict


class WarehouseCreate(BaseModel):
    code: str
    name: str
    office_id: UUID
    manager_id: UUID | None = None
    address: str | None = None
    phone: str | None = None
    email: str | None = None
    is_default: bool = False


class WarehouseUpdate(BaseModel):
    name: str | None = None
    manager_id: UUID | None = None
    address: str | None = None
    phone: str | None = None
    email: str | None = None
    is_default: bool | None = None
    is_active: bool | None = None


class WarehouseResponse(WarehouseCreate):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    is_active: bool