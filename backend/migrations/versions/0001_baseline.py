"""Create the initial Alembic version baseline.

Revision ID: 0001_baseline
Revises:
Create Date: 2026-12-14
"""

from typing import Sequence, Union

from alembic import op

revision: str = "0001_baseline"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # This baseline records migration history; domain tables arrive in later revisions.
    pass


def downgrade() -> None:
    pass
