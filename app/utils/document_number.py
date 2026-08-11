from datetime import datetime


def _generate_number(
    prefix: str,
    count: int,
    office_code: str | None = None,
) -> str:
    """
    Generic document number generator.

    Example:
        GRN-20260722-00001
        PO-20260722-00025
        INV-20260722-00120

    With office:
        KNO-GRN-20260722-00001
        ABJ-PO-20260722-00001
    """

    today = datetime.utcnow().strftime("%Y%m%d")
    sequence = f"{count + 1:05d}"

    if office_code:
        return f"{office_code.upper()}-{prefix}-{today}-{sequence}"

    return f"{prefix}-{today}-{sequence}"


def generate_supplier_code(count: int) -> str:
    return _generate_number("SUP", count)


def generate_product_code(count: int) -> str:
    return _generate_number("PRD", count)


def generate_purchase_order_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "PO",
        count,
        office_code,
    )


def generate_grn_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "GRN",
        count,
        office_code,
    )


def generate_sales_order_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "SO",
        count,
        office_code,
    )


def generate_invoice_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "INV",
        count,
        office_code,
    )


def generate_payment_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "PAY",
        count,
        office_code,
    )


def generate_transfer_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "TRF",
        count,
        office_code,
    )


def generate_adjustment_number(
    count: int,
    office_code: str | None = None,
) -> str:
    return _generate_number(
        "ADJ",
        count,
        office_code,
    )


def generate_customer_code(count: int) -> str:
    return _generate_number("CUS", count)


def generate_warehouse_code(count: int) -> str:
    return _generate_number("WH", count)


def generate_staff_code(count: int) -> str:
    return _generate_number("STF", count)