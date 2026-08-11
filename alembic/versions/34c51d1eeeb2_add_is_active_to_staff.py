"""add is_active to staff

Revision ID: 34c51d1eeeb2
Revises: 784e2e6b833a
Create Date: 2026-08-10
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "34c51d1eeeb2"
down_revision: Union[str, Sequence[str], None] = "784e2e6b833a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add the column with a temporary server default so
    # existing staff records receive True.
    op.add_column(
        "staff",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
    )

    # Remove the database-level default after existing
    # records have been populated.
    op.alter_column(
        "staff",
        "is_active",
        server_default=None,
    )


def downgrade() -> None:
    op.drop_column("staff", "is_active")