"""Bewaartermijn van 5 jaar (BLB-026, ADR-006): logregels, kijkers van wie het gekoppelde lid oud-lid is
(ADR-015, #353; beheerders blijven), en oud-leden van wie geen boot een
plaats heeft, met hun boten en foto's. Ook verlopen bezettingsimports en naamkoppelingen die 5 jaar
niet zijn gebruikt (ADR-014 §3); een koppeling aan een verwijderd lid gaat mee met het lid. Draait dagelijks in de worker als botenloods_taken, de
enige rol die logregels mag verwijderen (ADR-007).

Kopieën: logregels die naar een opgeschoond oud-lid of zijn boten verwijzen, gaan mee (#525); foto's staan in de database
(ADR-008), niet op schijf; de wachtlijst volgt de boot via de cascade; de import maakt een
opgeschoond oud-lid niet opnieuw aan: het valt buiten de termijn (leden.synchroniseer, #298). Back-ups vallen
buiten de applicatie (besluit stakeholder 2026-10-30).
"""

from datetime import UTC, datetime, time
from zoneinfo import ZoneInfo

from flask import current_app
from sqlalchemy import delete, func, select

from app.domein import Actor, log, vandaag
from app.domein.leden import BEWAARJAREN, IMPORT_SLOT, jaren_terug, oud_lid, termijn_verlopen
from app.models import (
    Afbeelding,
    Beheerder,
    Bezettingsimport,
    Boot,
    Lid,
    Logregel,
    Naamkoppeling,
    Taakrun,
    db,
)

TAAK = "opschoning"
SLOT = 2  # sleutel van de advisory lock; 1 is de import
ACTOR = Actor("taak", None, TAAK)


def opschonen(dag):
    """Verwijdert in de lopende transactie en geeft de aantallen; de aanroeper commit.

    Begin van de termijn: de opzegdatum, of uit_bron_op als die ontbreekt (architectuur §9
    besluit 4). Alleen een boot met een plaats houdt het opschonen tegen (besluit 2026-10-30).
    """
    logregels = db.session.execute(
        delete(Logregel).where(Logregel.tijdstip < jaren_terug(datetime.now(UTC), BEWAARJAREN))
    ).rowcount
    # Vóór de leden: daarna zou ON DELETE SET NULL de koppeling al gewist hebben. De voorwaarden
    # staan in de DELETE zelf, zodat PostgreSQL de rij opnieuw toetst na een gelijktijdige
    # rolwijziging of koppeling. Core-delete: session.delete leest alle kolommen, en de worker leest
    # er vier (ADR-007).
    kijkers = db.session.execute(
        delete(Beheerder).where(Beheerder.rol == "kijker",
                                Beheerder.lid_id.in_(select(Lid.id).where(oud_lid(dag))))
        .returning(Beheerder.id, Beheerder.gebruikersnaam, Beheerder.lid_id)
        .execution_options(synchronize_session=False)).all()
    for kijker in kijkers:
        log.schrijf(ACTOR, "beheerder.verwijderd", [f"beheerder:{kijker.id}", f"lid:{kijker.lid_id}"],
                    {"gebruikersnaam": kijker.gebruikersnaam, "reden": "oud-lid"})
    op_een_plaats = select(Boot.lid_id).join(Boot.plaats).where(Boot.lid_id.is_not(None))
    ids = db.session.scalars(select(Lid.id).where(
        termijn_verlopen(dag), Lid.id.not_in(op_een_plaats))
    ).all()
    # Een boot die intussen een andere eigenaar kreeg, valt hier buiten: DELETE leest de rij
    # opnieuw na het slot. Een oud-lid krijgt geen nieuwe boot of plaats (BLB-005, BLB-008); alleen
    # de import kan het weer actief maken, en die wacht op het importslot uit draai (#49).
    boten = db.session.execute(
        delete(Boot).where(Boot.lid_id.in_(ids)).returning(Boot.id, Boot.afbeelding_id)
        .execution_options(synchronize_session=False)).all()
    fotos = [b.afbeelding_id for b in boten if b.afbeelding_id is not None]
    # Regels over het oud-lid of zijn boten gaan mee: daarin staat de bootnaam (#525, besluit 2026-12-03).
    weg = [f"lid:{i}" for i in ids] + [f"boot:{b.id}" for b in boten]
    if weg:
        logregels += db.session.execute(
            delete(Logregel).where(Logregel.verwijzingen.overlap(weg))).rowcount
    db.session.execute(delete(Afbeelding).where(Afbeelding.id.in_(fotos))
                       .execution_options(synchronize_session=False))
    db.session.execute(delete(Lid).where(Lid.id.in_(ids))
                       .execution_options(synchronize_session=False))
    imports = db.session.execute(delete(Bezettingsimport).where(
        Bezettingsimport.verloopt_op <= func.now())).rowcount
    koppelingen = db.session.execute(delete(Naamkoppeling).where(
        Naamkoppeling.gebruikt_op < jaren_terug(datetime.now(UTC), BEWAARJAREN))).rowcount
    return {"logregels": logregels, "kijkers": len(kijkers), "leden": len(ids), "boten": len(boten), "fotos": len(fotos),
            "imports": imports, "koppelingen": koppelingen}


def gedraaid_op(dag):
    begin = datetime.combine(dag, time(), ZoneInfo(current_app.config["TZ"]))
    return db.session.scalar(
        select(Taakrun.id).where(Taakrun.taak == TAAK, Taakrun.gestart_op >= begin).limit(1)
    ) is not None


def draai(dag=None):
    """Eén keer per dag, ook na een fout: dan volgt de volgende dag een nieuwe poging (ADR-007).
    Nooit twee tegelijk, en niet tijdens een import: die kan een oud-lid weer actief maken (#49).
    Loopt er een import, dan volgt de volgende ronde een nieuwe poging. Geeft de aantallen, of None
    als er niets te doen was."""
    dag = dag or vandaag()
    # Eerst zonder slot kijken: anders neemt elke ronde na het tijdstip het importslot (#346).
    if gedraaid_op(dag):
        db.session.rollback()
        return None
    if (not db.session.scalar(select(func.pg_try_advisory_xact_lock(SLOT)))
            or not db.session.scalar(select(func.pg_try_advisory_xact_lock(IMPORT_SLOT)))
            or gedraaid_op(dag)):
        db.session.rollback()
        return None
    gestart = datetime.now(UTC)
    try:
        aantallen = opschonen(dag)
        run = Taakrun(taak=TAAK, status="geslaagd", gestart_op=gestart,
                      beeindigd_op=datetime.now(UTC), aantallen=aantallen)
        db.session.add(run)
        db.session.flush()
        log.schrijf(ACTOR, "opschoning.uitgevoerd", [f"taakrun:{run.id}"], aantallen)
        db.session.commit()
    except Exception as fout:
        db.session.rollback()
        # Alleen de foutklasse: een exceptietekst kan gegevens bevatten (ADR-010).
        db.session.add(Taakrun(taak=TAAK, status="mislukt", gestart_op=gestart,
                               beeindigd_op=datetime.now(UTC),
                               foutmelding=f"{type(fout).__name__}: de opschoning is mislukt. "
                                           "Morgen volgt een nieuwe poging."))
        db.session.commit()
        raise
    return aantallen
