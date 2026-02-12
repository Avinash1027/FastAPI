"""changed column column

Revision ID: f80a36daeb43
Revises: 58275fd53381
Create Date: 2026-01-24 21:29:42.226568

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f80a36daeb43'
down_revision: Union[str, Sequence[str], None] = '58275fd53381'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
