"""Leden: de import via de API en de afgeleide oud-ledenstatus (ADR-004, ADR-012).

Leden worden niet in de applicatie aangemaakt of gewijzigd (BLB-006); alleen de import via
PUT /api/v1/leden schrijft. Records uit de bron zijn externe invoer en worden hier gevalideerd.
"""

import re
import unicodedata
from datetime import UTC, date, datetime

from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import selectinload

from app.domein import Regelfout, log, vandaag, wachtlijst
from app.models import Boot, Lid, Taakrun, db

TAAK = "ledenimport"
IMPORT_SLOT = 1  # sleutel van de advisory lock: nooit twee imports tegelijk
MAX_RECORDS = 5000
# Vaste lijst (BLB-006): de container kiest een reden, de tekst komt van de applicatie.
REDENEN = {
    "bron_onbereikbaar": "De ledenbron is niet bereikbaar.",
    "bron_onleesbaar": "Het antwoord van de ledenbron is onleesbaar.",
    "bron_geweigerd": "De ledenbron weigerde de inloggegevens.",
}
BEWAARJAREN = 5
LIDNUMMER = re.compile(r"[A-Za-z0-9-]{1,20}")
NIET_OPSLAANBAAR = re.compile("[\ud800-\udfff]")  # losse surrogaat: geen UTF-8
# Stuurtekens, opmaaktekens zoals bidi-tekens, en regel- en alineascheiding (U+2028, U+2029)
VERVANGEN = {"Cc", "Cf", "Zl", "Zp"}
# Tekstvelden en hun maximumlengte; langer wordt ingekort.
TEKST = {"naam": 100}
DATUMS = ("lid_sinds", "opzegdatum")
# Vaste redenen voor de lijst op de statuspagina (#381); nooit tekst of waarden uit de bron.
NAAM_ONTBREEKT = "naam ontbreekt"
DATUM_FOUT = "datum niet als JJJJ-MM-DD"
NUMMER_DUBBEL = "lidnummer dubbel"
TEKST_FOUT = "ongeldige tekst"
MAX_ONGELDIG = 10  # lidnummers die bij de run bewaard en getoond worden
ONGELDIGE_LEDEN = "ongeldige_leden"  # sleutel in taakrun.aantallen, nooit in het API-antwoord


class Ongeldig(ValueError):
    pass


class Veiligheidsgrens(Regelfout):
    pass


class ImportLoopt(Regelfout):
    pass


def jaren_terug(dag, jaren):
    try:
        return dag.replace(year=dag.year - jaren)
    except ValueError:  # 29 februari
        return dag.replace(year=dag.year - jaren, day=28)


def buiten_termijn(begin, dag=None):
    """De ene regel voor de bewaartermijn (ADR-006, #298): begin is de opzegdatum, of uit_bron_op als die
    ontbreekt. Een begin van precies BEWAARJAREN jaar geleden valt er nog binnen; leeg of in de
    toekomst ook. Gebruikt door de ledenimport en de keuze; opschonen gebruikt `termijn_verlopen`."""
    return begin is not None and begin < jaren_terug(dag or vandaag(), BEWAARJAREN)


def lid_buiten_termijn(lid, dag=None):
    return buiten_termijn(lid.opzegdatum or lid.uit_bron_op, dag)


def termijn_verlopen(dag=None):
    """SQL-voorwaarde van dezelfde regel als `buiten_termijn`, voor een query op Lid."""
    return func.coalesce(Lid.opzegdatum, Lid.uit_bron_op) < jaren_terug(dag or vandaag(), BEWAARJAREN)


def is_oud_lid(lid, dag=None):
    """Oud-lid: opzegdatum of uit_bron_op is gevuld en is niet later dan vandaag."""
    dag = dag or vandaag()
    return any(d is not None and d <= dag for d in (lid.opzegdatum, lid.uit_bron_op))


def oud_lid(dag=None):
    """SQL-voorwaarde van `is_oud_lid`, voor een query op Lid; twee-waardig (nooit NULL), dus ook onder NOT te gebruiken."""
    dag = dag or vandaag()
    return or_(Lid.opzegdatum <= dag, Lid.uit_bron_op <= dag).is_(True)


def actieve_leden(zoek="", met_oud=False):
    """De leden die geen oud-lid zijn; met zoek alleen die waarvan naam of lidnummer de tekst bevat.
    Met met_oud ook de oud-leden binnen de bewaartermijn (#298)."""
    dag = vandaag()
    niet_opgezegd = or_(Lid.opzegdatum.is_(None), Lid.opzegdatum > dag)
    in_bron = or_(Lid.uit_bron_op.is_(None), Lid.uit_bron_op > dag)
    q = select(Lid).order_by(Lid.naam, Lid.lidnummer)
    q = q.where(termijn_verlopen(dag).is_not(True)) if met_oud else q.where(niet_opgezegd, in_bron)
    if zoek:
        q = q.where(or_(bevat(Lid.naam, zoek), bevat(Lid.lidnummer, zoek)))
    return db.session.scalars(q).all()


def bevat(kolom, zoek):
    """Voorwaarde: kolom bevat zoek, zonder onderscheid in hoofdletters of accenten (#232).
    Beide kanten gaan door unaccent van PostgreSQL (migratie 0021); %, _ en \\ in zoek zijn letterlijk.
    De escape komt na unaccent, want unaccent maakt van bijvoorbeeld ％ een % (AEG-01)."""
    patroon = func.unaccent(zoek)
    for teken in ("\\", "%", "_"):
        patroon = func.replace(patroon, teken, "\\" + teken)
    return func.unaccent(kolom).ilike(func.concat("%", patroon, "%"), escape="\\")


def alle_leden(zoek=""):
    """Alle leden, of die waarvan naam of lidnummer de zoektekst bevat (BLB-019). Elk lid krijgt
    `aantal_boten` mee (#400): al zijn boten, met of zonder plaats, op de wachtlijst of niet; een
    clubboot en een boot zonder eigenaar hebben geen lid. Eén query, geen telling per lid."""
    aantal = select(func.count(Boot.id)).where(Boot.lid_id == Lid.id).scalar_subquery()
    q = select(Lid, aantal).order_by(Lid.naam, Lid.lidnummer)
    if zoek := (zoek or "").strip():
        q = q.where(or_(bevat(Lid.naam, zoek), bevat(Lid.lidnummer, zoek)))
    rijen = db.session.execute(q).all()
    for lid, n in rijen:
        lid.aantal_boten = n  # gewoon attribuut, geen kolom: wordt niet bewaard
    return [lid for lid, _ in rijen]


def boot_of_lid_bevat(zoek):
    """Voorwaarde voor een query met Boot en Lid: de naam van de boot of van het lid bevat de
    zoektekst. Een lege zoektekst laat alles door."""
    if not (zoek := (zoek or "").strip()):
        return True
    return or_(bevat(Boot.naam, zoek), bevat(Lid.naam, zoek))


def lid(lid_id):
    gevonden = db.session.get(Lid, lid_id, options=[
        selectinload(Lid.boten).selectinload(Boot.plaats),
        selectinload(Lid.boten).selectinload(Boot.bootsoort),
        selectinload(Lid.boten).selectinload(Boot.wachtlijst)])
    if gevonden is None:
        raise Regelfout("Dit lid bestaat niet.")
    return gevonden


def _tekst(record, veld):
    waarde = record.get(veld)
    if waarde is None:
        return None
    # UTF-8 weigert een losse surrogaat: het record telt als ongeldig, geen 500 (#478). Een
    # stuurteken (ook NUL, dat PostgreSQL weigert) wordt een spatie, want het record weigeren
    # blokkeert de bezettingsexport (#74, #490). Een bidi-teken of U+2028 ook: die maken een naam
    # misleidend of breken een regel in Excel (#498).
    if not isinstance(waarde, str) or NIET_OPSLAANBAAR.search(waarde):
        raise Ongeldig(TEKST_FOUT)
    waarde = "".join(" " if unicodedata.category(t) in VERVANGEN else t for t in waarde)
    return waarde.strip()[: TEKST[veld]] or None


def _datum(record, veld):
    waarde = record.get(veld)
    if waarde in (None, ""):
        return None
    if not isinstance(waarde, str):
        raise Ongeldig(DATUM_FOUT)
    try:
        return date.fromisoformat(waarde)
    except ValueError:
        raise Ongeldig(DATUM_FOUT) from None


def lidnummer_van(record):
    nummer = record.get("lidnummer") if isinstance(record, dict) else None
    if isinstance(nummer, int) and not isinstance(nummer, bool):
        nummer = str(nummer)
    if not isinstance(nummer, str) or not LIDNUMMER.fullmatch(nummer.strip()):
        return None
    return nummer.strip()


def valideer(record):
    """Geeft de velden van een geldig record, of gooit Ongeldig met de reden van de eerste fout (een
    vaste tekst hierboven). Het lidnummer is al gecontroleerd."""
    velden = {v: _tekst(record, v) for v in TEKST} | {d: _datum(record, d) for d in DATUMS}
    if not velden["naam"]:
        raise Ongeldig(NAAM_ONTBREEKT)
    return velden


def synchroniseer(records, actor):
    """Verwerkt de volledige lijst uit de bron in de lopende transactie; de aanroeper commit.

    Gooit Veiligheidsgrens als minder dan de helft van de actieve leden terugkomt; er is dan
    nog niets gewijzigd. Records met een opzegdatum op of vóór vandaag tellen niet mee (#307).
    Wijzigingen in leden komen niet in het log (ADR-004 v2.1.0); de aantallen gaan naar
    taakrun. Boten van oud-leden gaan van de wachtlijst, met actor in het log (BLB-008, #27).
    Geeft (aantallen, ongeldige_leden); de tweede bevat lidnummers en hoort alleen in taakrun (#381).
    """
    dag = vandaag()
    aantallen = {"ontvangen": len(records), "nieuw": 0, "bijgewerkt": 0, "uit_bron": 0,
                 "ongeldig": 0, "overgeslagen": 0}

    # Ook een record met een geldig lidnummer maar ongeldige velden telt als gezien: anders
    # zou een tikfout in een datum van een lid een oud-lid maken.
    gezien, geldig, tellend = set(), {}, 0
    lijst, zonder_nummer, met_nummer = [], 0, 0
    for record in records:
        nummer = lidnummer_van(record)
        reden = None
        if nummer is None:
            zonder_nummer += 1
        elif nummer in gezien:
            reden = NUMMER_DUBBEL
        if nummer is None or reden:
            aantallen["ongeldig"] += 1
            if reden:
                met_nummer += 1
                lijst.append([nummer, reden])
            continue
        gezien.add(nummer)
        try:
            geldig[nummer] = valideer(record)
        except Ongeldig as fout:
            met_nummer += 1
            lijst.append([nummer, str(fout)])
            # Zonder de inhoud te loggen. Telt niet mee voor de grens: een opzegdatum in een ander
            # formaat mag een halve lijst niet doorlaten; een 409 wijzigt niets (#307).
            aantallen["ongeldig"] += 1
        else:
            # Een opgezegde relatie is geen actief lid: ze telt niet mee voor de grens (#307).
            opzegdatum = geldig[nummer]["opzegdatum"]
            tellend += opzegdatum is None or opzegdatum > dag

    actief = len(actieve_leden())
    if actief and tellend * 2 < actief:
        raise Veiligheidsgrens(
            f"De import leverde {tellend} leden, minder dan de helft van de {actief} "
            "actieve leden. Er is niets gewijzigd."
        )

    # oplopend op id, zoals bevestigen van de bezettingsimport: anders een deadlock (#495)
    bestaand = {lid.lidnummer: lid
                for lid in db.session.scalars(select(Lid).order_by(Lid.id).with_for_update())}
    for nummer, velden in geldig.items():
        lid = bestaand.get(nummer)
        if lid is None:
            # Een oud-lid dat nog niet bestond, komt er alleen in binnen de bewaartermijn (#298).
            if buiten_termijn(velden["opzegdatum"], dag):
                aantallen["overgeslagen"] += 1
                continue
            db.session.add(Lid(lidnummer=nummer, **velden))
            aantallen["nieuw"] += 1
            continue
        velden["uit_bron_op"] = None  # weer in de bron
        anders = [v for v, w in velden.items() if getattr(lid, v) != w]
        if anders:
            for v in anders:
                setattr(lid, v, velden[v])
            aantallen["bijgewerkt"] += 1

    for nummer, lid in bestaand.items():
        if nummer not in gezien and lid.uit_bron_op is None:
            lid.uit_bron_op = dag
            aantallen["uit_bron"] += 1
    wachtlijst.oud_leden_eraf(actor, dag)
    ongeldige = {"lijst": lijst[:MAX_ONGELDIG], "niet_getoond": met_nummer - len(lijst[:MAX_ONGELDIG]),
                 "zonder_lidnummer": zonder_nummer}
    return aantallen, ongeldige


def _run_afsluiten(status, aantallen=None, foutmelding=None):
    """Legt de uitkomst vast in het oudste open verzoek, of in een nieuwe run (ADR-012). Elke afsluiting
    haalt de lidnummers uit eerdere runs: ze blijven alleen tot de volgende import (#381)."""
    db.session.execute(update(Taakrun).where(Taakrun.taak == TAAK, Taakrun.aantallen.has_key(ONGELDIGE_LEDEN))
                       .values(aantallen=Taakrun.aantallen.op("-")(ONGELDIGE_LEDEN)))
    run = db.session.scalar(
        select(Taakrun).where(Taakrun.taak == TAAK, Taakrun.status == "aangevraagd")
        .order_by(Taakrun.id).limit(1).with_for_update()
    ) or Taakrun(taak=TAAK)
    db.session.add(run)
    nu = datetime.now(UTC)
    run.status, run.gestart_op, run.beeindigd_op = status, run.gestart_op or nu, nu
    run.aantallen, run.foutmelding = aantallen or {}, foutmelding


def importeer(records, actor):
    """PUT /api/v1/leden: de volledige lijst uit de bron (ADR-012), met het token als actor.
    Gooit Ongeldig (422), ImportLoopt (409) of Veiligheidsgrens (409); de laatste staat als
    mislukte run in taakrun. Geeft de aantallen."""
    if not isinstance(records, list) or len(records) > MAX_RECORDS:
        raise Ongeldig(f"leden moet een lijst zijn van hooguit {MAX_RECORDS} records.")
    if not db.session.scalar(select(func.pg_try_advisory_xact_lock(IMPORT_SLOT))):
        db.session.rollback()
        raise ImportLoopt("Er loopt al een import.")
    try:
        aantallen, ongeldige = synchroniseer(records, actor)
    except Veiligheidsgrens as fout:
        db.session.rollback()
        _run_afsluiten("mislukt", foutmelding=str(fout))
        db.session.commit()
        raise
    # De lijst gaat alleen naar taakrun; het antwoord aan de container (en zijn log) houdt alleen
    # tellingen.
    _run_afsluiten("geslaagd", aantallen | ({ONGELDIGE_LEDEN: ongeldige} if aantallen["ongeldig"] else {}))
    db.session.commit()
    return aantallen


def import_mislukt(reden):
    """POST /api/v1/leden/import-mislukt: alleen een reden uit de vaste lijst, zodat geen tekst
    van buiten in taakrun komt (BLB-006). Niet in het log (ADR-004 v2.1.0)."""
    if not isinstance(reden, str) or reden not in REDENEN:
        raise Ongeldig(f"reden moet een van {', '.join(REDENEN)} zijn.")
    _run_afsluiten("mislukt", foutmelding=REDENEN[reden])
    db.session.commit()


def import_aangevraagd():
    return db.session.scalar(
        select(Taakrun.id).where(Taakrun.taak == TAAK, Taakrun.status == "aangevraagd").limit(1)
    ) is not None


def import_aanvragen(actor):
    """Een verzoek voor de integratiecontainer (ADR-007). Een open verzoek wordt niet verdubbeld."""
    if import_aangevraagd():
        raise Regelfout("Er staat al een import klaar.")
    run = Taakrun(taak=TAAK, status="aangevraagd", aangevraagd_op=datetime.now(UTC))
    db.session.add(run)
    db.session.flush()
    log.schrijf(actor, "leden.import_aangevraagd", [f"taakrun:{run.id}"])
    db.session.commit()


def laatste_runs(limiet=5):
    return db.session.scalars(
        select(Taakrun).where(Taakrun.taak == TAAK).order_by(Taakrun.id.desc()).limit(limiet)
    ).all()
