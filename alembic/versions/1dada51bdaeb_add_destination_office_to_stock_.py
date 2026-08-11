"""add destination office to stock transactions

Revision ID: 1dada51bdaeb
Revises: 1451ea5daff8
Create Date: 2026-08-10
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "1dada51bdaeb"
down_revision: Union[str, None] = "1451ea5daff8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "stock_transactions",
        sa.Column(
            "destination_office_id",
            sa.UUID(),
            nullable=True,
        ),
    )

    op.create_index(
        "ix_stock_transactions_destination_office_id",
        "stock_transactions",
        ["destination_office_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_stock_transactions_destination_office_id",
        "stock_transactions",
        "offices",
        ["destination_office_id"],
        ["id"],
        ondelete="RESTRICT",
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_stock_transactions_destination_office_id",
        "stock_transactions",
        type_="foreignkey",
    )

    op.drop_index(
        "ix_stock_transactions_destination_office_id",
        table_name="stock_transactions",
    )

    op.drop_column(
        "stock_transactions",
        "destination_office_id",
    )