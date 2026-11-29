"""add application steps to schemes

Revision ID: 96c2519f39ef
Revises: 307d8ea2ce6a
Create Date: 2026-08-24
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = "96c2519f39ef"
down_revision: Union[str, Sequence[str], None] = "307d8ea2ce6a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "schemes",
        sa.Column(
            "application_steps",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
    )

    op.alter_column(
        "schemes",
        "application_steps",
        server_default=None,
    )


def downgrade() -> None:
    op.drop_column(
        "schemes",
        "application_steps",
    )