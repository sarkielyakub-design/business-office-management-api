from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.dependencies.permissions import require_permission

from app.models.user import User

from app.schemas.user import (
    UserCreate,
    UserUpdate,
    UserResponse,
    AssignRoleRequest,
)

from app.services.user_service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/",
    response_model=list[UserResponse],
)
def list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.view")
    ),
):
    return UserService.list_users(db)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
)
def get_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.view")
    ),
):
    return UserService.get_user(db, user_id)


@router.post(
    "/",
    response_model=UserResponse,
)
def create_user(
    request: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.create")
    ),
):
    return UserService.create_user(
        db=db,
        first_name=request.first_name,
        last_name=request.last_name,
        email=request.email,
        phone=request.phone,
        password=request.password,
    )


@router.put(
    "/{user_id}",
    response_model=UserResponse,
)
def update_user(
    user_id: UUID,
    request: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.update")
    ),
):
    return UserService.update_user(
        db=db,
        user_id=user_id,
        first_name=request.first_name,
        last_name=request.last_name,
        phone=request.phone,
        is_active=request.is_active,
    )


@router.delete(
    "/{user_id}",
)
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.delete")
    ),
):
    return UserService.delete_user(
        db=db,
        user_id=user_id,
    )


@router.post(
    "/{user_id}/roles",
)
def assign_roles(
    user_id: UUID,
    request: AssignRoleRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.update")
    ),
):
    return UserService.assign_roles(
        db=db,
        user_id=user_id,
        role_ids=request.role_ids,
    )


@router.post(
    "/{user_id}/reset-password",
)
def reset_password(
    user_id: UUID,
    new_password: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.update")
    ),
):
    return UserService.reset_password(
        db=db,
        user_id=user_id,
        new_password=new_password,
    )
@router.get(
    "/{user_id}/roles",
)
def get_user_roles(
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users.view")
    ),
):
    return UserService.get_user_roles(
        db=db,
        user_id=user_id,
    )