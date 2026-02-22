"""add last columns

Revision ID: 8e70a837b8d2
Revises: 16677513521e
Create Date: 2026-02-18 22:53:11.051360

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8e70a837b8d2'
down_revision: Union[str, Sequence[str], None] = '16677513521e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('published', sa.Boolean(),
                                    nullable=False, server_default=sa.text('TRUE')))
    op.add_column('posts', sa.Column('created_at', sa.TIMESTAMP(timezone=True),
                                    server_default=sa.text('NOW()'), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column(table_name='posts', column_name='published')
    op.drop_column(table_name='posts', column_name='created_at')
    
    pass
