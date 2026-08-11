from app.models.user import User


class PermissionService:

    @staticmethod
    def has_permission(user: User, permission_name: str) -> bool:
        """
        Check whether a user has a specific permission.
        Super Admin bypasses all permission checks.
        """

        for user_role in user.roles:
            role = user_role.role

            if role.name.lower() == "super admin":
                return True

            for role_permission in role.permissions:
                if role_permission.permission.name == permission_name:
                    return True

        return False