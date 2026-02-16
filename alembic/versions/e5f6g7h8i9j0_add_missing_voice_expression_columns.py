"""add missing voice expression columns

Revision ID: e5f6g7h8i9j0
Revises: d1e2f3a4b5c6
Create Date: 2026-02-16 11:35:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e5f6g7h8i9j0'
down_revision: Union[str, Sequence[str], None] = 'd1e2f3a4b5c6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add missing voice expression columns."""
    # Base Profile
    op.add_column('agent_configs', sa.Column('voice_pitch', sa.Integer(), server_default='0', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_volume', sa.Integer(), server_default='100', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_style_degree', sa.Float(), server_default='1.0', nullable=True))
    
    # Phone Profile
    op.add_column('agent_configs', sa.Column('voice_pitch_phone', sa.Integer(), server_default='0', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_volume_phone', sa.Integer(), server_default='100', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_style_degree_phone', sa.Float(), server_default='1.0', nullable=True))

    # Telnyx Profile
    op.add_column('agent_configs', sa.Column('voice_pitch_telnyx', sa.Integer(), server_default='0', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_volume_telnyx', sa.Integer(), server_default='100', nullable=True))
    op.add_column('agent_configs', sa.Column('voice_style_degree_telnyx', sa.Float(), server_default='1.0', nullable=True))


def downgrade() -> None:
    """Remove added columns."""
    op.drop_column('agent_configs', 'voice_style_degree_telnyx')
    op.drop_column('agent_configs', 'voice_volume_telnyx')
    op.drop_column('agent_configs', 'voice_pitch_telnyx')
    
    op.drop_column('agent_configs', 'voice_style_degree_phone')
    op.drop_column('agent_configs', 'voice_volume_phone')
    op.drop_column('agent_configs', 'voice_pitch_phone')
    
    op.drop_column('agent_configs', 'voice_style_degree')
    op.drop_column('agent_configs', 'voice_volume')
    op.drop_column('agent_configs', 'voice_pitch')
