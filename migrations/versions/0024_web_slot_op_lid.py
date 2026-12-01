"""Rij-slot op het lid voor botenloods_web en botenloods_taken (#44).

erop_zetten vergrendelt het lid van de eigenaar met FOR KEY SHARE, zodat een import die het lid
oud-lid maakt niet langs de wachtlijst glipt. PostgreSQL vraagt voor elk rij-slot ook UPDATE op
minstens één kolom. De webrol krijgt dat op de sleutelkolom id, en de worker ook omdat flask seed
erop_zetten aanroept. De applicatie schrijft die kolom nooit, en een lid met boten of een account houdt zijn id door de verwijzingen vast. Leden schrijft verder
alleen de API (ADR-004, 0006); de overige kolommen blijven alleen leesbaar voor web en worker.

De downgrade trekt dit kolomrecht in; tabelrechten blijven zoals 0003 ze liet.

Revision ID: 0024
Revises: 0023
"""

from alembic import op

revision = '0024'
down_revision = '0023'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("GRANT UPDATE (id) ON lid TO botenloods_web, botenloods_taken")


def downgrade():
    op.execute("REVOKE UPDATE (id) ON lid FROM botenloods_web, botenloods_taken")
