from __future__ import annotations

from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.product import Product


class InventoryService:
    """
    Centralized inventory management service.

    This service should be used by:
    - Goods Receiving
    - Sales
    - Sales Returns
    - Purchase Returns
    - Warehouse Transfers
    - Stock Adjustments
    """

    def __init__(self, db: Session):
        self.db = db

    # ----------------------------
    # Stock Queries
    # ----------------------------

    @staticmethod
    def available_stock(product: Product) -> Decimal:
        """
        Available Stock = In Stock - Reserved
        """
        return product.quantity_in_stock - product.reserved_quantity

    @staticmethod
    def is_stock_available(
        product: Product,
        quantity: Decimal,
    ) -> bool:
        return InventoryService.available_stock(product) >= quantity

    # ----------------------------
    # Stock In
    # ----------------------------

    def increase_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        product.quantity_in_stock += quantity

        return product

    # ----------------------------
    # Stock Out
    # ----------------------------

    def decrease_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        available = self.available_stock(product)

        if available < quantity:
            raise ValueError(
                f"Insufficient stock. Available: {available}"
            )

        product.quantity_in_stock -= quantity

        return product

    # ----------------------------
    # Reserve Stock
    # ----------------------------

    def reserve_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        available = self.available_stock(product)

        if available < quantity:
            raise ValueError(
                f"Cannot reserve {quantity}. Only {available} available."
            )

        product.reserved_quantity += quantity

        return product

    # ----------------------------
    # Release Reserved Stock
    # ----------------------------

    def release_reserved_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if product.reserved_quantity < quantity:
            raise ValueError("Reserved quantity is insufficient.")

        product.reserved_quantity -= quantity

        return product

    # ----------------------------
    # Stock Adjustment
    # ----------------------------

    def adjust_stock(
        self,
        product: Product,
        new_quantity: Decimal,
    ) -> Product:

        if new_quantity < 0:
            raise ValueError("Stock cannot be negative.")

        product.quantity_in_stock = new_quantity

        return product

    # ----------------------------
    # Damage / Loss
    # ----------------------------

    def write_off_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if product.quantity_in_stock < quantity:
            raise ValueError("Insufficient stock.")

        product.quantity_in_stock -= quantity

        return product

    # ----------------------------
    # Cancel Reservation & Ship
    # ----------------------------

    def consume_reserved_stock(
        self,
        product: Product,
        quantity: Decimal,
    ) -> Product:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if product.reserved_quantity < quantity:
            raise ValueError("Reserved quantity is insufficient.")

        product.reserved_quantity -= quantity
        product.quantity_in_stock -= quantity

        return product

    # ----------------------------
    # Weighted Average Cost
    # ----------------------------

    @staticmethod
    def calculate_average_cost(
        current_stock: Decimal,
        current_cost: Decimal,
        received_qty: Decimal,
        received_cost: Decimal,
    ) -> Decimal:
        """
        Weighted Average Cost Formula
        """

        total_stock = current_stock + received_qty

        if total_stock == 0:
            return Decimal("0.00")

        return (
            (current_stock * current_cost)
            + (received_qty * received_cost)
        ) / total_stock