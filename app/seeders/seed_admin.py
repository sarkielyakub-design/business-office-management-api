from sqlalchemy.orm import Session
from app.db import base  # noqa: F401
from app.db.session import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.core.security import hash_password
if __name__ == "__main__":
    db = SessionLocal()

    try:
        seed_permissions(db)
    finally:
        db.close()

def seed_super_admin():
    db: Session = SessionLocal()

    try:
        # Check if Super Admin role exists
        role = (
            db.query(Role)
            .filter(Role.name == "Super Admin")
            .first()
        )

        if not role:
            role = Role(
                name="Super Admin",
                description="System Super Administrator",
            )
            db.add(role)
            db.commit()
            db.refresh(role)

        # Check if admin user exists
        user = (
            db.query(User)
            .filter(User.email == "admin@office.com")
            .first()
        )

        if not user:
            user = User(
                first_name="System",
                last_name="Administrator",
                email="admin@office.com",
                password=hash_password("Admin@123"),
                is_active=True,
            )

            db.add(user)
            db.commit()
            db.refresh(user)

            user_role = UserRole(
                user_id=user.id,
                role_id=role.id,
            )

            db.add(user_role)
            db.commit()

            print("✅ Super Admin created successfully.")

        else:
            print("ℹ️ Super Admin already exists.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_super_admin()

def seed_permissions(db: Session):

    super_admin = (
        db.query(Role)
        .filter(Role.name == "Super Admin")
        .first()
    )

    if not super_admin:
        print("Super Admin role not found.")
        return

    for permission_name in PERMISSIONS:

        permission = (
            db.query(Permission)
            .filter(Permission.name == permission_name)
            .first()
        )

        if not permission:
            permission = Permission(name=permission_name)
            db.add(permission)
            db.flush()

        exists = (
            db.query(RolePermission)
            .filter(
                RolePermission.role_id == super_admin.id,
                RolePermission.permission_id == permission.id,
            )
            .first()
        )

        if not exists:
            db.add(
                RolePermission(
                    role_id=super_admin.id,
                    permission_id=permission.id,
                )
            )

    db.commit()

    print("Permissions seeded successfully.")