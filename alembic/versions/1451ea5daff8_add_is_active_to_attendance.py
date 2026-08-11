"""add is_active to attendance

Revision ID: 1451ea5daff8
Revises: 34c51d1eeeb2
Create Date: 2026-08-10 11:32:18.518543

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "1451ea5daff8"
down_revision: Union[str, Sequence[str], None] = "34c51d1eeeb2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add is_active column to attendance."""

    op.add_column(
        "attendance",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
    )

    op.alter_column(
        "attendance",
        "is_active",
        server_default=None,
    )


def downgrade() -> None:
    """Remove is_active column from attendance."""

    op.drop_column(
        "attendance",
        "is_active",
    )
