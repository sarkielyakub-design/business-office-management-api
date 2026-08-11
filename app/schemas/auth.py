from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: str
    first_name: str
    last_name: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True
from uuid import UUID
from pydantic import BaseModel

class CurrentUserResponse(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: str
    is_active: bool

    model_config = {
        "from_attributes": True
    }