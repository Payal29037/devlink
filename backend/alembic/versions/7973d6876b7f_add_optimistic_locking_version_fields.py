"""add optimistic locking version fields

Revision ID: 7973d6876b7f
Revises: d87970cbb1e6
Create Date: 2026-07-22 23:46:01.124107

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7973d6876b7f'
down_revision: Union[str, Sequence[str], None] = 'd87970cbb1e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column(
            "version",
            sa.Integer(),
            nullable=False,
            server_default="1",
        ),
    )

    op.add_column(
        "projects",
        sa.Column(
            "version",
            sa.Integer(),
            nullable=False,
            server_default="1",
        ),
    )



def downgrade() -> None:
   op.drop_column("projects", "version")
    op.drop_column("users", "version")