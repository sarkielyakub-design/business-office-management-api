from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import all models so SQLAlchemy metadata is registered
import app.db.base


# ============================================================
# Routers
# ============================================================

from app.api.v1.auth.routes import (
    router as auth_router,
)

from app.api.v1.roles.routes import (
    router as role_router,
)

from app.api.v1.users.routes import (
    router as user_router,
)

from app.api.v1.offices.routes import (
    router as office_router,
)

from app.api.v1.departments.routes import (
    router as department_router,
)

from app.api.v1.staff.routes import (
    router as staff_router,
)

from app.api.v1.attendance.routes import (
    router as attendance_router,
)

from app.api.v1.product_categories.routes import (
    router as product_category_router,
)

from app.api.v1.products.routes import (
    router as product_router,
)

from app.api.v1.stock_transactions.routes import (
    router as stock_transaction_router,
)

from app.api.v1.suppliers.routes import (
    router as supplier_router,
)

from app.api.v1.purchase_orders.routes import (
    router as purchase_order_router,
)

from app.api.v1.purchase_order_items.routes import (
    router as purchase_order_item_router,
)

from app.api.v1.goods_receivings.routes import (
    router as goods_receiving_router,
)

from app.api.v1.goods_receiving_items.routes import (
    router as goods_receiving_item_router,
)

from app.api.v1.permissions.routes import (
    router as permission_router,
)

from app.api.v1.warehouses.routes import (
    router as warehouses_router,
)


# ============================================================
# Application
# ============================================================

app = FastAPI(
    title="Business Office Management API",
    description="Production Business Office Management System API",
    version="1.0.0",
)


# ============================================================
# CORS
# ============================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        # Local development
        "http://localhost:3000",
        "http://127.0.0.1:3000",

        # Production frontend
        "https://business-office-management-6czxz1do5.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# Root Endpoint
# ============================================================

@app.get(
    "/",
    tags=["Root"],
)
def root():
    return {
        "success": True,
        "message": "Business Office Management API is running",
        "version": "1.0.0",
    }


# ============================================================
# Health Check
# ============================================================

@app.get(
    "/health",
    tags=["Health"],
)
def health():
    return {
        "success": True,
        "status": "healthy",
        "service": "business-office-management-api",
    }


# ============================================================
# API ROUTERS
# ============================================================

API_PREFIX = "/api/v1"


# ----------------------------
# Authentication
# ----------------------------

app.include_router(
    auth_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Roles
# ----------------------------

app.include_router(
    role_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Users
# ----------------------------

app.include_router(
    user_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Offices
# ----------------------------

app.include_router(
    office_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Departments
# ----------------------------

app.include_router(
    department_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Staff
# ----------------------------

app.include_router(
    staff_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Attendance
# ----------------------------

app.include_router(
    attendance_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Product Categories
# ----------------------------

app.include_router(
    product_category_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Products
# ----------------------------

app.include_router(
    product_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Stock Transactions
# ----------------------------

app.include_router(
    stock_transaction_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Suppliers
# ----------------------------

app.include_router(
    supplier_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Purchase Orders
# ----------------------------

app.include_router(
    purchase_order_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Purchase Order Items
# ----------------------------

app.include_router(
    purchase_order_item_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Goods Receiving
# ----------------------------

app.include_router(
    goods_receiving_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Goods Receiving Items
# ----------------------------

app.include_router(
    goods_receiving_item_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Permissions
# ----------------------------

app.include_router(
    permission_router,
    prefix=API_PREFIX,
)


# ----------------------------
# Warehouses
# ----------------------------

app.include_router(
    warehouses_router,
    prefix=API_PREFIX,
)