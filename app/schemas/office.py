from uuid import UUID

from pydantic import BaseModel, EmailStr, ConfigDict


class OfficeCreate(BaseModel):
    name: str
    code: str
    country: str
    state: str | None = None
    city: str | None = None
    address: str
    phone: str | None = None
    email: EmailStr | None = None
    is_head_office: bool = False


class OfficeUpdate(BaseModel):
    name: str | None = None
    country: str |None = None
    state: str | None = None
    city: str | None = None
    address: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None
    is_head_office: bool | None = None


class OfficeResponse(BaseModel):
    id: UUID
    name: str
    code: str
    country: str
    state: str | None
    city: str | None
    address: str
    phone: str | None
    email: EmailStr | None
    is_active: bool
    is_head_office: bool

    model_config = ConfigDict(from_attributes=True)