"""change todos priority to integer

Revision ID: 81ae73d5e900
Revises: 
Create Date: 2026-12-09 01:26:36.999756

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '81ae73d5e900'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('todos') as batch_op:
        batch_op.alter_column('priority',
                              existing_type=sa.VARCHAR(),
                              type_=sa.Integer(),
                              existing_nullable=False)
    with op.batch_alter_table('users') as batch_op:
        batch_op.drop_column('phone_number')


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('users') as batch_op:
        batch_op.add_column(sa.Column('phone_number', sa.VARCHAR(), nullable=True))

    with op.batch_alter_table('todos') as batch_op:
        batch_op.alter_column('priority',
                              existing_type=sa.Integer(),
                              type_=sa.VARCHAR(),
                              existing_nullable=False)
