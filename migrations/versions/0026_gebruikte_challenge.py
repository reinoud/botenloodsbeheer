"""Gebruikte WebAuthn-challenges (#523).

De challenge staat in de ondertekende sessiecookie; een oude kopie van die cookie bleef 12 uur
geldig. De web-app legt elke gebruikte challenge vast en weigert een tweede gebruik. Een rij
ouder dan de geldigheid van een challenge (5 minuten) ruimt de web-app zelf op, dus botenloods_web
krijgt naast INSERT ook SELECT (voor RETURNING) en DELETE. De downgrade verwijdert de tabel.

Revision ID: 0026
Revises: 0025
"""

import sqlalchemy as sa
from alembic import op

revision = '0026'
down_revision = '0025'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('gebruikte_challenge',
    sa.Column('challenge', sa.String(length=100), nullable=False),
    sa.Column('gebruikt_op', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('challenge')
    )
    op.execute("GRANT SELECT, INSERT, DELETE ON gebruikte_challenge TO botenloods_web")


def downgrade():
    op.drop_table('gebruikte_challenge')
