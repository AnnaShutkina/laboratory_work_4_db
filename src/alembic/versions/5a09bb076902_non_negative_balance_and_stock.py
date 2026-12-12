"""non negative balance and stock

Revision ID: 5a09bb076902
Revises: 
Create Date: 2026-12-11 18:08:34.375215

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5a09bb076902'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_check_constraint(
        'ck_users_balance_nonneg',
        'users',
        'balance >= 0'
    )
    op.create_check_constraint(
        'ck_products_non_stockout',
        'products',
        'stock >= 0'
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('ck_users_balance_nonneg', 'users', type_='check')
    op.drop_constraint('ck_prodacts_non_stockout', 'prodacts', type_='check')
