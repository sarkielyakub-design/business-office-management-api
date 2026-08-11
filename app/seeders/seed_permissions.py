from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.permission import Permission
from app.models.role import Role
from app.models.role_permission import RolePermission

PERMISSIONS = [
    # Users
    "users.view",
    "users.create",
    "users.update",
    "users.delete",

    # Roles
    "roles.view",
    "roles.create",
    "roles.update",
    "roles.delete",

    # Products
    "products.view",
    "products.create",
    "products.update",
    "products.delete",

    # Categories
    "categories.view",
    "categories.create",
    "categories.update",
    "categories.delete",

    # Suppliers
    "suppliers.view",
    "suppliers.create",
    "suppliers.update",
    "suppliers.delete",

    # Inventory
    "inventory.view",
    "inventory.adjust",

    # Purchases
    "purchases.view",
    "purchases.create",
    "purchases.update",
    "purchases.delete",

    # Sales
    "sales.view",
    "sales.create",
    "sales.update",
    "sales.delete",
    "sales.refund",

    # Customers
    "customers.view",
    "customers.create",
    "customers.update",
    "customers.delete",

    # Reports
    "reports.view",

    # Dashboard
    "dashboard.view",

    # Settings
    "settings.manage",

    # Audit
    "audit.view",
    #office
    "offices.view",
"offices.create",
"offices.update",
"offices.delete",
    "departments.view",
"departments.create",
"departments.update",
"departments.delete",

"attendance.view",
"attendance.create",
"attendance.update",
"attendance.delete",
"attendance.clock_in",
"attendance.clock_out",

# Staff
"staff.view",
"staff.create",
"staff.update",
"staff.delete",
"staff.assign_user",

# Product Categories
"product_category.view",
"product_category.create",
"product_category.update",
"product_category.delete",

# Products
"product.view",
"product.create",
"product.update",
"product.delete",
#stock

"stock.view",
"stock.create",
"stock.update",
"stock.delete",
#supplier
"supplier.view",
"supplier.create",
"supplier.update",
"supplier.delete",
#purchase
"purchase_order.view",
"purchase_order.create",
"purchase_order.update",
"purchase_order.approve",
"purchase_order.delete",
"purchase_order.cancel",

#purchase item
"purchase_order_item.view",
"purchase_order_item.create",
"purchase_order_item.update",
"purchase_order_item.delete",
#good reciving
"goods_receiving.view",
"goods_receiving.create",
"goods_receiving.update",
"goods_receiving.delete",
"goods_receiving.complete",

"goods_receiving_item.view",
"goods_receiving_item.create",
"goods_receiving_item.update",
"goods_receiving_item.delete",
]


def seed_permissions(db: Session):
    super_admin = (
        db.query(Role)
        .filter(Role.name == "Super Admin")
        .first()
    )

    if not super_admin:
        print("❌ Super Admin role not found.")
        return

    for permission_name in PERMISSIONS:

        permission = (
            db.query(Permission)
            .filter(Permission.name == permission_name)
            .first()
        )

        if not permission:
            permission = Permission(
                name=permission_name,
                description=permission_name,
            )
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
    print("✅ Permissions seeded successfully.")


if __name__ == "__main__":
    db = SessionLocal()

    try:
        seed_permissions(db)
    finally:
        db.close()
        supplier_permissions = [
    {
        "name": "supplier.view",
        "description": "View Suppliers",
    },
    {
        "name": "supplier.create",
        "description": "Create Supplier",
    },
    {
        "name": "supplier.update",
        "description": "Update Supplier",
    },
    {
        "name": "supplier.delete",
        "description": "Delete Supplier",
    },
]