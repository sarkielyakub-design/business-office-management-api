from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.dependencies.permissions import require_permission
from app.models.user import User
from app.models.permission import Permission
from app.schemas.permission import PermissionResponse


router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get(
    "/",
    response_model=list[PermissionResponse],
)
def get_permissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("roles.view")
    ),
):
    return (
        db.query(Permission)
        .order_by(Permission.name)
        .all()
    )
