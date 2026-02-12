"""changed column column

Revision ID: abd37092a191
Revises: f80a36daeb43
Create Date: 2026-01-24 21:31:28.257771

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'abd37092a191'
down_revision: Union[str, Sequence[str], None] = 'f80a36daeb43'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
