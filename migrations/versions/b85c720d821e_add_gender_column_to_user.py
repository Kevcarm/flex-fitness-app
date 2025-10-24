"""add gender column to user

Revision ID: b85c720d821e
Revises: 25b5718043f7
Create Date: 2025-10-24 12:24:51.050654

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b85c720d821e'
down_revision = '25b5718043f7'
branch_labels = None
depends_on = None


def upgrade():
    # Add the 'gender' column to 'user' table
    op.add_column('user', sa.Column('gender', sa.String(length=20), nullable=True))

def downgrade():
    # Remove the 'gender' column if we rollback
    op.drop_column('user', 'gender')