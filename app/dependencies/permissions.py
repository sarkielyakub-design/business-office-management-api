from fastapi import Depends, HTTPException, status

from app.dependencies.auth import get_current_user
from app.models.user import User
from app.services.permission_service import PermissionService


def require_permission(permission_name: str):

    def permission_checker(
        current_user: User = Depends(get_current_user),
    ):

        if not PermissionService.has_permission(
            current_user,
            permission_name,
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied",
            )

        return current_user

    return permission_checker