from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.dependencies.permissions import require_permission
from app.schemas.role import (
    RoleCreate,
    RoleUpdate,
    RoleResponse,
    AssignPermissionsRequest,
)
from app.services.role_service import RoleService
from app.models.user import User

router = APIRouter(
    prefix="/roles",
    tags=["Roles"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get(
    "/",
    response_model=list[RoleResponse],
)
def get_roles(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.view")
    ),
):
    return RoleService.list_roles(db)


@router.post(
    "/",
    response_model=RoleResponse,
)
def create_role(
    request: RoleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.create")
    ),
):
    return RoleService.create_role(
        db=db,
        name=request.name,
        description=request.description,
    )


@router.put(
    "/{role_id}",
    response_model=RoleResponse,
)
def update_role(
    role_id: UUID,
    request: RoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.update")
    ),
):
    return RoleService.update_role(
        db=db,
        role_id=role_id,
        name=request.name,
        description=request.description,
    )


@router.delete(
    "/{role_id}",
)
def delete_role(
    role_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.delete")
    ),
):
    return RoleService.delete_role(
        db=db,
        role_id=role_id,
    )


@router.post(
    "/{role_id}/permissions",
)
def assign_permissions(
    role_id: UUID,
    request: AssignPermissionsRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.update")
    ),
):
    return RoleService.assign_permissions(
        db=db,
        role_id=role_id,
        permissions=request.permissions,
    )
@router.get(
    "/{role_id}/permissions",
)
def get_role_permissions(
    role_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.view")
    ),
):
    return RoleService.get_permissions(
        db=db,
        role_id=role_id,
    )