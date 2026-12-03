"""Bootsoortnaam uniek zonder op hoofdletters te letten (#522), zoals uq_rek_naam.

Twee gelijktijdige verzoeken kwamen langs de controle in het domein met namen die alleen in
hoofdletters verschilden. Staan er al zulke namen, dan stopt de upgrade met de namen in de melding:
een beheerder hernoemt of verwijdert er eerst één. De downgrade zet de oude unieke sleutel terug.

Revision ID: 0025
Revises: 0024
"""

import sqlalchemy as sa
from alembic import op

revision = '0025'
down_revision = '0024'
branch_labels = None
depends_on = None


def upgrade():
    dubbel = op.get_bind().execute(sa.text(
        "SELECT string_agg(naam, ', ' ORDER BY naam COLLATE \"C\") FROM bootsoort GROUP BY lower(naam) "
        "HAVING count(*) > 1")).scalars().all()
    if dubbel:
        raise RuntimeError("Bootsoorten die alleen in hoofdletters verschillen: "
                           + "; ".join(dubbel) + ". Hernoem of verwijder er eerst één.")
    op.drop_constraint('bootsoort_naam_key', 'bootsoort', type_='unique')
    op.create_index('uq_bootsoort_naam', 'bootsoort', [sa.text('lower(naam)')], unique=True)


def downgrade():
    op.drop_index('uq_bootsoort_naam', table_name='bootsoort')
    op.create_unique_constraint('bootsoort_naam_key', 'bootsoort', ['naam'])
