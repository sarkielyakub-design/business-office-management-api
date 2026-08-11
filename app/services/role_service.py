from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission
from app.repositories.role_repository import RoleRepository


class RoleService:

    @staticmethod
    def list_roles(db: Session):
        return RoleRepository.get_all(db)

    @staticmethod
    def create_role(db: Session, name: str, description: str | None):

        existing = RoleRepository.get_by_name(db, name)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role already exists",
            )

        role = Role(
            name=name,
            description=description,
        )

        return RoleRepository.create(db, role)

    @staticmethod
    def update_role(
        db: Session,
        role_id: UUID,
        name: str | None,
        description: str | None,
    ):
        role = RoleRepository.get_by_id(db, role_id)

        if not role:
            raise HTTPException(
                status_code=404,
                detail="Role not found",
            )

        if name:

            existing = RoleRepository.get_by_name(db, name)

            if existing and existing.id != role.id:
                raise HTTPException(
                    status_code=400,
                    detail="Role already exists",
                )

            role.name = name

        if description is not None:
            role.description = description

        return RoleRepository.update(db, role)

    @staticmethod
    def delete_role(
        db: Session,
        role_id: UUID,
    ):
        role = RoleRepository.get_by_id(db, role_id)

        if not role:
            raise HTTPException(
                status_code=404,
                detail="Role not found",
            )

        if role.name == "Super Admin":
            raise HTTPException(
                status_code=400,
                detail="Super Admin role cannot be deleted",
            )

        RoleRepository.delete(db, role)

        return {
            "message": "Role deleted successfully"
        }

    @staticmethod
    def assign_permissions(
        db: Session,
        role_id: UUID,
        permissions: list[str],
    ):
        role = RoleRepository.get_by_id(db, role_id)

        if not role:
            raise HTTPException(
                status_code=404,
                detail="Role not found",
            )

        db.query(RolePermission).filter(
            RolePermission.role_id == role.id
        ).delete()

        db.flush()

        for permission_name in permissions:

            permission = (
                db.query(Permission)
                .filter(Permission.name == permission_name)
                .first()
            )

            if not permission:
                raise HTTPException(
                    status_code=404,
                    detail=f"Permission '{permission_name}' not found",
                )

            db.add(
                RolePermission(
                    role_id=role.id,
                    permission_id=permission.id,
                )
            )

        db.commit()

        return {
            "message": "Permissions assigned successfully"
        }
    @staticmethod
    def get_permissions(
        db: Session,
        role_id: UUID,
    ):
        role = RoleRepository.get_by_id(db, role_id)

        if not role:
            raise HTTPException(
                status_code=404,
                detail="Role not found",
            )

        return [
            role_permission.permission.name
            for role_permission in role.permissions
        ]