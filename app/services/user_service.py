from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password


class UserService:

    @staticmethod
    def list_users(db: Session):
        return UserRepository.get_all(db).all()

    @staticmethod
    def get_user(
        db: Session,
        user_id: UUID,
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        return user

    @staticmethod
    def create_user(
        db: Session,
        first_name: str,
        last_name: str,
        email: str,
        phone: str | None,
        password: str,
    ):
        existing = UserRepository.get_by_email(
            db,
            email,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists",
            )

        user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            password=hash_password(password),
            is_active=True,
            is_verified=False,
        )

        return UserRepository.create(
            db,
            user,
        )

    @staticmethod
    def update_user(
        db: Session,
        user_id: UUID,
        first_name: str | None,
        last_name: str | None,
        phone: str | None,
        is_active: bool | None,
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        if first_name is not None:
            user.first_name = first_name

        if last_name is not None:
            user.last_name = last_name

        if phone is not None:
            user.phone = phone

        if is_active is not None:
            user.is_active = is_active

        return UserRepository.update(
            db,
            user,
        )

    @staticmethod
    def delete_user(
        db: Session,
        user_id: UUID,
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        db.query(UserRole).filter(
            UserRole.user_id == user.id
        ).delete()

        UserRepository.delete(
            db,
            user,
        )

        return {
            "message": "User deleted successfully"
        }

    @staticmethod
    def assign_roles(
        db: Session,
        user_id: UUID,
        role_ids: list[UUID],
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        # Remove existing roles
        db.query(UserRole).filter(
            UserRole.user_id == user.id
        ).delete()

        # Assign new roles
        for role_id in role_ids:

            role = (
                db.query(Role)
                .filter(
                    Role.id == role_id,
                    Role.is_active.is_(True),
                )
                .first()
            )

            if not role:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Role {role_id} not found or inactive",
                )

            db.add(
                UserRole(
                    user_id=user.id,
                    role_id=role.id,
                )
            )

        db.commit()

        return {
            "message": "Roles assigned successfully"
        }

    @staticmethod
    def get_user_roles(
        db: Session,
        user_id: UUID,
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        return [
            user_role.role
            for user_role in user.roles
            if user_role.role.is_active
        ]

    @staticmethod
    def reset_password(
        db: Session,
        user_id: UUID,
        new_password: str,
    ):
        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        user.password = hash_password(
            new_password
        )

        return UserRepository.update(
            db,
            user,
        )