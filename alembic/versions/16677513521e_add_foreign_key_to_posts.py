"""add foreign key to posts

Revision ID: 16677513521e
Revises: f0617ea8537f
Create Date: 2026-02-18 12:45:29.862979

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '16677513521e'
down_revision: Union[str, Sequence[str], None] = 'f0617ea8537f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('posts_users_fk', source_table='posts', referent_table='users',
                          local_cols=['owner_id'], remote_cols=['id'], ondelete='CASCADE')
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('posts_users_fk',table_name='posts')
    op.drop_column(table_name='posts', column_name='owner_id')
    pass
