"""Bezetting exporteren en importeren als CSV (issue #158, ADR-014 §1, §3 en §4): formaat, rondgang,
elke uitkomst en elke foutsoort, koppelen, bevestigen als alles of niets, de vergrendelingen, de
onthouden koppelingen, de opschoning en de webroutes. De migratie en de rechten staan in
test_bezetting_csv_migratie.py."""

import threading
import time
import traceback
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest
from flask import render_template_string
from sqlalchemy import create_engine, event, select, text
from sqlalchemy.exc import OperationalError

from app.domein import (
    CLI,
    Actor,
    Regelfout,
    bezetting_csv,
    boten,
    indeling,
    log,
    toewijzing,
    vandaag,
    wachtlijst,
)
from app.domein.csvbestand import CsvFout
from app.models import (
    Bezettingsimport,
    Boot,
    Bootsoort,
    Logregel,
    Naamkoppeling,
    Plaats,
    Rek,
    Wachtlijst,
    db,
)
from tests.unit.conftest import API, WEB
from tests.unit.hulp import beheerder_met_wachtwoord, lid, race
from tests.unit.test_indeling_en_toewijzing import acties, boot, plaats, soort
from tests.unit.test_tokens import eigenaar
from tests.unit.test_web_beheer import ingelogd  # noqa: F401  fixture

KOP = "plaats;boot;bootsoort;eigenaar;lidnummer"


@pytest.fixture
def actor(app):
    """De beheerder die uploadt: bezettingsimport.beheerder_id is een echte beheerder."""
    b, _geheim = beheerder_met_wachtwoord("uploader")
    return Actor.van(b)


def bestand(*regels, kop=KOP, bom=True):
    """Een CSV-bestand als bytes, standaard UTF-8 met BOM zoals de export. De kopregel is regel 1."""
    tekst = "\r\n".join([kop, *regels]) + "\r\n"
    return (("﻿" if bom else "") + tekst).encode("utf-8")


def leg(code, naam="Zeemeeuw", lid_id=None, bootsoort="Kajak", soorten=("Kajak",), club=False,
        onbekend=False):
    """Een plaats met een boot erop; zonder lid_id een clubboot op een clubplaats, met onbekend=True
    een boot met een onbekende eigenaar op een gewone plaats. Geeft (plaats, boot)."""
    p = plaats(code, soorten, club or (lid_id is None and not onbekend))
    b = boot(lid_id, bootsoort, naam, onbekend=onbekend)
    toewijzing.toewijzen(p.id, b.id, CLI)
    return p, b


def beoordeling(data, actor, keuzes=None):
    """Uploadt, bewaart eventuele keuzes en geeft de uitkomst per regelnummer."""
    bezetting_csv.uploaden(data, actor)
    if keuzes:
        bezetting_csv.koppelen(keuzes, actor)
    return {u.regel: u for u in bezetting_csv.overzicht()["uitkomsten"]}


def stand():
    """Alles wat een bevestiging mag wijzigen: boten, plaatsen, wachtlijst en bootmutaties."""
    db.session.expire_all()
    return (
        [(b.id, b.naam, b.bootsoort_id, b.lid_id) for b in db.session.scalars(select(Boot).order_by(Boot.id))],
        [(p.id, p.boot_id) for p in db.session.scalars(select(Plaats).order_by(Plaats.id))],
        [w.boot_id for w in db.session.scalars(select(Wachtlijst))],
        len(log.regels(limiet=1000)),
    )


def technisch(actie="bezetting.geimporteerd"):
    return db.session.scalars(select(Logregel).where(Logregel.actie == actie)
                              .order_by(Logregel.id)).all()


def regel_van(u):
    return u.uitkomst, u.melding


def alleen_regelfouten(actie, anders):
    """race() vangt alleen Regelfouten; een andere fout laat de thread stil sterven. Die komt
    hier in anders, zodat de test hem ziet."""
    def omhuld():
        try:
            actie()
        except Regelfout:
            raise
        except Exception as fout:  # noqa: BLE001
            anders.append(repr(fout))

    return omhuld


# Export en sjabloon


def test_export_zonder_bezette_plaatsen_is_bom_en_kopregel(app):
    plaats("A/1/1")
    assert bezetting_csv.export() == b"\xef\xbb\xbf" + KOP.encode() + b"\r\n"


def test_export_een_regel_per_bezette_plaats_in_de_volgorde_van_de_loods(app):
    anna = lid("1001", "Anna de Vries")
    leg("B/1/1", "Reiger", anna.id)  # B is het eerste rek, A het tweede
    leg("A/1/1", "Clubkajak")
    leg("A/2/1", "Fuut", anna.id, "Surfski", ("Surfski",))
    leg("A/1/2", "Wulp", onbekend=True)
    plaats("A/1/3")  # vrij: geen regel
    regels = bezetting_csv.export().decode("utf-8-sig").split("\r\n")[:-1]
    # een clubboot schrijft het woord clubboot, een onbekende eigenaar blijft leeg (#204)
    assert regels == [KOP, "B/1/1;Reiger;Kajak;Anna de Vries;1001", "A/1/1;Clubkajak;Kajak;clubboot;",
                      "A/1/2;Wulp;Kajak;;", "A/2/1;Fuut;Surfski;Anna de Vries;1001"]


def test_lege_export_is_een_sjabloon_met_uitleg_en_voorbeelden_en_importeren_weigert_het(app, actor):
    data = bezetting_csv.export(leeg=True)
    regels = data.decode("utf-8-sig").splitlines()
    assert data.startswith(b"\xef\xbb\xbf") and regels[-1] == KOP
    assert all(r.startswith("#") for r in regels[:-1])
    tekst = "\n".join(regels)
    assert "Kajak, Canadese kano, Surfski, C11, Supboard" in tekst
    assert "# Voorbeeld: A/1/1;Zeemeeuw;Kajak;Anna de Vries;1001" in regels
    assert "# Voorbeeld clubboot: B/1/1;Clubkajak;Kajak;clubboot;" in regels
    assert "Zijn beide leeg, dan is de eigenaar onbekend" in tekst and "niets tot je bevestigt" in tekst
    assert "Een clubboot heeft beide leeg" not in tekst
    with pytest.raises(Regelfout, match="geen regels"):
        bezetting_csv.uploaden(data, actor)
    assert db.session.scalar(select(Bezettingsimport)) is None


def test_hekje_in_bootnaam_is_geen_commentaar_en_hekje_in_plaats_wel(app, actor, anna):
    """#492: bij omgedraaide kolommen telt na de kopregel alleen de kolom plaats voor commentaar."""
    plaats("A/1/1")
    plaats("A/1/2")
    data = bestand("#Reiger;A/1/1;Kajak;;1001", ";# commentaar;;;", "Fuut;A/1/2;Kajak;;1001",
                   kop="boot;plaats;bootsoort;eigenaar;lidnummer")
    uitkomst = beoordeling(data, actor)
    assert {n: u.uitkomst for n, u in uitkomst.items()} == {2: "nieuwe boot", 4: "nieuwe boot"}
    assert uitkomst[2].tekst["boot"] == "#Reiger"


def test_export_weigert_een_rek_dat_met_hekje_begint(app):
    r = Rek(naam="#oud")
    db.session.add_all([r, Plaats(rek=r, verdieping=1, vak=1, publieke_sleutel="x" * 10,
                                  boot=Boot(naam="Reiger", bootsoort_id=soort("Kajak")))])
    db.session.commit()
    with pytest.raises(Regelfout, match="#oud begint met #"):
        bezetting_csv.export()


def test_export_weigert_een_stuurteken_in_een_naam_en_het_scherm_slaat_het_niet_op(app):
    _p, b = leg("A/1/1")
    eigenaar("UPDATE boot SET naam = :n WHERE id = :i", n="Zee\nmeeuw", i=b.id)
    db.session.expire_all()
    with pytest.raises(Regelfout, match="stuurteken"):
        bezetting_csv.export()
    with pytest.raises(Regelfout, match="zonder stuurtekens"):
        boten.boot_aanmaken("Zee\tmeeuw", soort("Kajak"), None, None, CLI)
    with pytest.raises(Regelfout, match="zonder stuurtekens"):
        boten.boot_wijzigen(b.id, "Zee\x07meeuw", soort("Kajak"), None, CLI)
    for naam in ("Zee\u202emeeuw", "Zee\u200fmeeuw", "Zee\u2028meeuw", "Zee\u2029meeuw"):  # #512
        with pytest.raises(Regelfout, match="zonder stuurtekens"):
            boten.boot_aanmaken(naam, soort("Kajak"), None, None, CLI)


# Rondgang


def rondgang_wereld():
    """Een ledenboot, een clubboot, de boot van een oud-lid en een formulecel, op plaatsen die niet
    de standaardwaarden hebben (een clubplaats, een plaats met twee bootsoorten)."""
    anna, oud = lid("1001", "Anna de Vries"), lid("1002", "Oud Lid")
    leg("A/1/1", "Reiger", anna.id, soorten=("Kajak", "Surfski"))
    leg("A/1/2", "=1+1", anna.id)  # een formule: de export zet er een ' voor
    leg("A/1/3", "Clubkajak")
    leg("B/1/1", "Fuut", oud.id)
    leg("A/2/1", "Wulp", onbekend=True)
    eigenaar("UPDATE lid SET opzegdatum = '2020-01-01' WHERE id = :i", i=oud.id)
    plaats("B/1/2")


def test_rondgang_export_ongewijzigd_importeren_geeft_alles_ongewijzigd_en_verandert_niets(app, actor):
    rondgang_wereld()
    data = bezetting_csv.export()
    assert b"'=1+1" in data and b"Oud Lid;1002" in data
    voor = stand()
    uitkomst = beoordeling(data, actor)
    assert {regel_van(u) for u in uitkomst.values()} == {("ongewijzigd", "")}
    assert len(uitkomst) == 5
    assert bezetting_csv.bevestigen(actor) == {
        "regels": 5, "nieuw": 0, "toegewezen": 0, "overschreven": 0, "verplaatst": 0,
        "ongewijzigd": 5, "overgeslagen": 0, "koppelingen": 0}
    assert stand() == voor
    assert db.session.scalar(select(Bezettingsimport)) is None
    assert bezetting_csv.export() == data


# Uploaden en de lopende import


def test_upload_bewaart_de_regels_met_uploader_en_een_verlooptijd_van_twee_uur(app, actor):
    nu = datetime.now(UTC)
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;Anna de Vries;1001", "# commentaar",
                                   "A/1/2;Fuut;Surfski;;"), actor)
    imp = db.session.scalar(select(Bezettingsimport))
    assert imp.beheerder_id == actor.id and imp.keuzes == {}
    assert imp.regels == [
        {"regel": 2, "plaats": "A/1/1", "boot": "Reiger", "bootsoort": "Kajak",
         "eigenaar": "Anna de Vries", "lidnummer": "1001"},
        {"regel": 4, "plaats": "A/1/2", "boot": "Fuut", "bootsoort": "Surfski", "eigenaar": "",
         "lidnummer": ""}]
    assert timedelta(minutes=119) < imp.verloopt_op - nu < timedelta(minutes=121)
    assert bezetting_csv.VERLOOP == timedelta(hours=2)


@pytest.mark.parametrize("data, melding", [
    (bestand("A/1/1;Reiger;Kajak;;;extra"), "Regel 2: 5 kolommen verwacht, 6 gevonden."),
    (bestand("A/1/1;Rei\x07ger;Kajak;;"), "Regel 2: een stuurteken"),
    (bestand("A/1/1;Rei\u202eger;Kajak;;"), "Regel 2: een stuurteken"),  # #512
    (bestand("A/1/1;Reiger;Ka\u2028jak;;"), "Regel 2: een stuurteken"),
    (bestand("A/1/1;Reiger;Kajak;;", kop="plaats;boot;bootsoort;eigenaar"), "kolom ontbreekt: lidnummer"),
    (b"plaats,boot\r\nA,B\r\n", "geen puntkomma"),
], ids=["kolomtelling", "stuurteken", "bidi", "u2028", "kolom-ontbreekt", "scheidingsteken"])
def test_een_fout_in_de_opbouw_van_het_bestand_weigert_alles(app, actor, data, melding):
    with pytest.raises(CsvFout) as fout:
        bezetting_csv.uploaden(data, actor)
    assert melding in " ".join(fout.value.regels)
    assert db.session.scalar(select(Bezettingsimport)) is None


def test_een_bestand_zonder_regels_wordt_geweigerd(app, actor):
    with pytest.raises(Regelfout, match="geen regels"):
        bezetting_csv.uploaden(bestand(), actor)
    assert db.session.scalar(select(Bezettingsimport)) is None


def test_een_tweede_upload_tijdens_een_lopende_import_wordt_geweigerd(app, actor):
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;"), actor)
    with pytest.raises(Regelfout, match="Bevestig of annuleer die eerst"):
        bezetting_csv.uploaden(bestand("A/1/2;Fuut;Kajak;;"), actor)
    assert [r["plaats"] for r in db.session.scalar(select(Bezettingsimport)).regels] == ["A/1/1"]


@pytest.mark.parametrize("data", [bestand("A/1/2;Fuut;Kajak"), bestand()], ids=["opbouwfout", "leeg"])
def test_een_tweede_upload_met_een_fout_noemt_eerst_de_lopende_import(app, actor, data):
    # mutant M6 (#167): zonder de vroege controle zou de fout in het tweede bestand voorgaan
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;"), actor)
    with pytest.raises(Regelfout, match="Bevestig of annuleer die eerst"):
        bezetting_csv.uploaden(data, actor)
    assert len(db.session.scalars(select(Bezettingsimport)).all()) == 1


def test_twee_gelijktijdige_uploads_laten_de_database_een_weigeren(app, actor):
    """De unieke kolom enige, niet alleen de controle in Python: de eerste sessie heeft nog niet
    gecommit, dus de tweede ziet geen lopende import."""
    anders = []
    insert = ("INSERT INTO bezettingsimport (beheerder_id, verloopt_op, regels) VALUES "
              "(:b, now() + interval '2 hours', '[]')")
    upload = alleen_regelfouten(lambda: bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;"), actor), anders)
    fouten = race(app, [insert], {"b": actor.id}, upload)
    assert fouten == ["Er loopt al een bezettingsimport. Bevestig of annuleer die eerst."]
    assert not anders and len(db.session.scalars(select(Bezettingsimport)).all()) == 1


def test_een_verlopen_import_is_weg_voor_upload_overzicht_koppelen_bevestigen_en_annuleren(app, actor):
    def verlopen_upload(code="A/1/1"):
        bezetting_csv.uploaden(bestand(f"{code};Reiger;Kajak;;"), actor)
        eigenaar("UPDATE bezettingsimport SET verloopt_op = now() - interval '1 second'")
        db.session.expire_all()

    verlopen_upload()
    assert bezetting_csv.lopend() is None and bezetting_csv.overzicht() is None
    assert db.session.scalar(select(Bezettingsimport)) is None  # het overzicht ruimde hem op
    for actie in (lambda: bezetting_csv.koppelen({}, actor), lambda: bezetting_csv.bevestigen(actor),
                  lambda: bezetting_csv.annuleren(actor)):
        verlopen_upload()
        with pytest.raises(Regelfout, match="geen bezettingsimport"):
            actie()
    verlopen_upload()
    bezetting_csv.uploaden(bestand("A/1/2;Fuut;Kajak;;"), actor)  # de upload ruimt de oude op
    assert [r["plaats"] for r in db.session.scalar(select(Bezettingsimport)).regels] == ["A/1/2"]


def test_annuleren_haalt_de_import_weg_en_zonder_import_is_het_een_melding(app, actor):
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;"), actor)
    bezetting_csv.annuleren(actor)
    assert db.session.scalar(select(Bezettingsimport)) is None
    with pytest.raises(Regelfout, match="geen bezettingsimport"):
        bezetting_csv.annuleren(actor)


def test_elke_beheerder_kan_de_lopende_import_koppelen_bevestigen_en_annuleren(app, actor):
    """Geen id in de routes: de import is van de hele installatie (ADR-014 §3)."""
    ander = Actor.van(beheerder_met_wachtwoord("collega")[0])
    leg("A/1/1", "Clubkajak")
    bezetting_csv.uploaden(bestand("A/1/1;Clubkajak;Kajak;;"), actor)
    assert bezetting_csv.overzicht()["lopend"].beheerder_id == actor.id
    bezetting_csv.koppelen({"overslaan-2": "1"}, ander)
    bezetting_csv.bevestigen(ander)
    assert technisch()[0].actor_id == ander.id


# Uitkomsten per regel


@pytest.fixture
def anna(app):
    return lid("1001", "Anna de Vries")


def test_uitkomst_ongewijzigd_toewijzen_overschrijven_verplaatsen_en_nieuwe_boot(app, actor, anna):
    leg("A/1/1", "Reiger", anna.id)  # ongewijzigd
    plaats("A/1/2")
    boot(anna.id, "Kajak", "Fuut")  # toewijzen: vrije plaats, boot zonder plaats
    leg("A/1/3", "Meeuw", anna.id)  # overschrijven: Meeuw gaat van de plaats
    boot(anna.id, "Kajak", "Kievit")
    leg("A/1/4", "Spreeuw", anna.id)  # verplaatsen: naar vrije plaats A/1/5
    plaats("A/1/5")
    plaats("A/1/6")  # nieuwe boot
    uitkomst = beoordeling(bestand(
        "A/1/1;Reiger;Kajak;;1001", "A/1/2;Fuut;Kajak;;1001", "A/1/3;Kievit;Kajak;;1001",
        "A/1/5;Spreeuw;Kajak;;1001", "A/1/6;Nieuwkomer;Kajak;;1001"), actor)
    assert [regel_van(uitkomst[n]) for n in range(2, 7)] == [
        ("ongewijzigd", ""), ("toewijzen", ""), ("overschrijven", "Meeuw gaat van de plaats."),
        ("verplaatsen", "Komt van A/1/4."), ("nieuwe boot", "")]


def test_uitkomst_overschrijven_en_verplaatsen_tegelijk_noemt_beide(app, actor, anna):
    leg("A/1/1", "Reiger", anna.id)
    leg("A/1/2", "Fuut", anna.id)
    uitkomst = beoordeling(bestand("A/1/2;Reiger;Kajak;;1001"), actor)
    assert regel_van(uitkomst[2]) == ("overschrijven", "Fuut gaat van de plaats. Komt van A/1/1.")


def test_uitkomst_nieuwe_boot_op_een_bezette_plaats_noemt_de_boot_die_weggaat(app, actor, anna):
    leg("A/1/1", "Reiger", anna.id)
    uitkomst = beoordeling(bestand("A/1/1;Nieuwkomer;Kajak;;1001"), actor)
    assert regel_van(uitkomst[2]) == ("nieuwe boot", "Reiger gaat van de plaats.")


def test_boot_herkennen_zonder_verschil_in_hoofdletters_en_met_dezelfde_eigenaar(app, actor, anna):
    bert = lid("1002", "Bert Jansen")
    plaats("A/1/1")
    plaats("A/1/2")
    b = boot(anna.id, "Kajak", "Zeemeeuw")
    boot(bert.id, "Kajak", "Zeemeeuw")  # dezelfde naam, andere eigenaar: een andere boot
    uitkomst = beoordeling(bestand("A/1/1;zEEMEEUW;Kajak;;1001", "A/1/2;Zeemeeuw;Kajak;;1003"), actor)
    assert uitkomst[2].boot.id == b.id and uitkomst[2].uitkomst == "toewijzen"
    assert uitkomst[3].uitkomst == "te koppelen"  # lidnummer 1003 bestaat niet, geen naam


def test_overgeslagen_regel_telt_niet_mee_en_een_nieuwe_keuze_draait_het_terug(app, actor, anna):
    plaats("A/1/1")
    plaats("A/1/2")
    data = bestand("A/1/1;Reiger;Kajak;;1001", "A/1/1;Fuut;Kajak;;1001")
    assert beoordeling(data, actor)[3].uitkomst == "fout"  # plaats dubbel
    bezetting_csv.koppelen({"overslaan-2": "1"}, actor)
    uitkomst = {u.regel: u for u in bezetting_csv.overzicht()["uitkomsten"]}
    assert (uitkomst[2].uitkomst, uitkomst[3].uitkomst) == ("overgeslagen", "nieuwe boot")
    bezetting_csv.koppelen({}, actor)
    assert bezetting_csv.overzicht()["uitkomsten"][0].uitkomst == "nieuwe boot"


FOUTEN = {
    "plaats-leeg": (";Reiger;Kajak;;", "De plaats ontbreekt."),
    "plaats-onbekend-rek": ("Q/1/1;Reiger;Kajak;;", "Plaats Q/1/1 bestaat niet."),
    "plaats-onbekend-vak": ("A/1/9;Reiger;Kajak;;", "Plaats A/1/9 bestaat niet."),
    "plaats-geen-code": ("A11;Reiger;Kajak;;", "Plaats A11 bestaat niet."),
    "plaats-geen-getal": ("A/x/1;Reiger;Kajak;;", "Plaats A/x/1 bestaat niet."),
    "plaats-drie-cijfers": ("A/001/1;Reiger;Kajak;;", "Plaats A/001/1 bestaat niet."),  # niet als A/1/1 (#508)
    "boot-leeg": ("A/1/1;;Kajak;;", "De naam van de boot ontbreekt of is langer dan 100 tekens."),
    "boot-te-lang": (f"A/1/1;{'x' * 101};Kajak;;", "De naam van de boot ontbreekt of is langer"),
    "bootsoort-leeg": ("A/1/1;Reiger;;;", "De bootsoort ontbreekt."),
    "bootsoort-onbekend": ("A/1/1;Reiger;Zeilboot;;", "De bootsoort Zeilboot bestaat niet of is dubbelzinnig"),
    "eigenaar-te-lang": (f"A/1/1;Reiger;Kajak;{'x' * 101};", "De eigenaar is langer dan 100 tekens."),
    "lidnummer-ongeldig": ("A/1/1;Reiger;Kajak;;<b>x</b>", "Het lidnummer is ongeldig."),
    "lidnummer-te-lang": (f"A/1/1;Reiger;Kajak;;{'1' * 21}", "Het lidnummer is ongeldig."),
    "bootsoort-past-niet": ("A/1/1;Reiger;Surfski;;1001",
                            "Plaats A/1/1 is niet geschikt voor een surfski."),
    "clubboot-past-niet": ("A/1/1;Reiger;Surfski;clubboot;", "Plaats A/1/1 is niet geschikt voor een surfski."),
    "clubboot-met-onbekend-lidnummer": ("C/1/1;Reiger;Kajak;Clubboot;9999", "Een clubboot heeft geen lidnummer."),
    "onbekende-eigenaar-op-clubplaats": ("C/1/1;Reiger;Kajak;;", "Plaats C/1/1 is een clubplaats en alleen voor clubboten."),
    "ledenboot-op-clubplaats": ("C/1/1;Reiger;Kajak;;1001",
                                "Plaats C/1/1 is een clubplaats en alleen voor clubboten."),
    "afwijkende-bootsoort": ("A/1/2;Fuut;Surfski;;1001", "Boot Fuut bestaat al als een kajak. De import wijzigt geen boot."),
    "oud-lid-nieuwe-boot": ("A/1/1;Nieuw;Kajak;;1002", "Oud Lid is oud-lid."),
    "oud-lid-bestaande-boot": ("A/1/1;Fuutje;Kajak;;1002", "Oud Lid is oud-lid."),
    "plaats-dubbel": ("A/1/1;Reiger;Kajak;;1001\r\nA/1/1;Aalscholver;Kajak;;1001",
                      "Plaats A/1/1 staat al op regel 2."),
    "boot-dubbel": ("A/1/1;Reiger;Kajak;;1001\r\nA/1/3;reiger;Kajak;;1001", "Deze boot staat al op regel 2."),
    "boot-niet-eenduidig": ("A/1/1;Tweeling;Kajak;;1001", "Er zijn meer boten met deze naam en eigenaar."),
}


@pytest.mark.parametrize("sleutel", FOUTEN)
def test_elke_foutsoort_geeft_de_uitkomst_fout_met_de_reden_en_blokkeert_bevestigen(app, actor, anna, sleutel):
    oud = lid("1002", "Oud Lid")
    plaats("A/1/1")
    plaats("A/1/2")
    plaats("A/1/3")
    plaats("C/1/1", club=True)
    boot(anna.id, "Kajak", "Fuut")
    boot(anna.id, "Kajak", "Tweeling")
    boot(anna.id, "Kajak", "Tweeling")
    boot(oud.id, "Kajak", "Fuutje")  # de boot van een oud-lid zonder plaats
    # #298: binnen de termijn; sinds #298 weigert alleen de bezettingsimport dit oud-lid (AEG-01)
    eigenaar("UPDATE lid SET opzegdatum = :d WHERE id = :i", d=vandaag() - timedelta(days=1), i=oud.id)
    regels, melding = FOUTEN[sleutel]
    uitkomst = beoordeling(bestand(*regels.split("\r\n")), actor)
    fout = uitkomst[3] if sleutel in ("plaats-dubbel", "boot-dubbel") else uitkomst[2]
    assert fout.uitkomst == "fout" and melding in fout.melding
    voor = stand()
    with pytest.raises(Regelfout, match="regels te koppelen of met een fout"):
        bezetting_csv.bevestigen(actor)
    assert stand() == voor and db.session.scalar(select(Bezettingsimport)) is not None


def test_bootsoort_zonder_verschil_in_hoofdletters_alleen_als_het_er_een_is(app, actor):
    db.session.add_all([Bootsoort(naam="Zee"), Bootsoort(naam="ZEE")])
    db.session.commit()
    plaats("A/1/1", ("Kajak",))
    uitkomst = beoordeling(bestand("A/1/1;Reiger;kajak;;"), actor)
    assert regel_van(uitkomst[2]) == ("nieuwe boot", "")  # Kajak: één soort zonder hoofdletters
    bezetting_csv.annuleren(actor)
    uitkomst = beoordeling(bestand("A/1/1;Reiger;zee;;"), actor)
    assert uitkomst[2].uitkomst == "fout" and "dubbelzinnig" in uitkomst[2].melding
    bezetting_csv.annuleren(actor)
    assert beoordeling(bestand("A/1/1;Reiger;Zee;;"), actor)[2].uitkomst == "fout"  # precies: Zee past niet


# Eigenaar koppelen


def test_koppelen_volgorde_lidnummer_dan_onthouden_koppeling_dan_exacte_naam(app, actor, anna):
    bert = lid("1002", "Bert Jansen")
    for n in range(1, 9):
        plaats(f"A/1/{n}")
    db.session.add(Naamkoppeling(naam="Bertje", lid_id=bert.id))
    db.session.add(Naamkoppeling(naam="De club", clubboot=True))
    db.session.commit()
    uitkomst = beoordeling(bestand(
        "A/1/1;B1;Kajak;Bert Jansen;1001",  # lidnummer gaat voor naam: Anna
        "A/1/2;B2;Kajak;Bert Jansen;",  # exacte naam: Bert
        "A/1/3;B3;Kajak;Bertje;",  # onthouden koppeling: Bert
        "A/1/4;B4;Kajak;Anna de Vries;9999",  # onbekend lidnummer, dan de naam: Anna
        "A/1/5;B5;Kajak;Bertje;1001",  # lidnummer gaat voor een onthouden koppeling
        "A/1/6;B6;Kajak;De club;",  # onthouden koppeling aan de vereniging
        "A/1/7;B7;Kajak;;",  # leeg is een onbekende eigenaar, geen clubboot (#204)
        "A/1/8;B8;Kajak;ClubBoot;",  # het woord clubboot, zonder verschil in hoofdletters
    ), actor)
    assert [(u.lid.id if u.lid else None, u.club, u.onbekend, u.via) for u in
            (uitkomst[n] for n in range(2, 10))] == [
        (anna.id, False, False, "lidnummer"), (bert.id, False, False, "naam"),
        (bert.id, False, False, "koppeling"), (anna.id, False, False, "naam"),
        (anna.id, False, False, "lidnummer"), (None, True, False, "koppeling"),
        (None, False, True, ""), (None, True, False, "")]
    # B6 en B8 zijn clubboten op een gewone plaats: dat mag (#205)
    assert [u.uitkomst for u in (uitkomst[7], uitkomst[8], uitkomst[9])] == ["nieuwe boot"] * 3


def test_leeg_is_een_onbekende_eigenaar_en_het_woord_clubboot_een_clubboot_bij_bevestigen(app, actor):
    """#204: de oude regel "leeg is een clubboot" is weg. De onbekende eigenaar past op een gewone
    plaats en de clubboot hier op een clubplaats; bevestigen maakt de boten met de juiste toestand."""
    plaats("A/1/1")
    plaats("C/1/1", club=True)
    plaats("C/1/2", club=True)
    beoordeling(bestand("A/1/1;Wulp;Kajak;;", "C/1/1;Clubkajak;Kajak;clubboot;", "C/1/2;Tweede;Kajak;CLUBBOOT;"), actor)
    assert bezetting_csv.bevestigen(actor)["nieuw"] == 3
    toestand = {b.naam: (b.lid_id, b.clubboot) for b in db.session.scalars(select(Boot))}
    assert toestand == {"Wulp": (None, False), "Clubkajak": (None, True), "Tweede": (None, True)}
    aangemaakt = [r.gegevens for r in db.session.scalars(
        select(Logregel).where(Logregel.actie == "boot.aangemaakt").order_by(Logregel.id))]
    assert [(g["clubboot"], g["eigenaar_onbekend"]) for g in aangemaakt] == [(False, True), (True, False), (True, False)]


def test_een_onbekende_eigenaar_en_een_clubboot_met_dezelfde_naam_zijn_twee_boten(app, actor):
    leg("A/1/1", "Wulp", onbekend=True)
    plaats("C/1/1", club=True)
    u = beoordeling(bestand("A/1/1;Wulp;Kajak;;", "C/1/1;Wulp;Kajak;clubboot;"), actor)
    assert [(x.uitkomst, x.nieuw) for x in u.values()] == [("ongewijzigd", False), ("nieuwe boot", True)]


def test_clubboot_op_een_gewone_plaats_wordt_geimporteerd_en_op_een_clubplaats_ook(app, actor):
    """#205. Mutant: de oude regel terug in controleer_past valt op de tweede assert."""
    plaats("A/1/1")
    plaats("C/1/1", club=True)
    u = beoordeling(bestand("A/1/1;Reiger;Kajak;clubboot;", "C/1/1;Fuut;Kajak;clubboot;"), actor)
    assert [x.uitkomst for x in u.values()] == ["nieuwe boot", "nieuwe boot"]
    assert bezetting_csv.bevestigen(actor)["nieuw"] == 2
    assert {b.naam: (b.clubboot, b.plaats.code) for b in db.session.scalars(select(Boot))} == {
        "Reiger": (True, "A/1/1"), "Fuut": (True, "C/1/1")}


def test_een_clubboot_met_onbekend_lidnummer_is_een_fout_en_een_naam_clubboot_is_geen_lid(app, actor, anna):
    lid("1002", "Clubboot")  # een lid met deze naam is op naam niet te importeren; het lidnummer wel (#214)
    plaats("A/1/1")
    plaats("C/1/1", club=True)
    u = beoordeling(bestand("C/1/1;Reiger;Kajak;clubboot;9999", "A/1/1;Fuut;Kajak;Clubboot;"), actor)
    assert u[2].uitkomst == "fout" and "geen lidnummer" in u[2].melding
    assert u[3].club and u[3].lid is None and u[3].uitkomst == "nieuwe boot"  # clubboot op een gewone plaats (#205)


def test_een_lid_met_de_naam_clubboot_komt_door_export_en_ongewijzigde_import(app, actor):
    """#214. Mutanten: zonder de uitzondering in _eigenaar wordt de boot clubboot (nieuwe eigenaar, en
    zonder die in _beoordeel_regel een fout); beide moeten falen."""
    leg("A/1/1", "Reiger", lid("1002", "Clubboot").id, soorten=("Kajak",))
    data = bezetting_csv.export()
    assert b"A/1/1;Reiger;Kajak;Clubboot;1002" in data
    u = beoordeling(data, actor)[2]
    assert u.uitkomst == "ongewijzigd" and u.lid.lidnummer == "1002" and not u.club


@pytest.mark.parametrize("eigenaar_naam, lidnummer", [("Onbekend", ""), ("anna de vries", ""),
                                                      (" Anna", ""), ("", "9999"), ("Dubbel Lid", "")],
                         ids=["geen-treffer", "andere-hoofdletters", "deel-van-de-naam", "alleen-onbekend-lidnummer",
                              "twee-treffers"])
def test_zonder_precies_een_treffer_komt_de_regel_in_het_koppelscherm(app, actor, anna, eigenaar_naam, lidnummer):
    lid("2001", "Dubbel Lid")
    lid("2002", "Dubbel Lid")
    plaats("A/1/1")
    u = beoordeling(bestand(f"A/1/1;Reiger;Kajak;{eigenaar_naam};{lidnummer}"), actor)[2]
    assert u.uitkomst == "te koppelen" and not u.lid and not u.club


def test_een_lidnummer_koppelt_ook_een_oud_lid_zodat_de_rondgang_slaagt(app, actor):
    """Zonder lidnummer is een oud-lid met dezelfde naam als een actief lid niet eenduidig."""
    oud = lid("1002", "Anna de Vries")
    lid("1001", "Anna de Vries")
    p = plaats("A/1/1")
    toewijzing.toewijzen(p.id, boot(oud.id, "Kajak", "Fuut").id, CLI)
    eigenaar("UPDATE lid SET opzegdatum = '2020-01-01' WHERE id = :i", i=oud.id)
    assert beoordeling(bestand("A/1/1;Fuut;Kajak;Anna de Vries;1002"), actor)[2].uitkomst == "ongewijzigd"
    bezetting_csv.annuleren(actor)
    assert beoordeling(bestand("A/1/1;Fuut;Kajak;Anna de Vries;"), actor)[2].uitkomst == "te koppelen"


def test_keuze_lid_of_clubboot_koppelt_de_regel_en_overslaan_laat_hem_weg(app, actor, anna):
    plaats("A/1/1")
    plaats("C/1/1", club=True)
    plaats("A/1/2")
    data = bestand("A/1/1;Reiger;Kajak;Onbekend;", "C/1/1;Fuut;Kajak;Onbekend;", "A/1/2;Meeuw;Kajak;Onbekend;")
    uitkomst = beoordeling(data, actor, {"2": str(anna.id), "3": "club", "overslaan-4": "1"})
    assert [(u.uitkomst, u.via) for u in uitkomst.values()] == [
        ("nieuwe boot", "keuze"), ("nieuwe boot", "keuze"), ("overgeslagen", "")]
    assert uitkomst[2].lid.id == anna.id and uitkomst[3].club


def test_koppelen_slaat_de_keuzes_op_en_vervangt_wat_er_stond(app, actor, anna):
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;X;", "A/1/2;Fuut;Kajak;Y;"), actor)
    bezetting_csv.koppelen({"2": str(anna.id), "3": "club"}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"2": str(anna.id), "3": "club"}
    bezetting_csv.koppelen({"2": "", "overslaan-3": "1"}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-3": "1"}


@pytest.mark.parametrize("keuzes", [{"9": "club"}, {"2": "424242"}, {"2": "abc"}, {"2": "club", "3": "club"}],
                         ids=["regel", "lid", "tekst", "tweede-regel"])
def test_koppelen_weigert_een_onbekende_regel_of_lid_en_laat_de_oude_keuzes_staan(app, actor, anna, keuzes):
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;X;"), actor)
    bezetting_csv.koppelen({"overslaan-2": "1"}, actor)
    with pytest.raises(Regelfout, match="keuzes kloppen niet"):
        bezetting_csv.koppelen(keuzes, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-2": "1"}


def test_koppelen_weigert_een_oud_lid_want_die_staat_niet_in_de_keuzelijst(app, actor):
    oud = lid("1002", "Oud Lid")
    # #298: binnen de termijn; sinds #298 weigert alleen de bezettingsimport dit oud-lid (AEG-01)
    eigenaar("UPDATE lid SET opzegdatum = :d WHERE id = :i", d=vandaag() - timedelta(days=1), i=oud.id)
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;X;"), actor)
    with pytest.raises(Regelfout, match="keuzes kloppen niet"):
        bezetting_csv.koppelen({"2": str(oud.id)}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {}


# Bevestigen


def test_bevestigen_voert_elke_uitkomst_uit_met_het_log_van_de_bootmutaties(app, actor, anna):
    wachtend = boot(anna.id, "Kajak", "Fuut")
    wachtlijst.erop_zetten(wachtend.id, None, CLI)
    leg("A/1/1", "Reiger", anna.id)  # ongewijzigd
    plaats("A/1/2")  # toewijzen van Fuut, die van de wachtlijst gaat
    leg("A/1/3", "Meeuw", anna.id)  # overschrijven door Kievit
    kievit = boot(anna.id, "Kajak", "Kievit")
    _p, spreeuw = leg("A/1/4", "Spreeuw", anna.id)  # verplaatsen naar A/1/5
    plaats("A/1/5")
    plaats("A/1/6")  # nieuwe boot
    plaats("A/1/7")  # overgeslagen
    bezetting_csv.uploaden(bestand(
        "A/1/1;Reiger;Kajak;;1001", "A/1/2;Fuut;Kajak;;1001", "A/1/3;Kievit;Kajak;;1001",
        "A/1/5;Spreeuw;Kajak;;1001", "A/1/6;Nieuwkomer;Kajak;Anna de Vries;", "A/1/7;Overslaan;Kajak;;1001"),
        actor)
    bezetting_csv.koppelen({"overslaan-7": "1"}, actor)
    voor = len(acties())

    assert bezetting_csv.bevestigen(actor) == {
        "regels": 6, "nieuw": 1, "toegewezen": 1, "overschreven": 1, "verplaatst": 1,
        "ongewijzigd": 1, "overgeslagen": 1, "koppelingen": 0}
    db.session.expire_all()
    codes = {p.code: p.boot.naam if p.boot else None for r in indeling.rekken() for p in r.plaatsen}
    assert codes == {"A/1/1": "Reiger", "A/1/2": "Fuut", "A/1/3": "Kievit", "A/1/4": None,
                     "A/1/5": "Spreeuw", "A/1/6": "Nieuwkomer", "A/1/7": None}
    assert db.session.get(Boot, wachtend.id).wachtlijst is None
    assert db.session.get(Boot, kievit.id).plaats.code == "A/1/3"
    assert db.session.get(Boot, spreeuw.id).plaats.code == "A/1/5"
    assert db.session.scalar(select(Boot).where(Boot.naam == "Meeuw")) is not None  # blijft bestaan
    # Eerst de nieuwe boot, dan alle vrijgaven (A/1/3 en A/1/4), dan de toewijzingen op plaatsvolgorde.
    assert acties()[voor:] == [
        "boot.aangemaakt", "plaats.vrijgegeven", "plaats.vrijgegeven", "plaats.toegewezen",
        "wachtlijst.verwijderd", "plaats.toegewezen", "plaats.toegewezen", "plaats.toegewezen",
        "bezetting.geimporteerd"]
    assert db.session.scalar(select(Bezettingsimport)) is None


def test_bevestigen_logt_in_het_technische_log_alleen_aantallen_zonder_namen_uit_het_bestand(app, actor, anna):
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Geheimeboot;Kajak;Anna de Vries;1001"), actor)
    bezetting_csv.bevestigen(actor)
    [regel] = technisch()
    assert regel.verwijzingen == [] and regel.actor_id == actor.id
    assert regel.gegevens == {"regels": 1, "nieuw": 1, "toegewezen": 0, "overschreven": 0,
                              "verplaatst": 0, "ongewijzigd": 0, "overgeslagen": 0, "koppelingen": 0}
    assert "Geheimeboot" not in str(regel.gegevens) and "Anna" not in str(regel.gegevens)
    assert "bezetting.geimporteerd" in log.TECHNISCH and "bezetting.geimporteerd" not in log.BOOTMUTATIES
    assert [r.actie for r in log.regels(technisch=True, limiet=100) if r.actie.startswith("bezetting")] == [
        "bezetting.geimporteerd"]


def test_bevestigen_ruilt_twee_boten_van_plaats_in_een_transactie(app, actor, anna):
    """Eerst alle vrijgaven, dan alle toewijzingen, na een flush: de plaats van een boot is uniek."""
    _p1, een = leg("A/1/1", "Reiger", anna.id)
    _p2, twee = leg("A/1/2", "Fuut", anna.id)
    bezetting_csv.uploaden(bestand("A/1/1;Fuut;Kajak;;1001", "A/1/2;Reiger;Kajak;;1001"), actor)
    bezetting_csv.bevestigen(actor)
    db.session.expire_all()
    assert (db.session.get(Boot, een.id).plaats.code, db.session.get(Boot, twee.id).plaats.code) == (
        "A/1/2", "A/1/1")


def test_bevestigen_weigert_zolang_een_regel_te_koppelen_is_en_laat_alles_staan(app, actor, anna):
    plaats("A/1/1")
    plaats("A/1/2")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001", "A/1/2;Fuut;Kajak;Onbekend;"), actor)
    voor = stand()
    with pytest.raises(Regelfout, match="regels te koppelen of met een fout"):
        bezetting_csv.bevestigen(actor)
    assert stand() == voor and db.session.scalar(select(Bezettingsimport)) is not None
    assert not technisch() and not bezetting_csv.overzicht()["kan_bevestigen"]


def test_bevestigen_controleert_elke_regel_opnieuw_als_de_stand_na_de_upload_veranderde(app, actor, anna):
    p = plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    indeling.plaats_wijzigen(p.id, [soort("Surfski")], False, CLI)  # Kajak past niet meer
    voor = stand()
    with pytest.raises(Regelfout, match="regels te koppelen of met een fout"):
        bezetting_csv.bevestigen(actor)
    assert stand() == voor and not technisch()


def test_een_fout_bij_het_toewijzen_draait_alles_terug_ook_de_nieuwe_boten(app, actor, anna):
    plaats("A/1/1")
    plaats("A/1/2")
    bezetting_csv.uploaden(bestand("A/1/1;Eerste;Kajak;;1001", "A/1/2;Tweede;Kajak;;1001"), actor)
    voor = stand()
    echt = toewijzing._toewijzen
    aantal = []

    def faalt_bij_de_tweede(p, b, actor):
        aantal.append(b.naam)
        if len(aantal) == 2:
            raise RuntimeError("storing")
        return echt(p, b, actor)

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(toewijzing, "_toewijzen", faalt_bij_de_tweede)
        with pytest.raises(RuntimeError):
            bezetting_csv.bevestigen(actor)
    assert aantal == ["Eerste", "Tweede"]
    assert stand() == voor and db.session.scalar(select(Bezettingsimport)) is not None


def test_bevestigen_geeft_een_melding_zonder_bestandsinhoud_als_het_toewijzen_toch_weigert(app, actor, anna):
    """De controle is net gedaan; weigert de kern toch, dan bevat de melding geen naam uit het bestand."""
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Geheimeboot;Kajak;;1001"), actor)

    def weigert(p, b, actor):
        raise Regelfout(f"Boot {b.naam} kan niet.")

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(toewijzing, "_toewijzen", weigert)
        with pytest.raises(Regelfout) as fout:
            bezetting_csv.bevestigen(actor)
    assert "Geheimeboot" not in str(fout.value) and "niet uitgevoerd" in str(fout.value)
    assert db.session.scalar(select(Boot).where(Boot.naam == "Geheimeboot")) is None


def test_bevestigen_onthoudt_de_gekozen_koppeling_en_een_tweede_import_gebruikt_haar(app, actor, anna):
    plaats("A/1/1")
    plaats("A/1/2")
    plaats("C/1/1", club=True)
    beoordeling(bestand("A/1/1;Reiger;Kajak;Anna Vries;", "C/1/1;Clubkajak;Kajak;Clubkajakker;",
                        "A/1/2;Fuut;Kajak;Overslaan Man;"), actor,
                {"2": str(anna.id), "3": "club", "overslaan-4": "1"})
    assert bezetting_csv.bevestigen(actor)["koppelingen"] == 2
    ks = {k.naam: (k.lid_id, k.clubboot) for k in bezetting_csv.koppelingen()}
    assert ks == {"Anna Vries": (anna.id, False), "Clubkajakker": (None, True)}  # overslaan niet
    plaats("A/1/3")
    uitkomst = beoordeling(bestand("A/1/3;Meeuw;Kajak;Anna Vries;"), actor)
    assert (uitkomst[2].uitkomst, uitkomst[2].via, uitkomst[2].lid.id) == ("nieuwe boot", "koppeling", anna.id)


def test_een_gekozen_koppeling_vervangt_een_oudere_voor_dezelfde_naam_en_gebruik_vernieuwt_de_datum(app, actor, anna):
    bert = lid("1002", "Bert Jansen")
    plaats("A/1/1")
    plaats("A/1/2")
    db.session.add(Naamkoppeling(naam="Bertje", lid_id=bert.id, gebruikt_op=datetime(2020, 1, 1, tzinfo=UTC)))
    db.session.add(Naamkoppeling(naam="Annie", lid_id=anna.id, gebruikt_op=datetime(2020, 1, 1, tzinfo=UTC)))
    db.session.commit()
    beoordeling(bestand("A/1/1;Reiger;Kajak;Bertje;", "A/1/2;Fuut;Kajak;Annie;"), actor, {"2": str(anna.id)})
    assert bezetting_csv.bevestigen(actor)["koppelingen"] == 1
    db.session.expire_all()
    k = {k.naam: k for k in db.session.scalars(select(Naamkoppeling))}
    assert k["Bertje"].lid_id == anna.id  # de nieuwe keuze vervangt de oude
    assert all(k[n].gebruikt_op.year >= 2026 for n in ("Bertje", "Annie"))  # ook het gebruik telt


def test_koppeling_verwijderen_logt_een_verwijzing_zonder_naam_en_onbekend_is_een_melding(app, actor, anna):
    db.session.add_all([Naamkoppeling(naam="Annie", lid_id=anna.id), Naamkoppeling(naam="Club", clubboot=True)])
    db.session.commit()
    ids = {k.naam: k.id for k in bezetting_csv.koppelingen()}
    bezetting_csv.koppeling_verwijderen(ids["Annie"], actor)
    bezetting_csv.koppeling_verwijderen(ids["Club"], actor)
    regels = technisch("naamkoppeling.verwijderd")
    assert [(r.verwijzingen, r.gegevens, r.actor_id) for r in regels] == [
        ([f"lid:{anna.id}"], {}, actor.id), (["clubboot"], {}, actor.id)]
    assert "naamkoppeling.verwijderd" in log.TECHNISCH and not bezetting_csv.koppelingen()
    with pytest.raises(Regelfout, match="bestaat niet"):
        bezetting_csv.koppeling_verwijderen(ids["Annie"], actor)


def test_het_technische_log_van_een_mislukte_bevestiging_bevat_geen_bestandsinhoud(app, actor, anna, caplog):
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Geheimeboot;Kajak;Geheimlid;"), actor)
    with pytest.raises(Regelfout):
        bezetting_csv.bevestigen(actor)
    assert not technisch() and "Geheim" not in caplog.text


def test_een_oud_lid_bij_het_aanmaken_van_de_boot_geeft_een_melding_zonder_naam(app, actor, anna):
    """Het lid wordt oud-lid na de beoordeling: de melding van de kern noemt het lid, de melding die
    in de cookie komt niet (#167)."""
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    echt = boten._boot_aanmaken

    def lid_wordt_oud(*args, **kwargs):
        eigenaar("UPDATE lid SET opzegdatum = '2020-01-01' WHERE id = :i", i=anna.id)
        db.session.expire_all()
        return echt(*args, **kwargs)

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(boten, "_boot_aanmaken", lid_wordt_oud)
        with pytest.raises(Regelfout) as fout:
            bezetting_csv.bevestigen(actor)
    assert str(fout.value) == bezetting_csv.NIET_UITGEVOERD and "Anna" not in str(fout.value)
    assert db.session.scalar(select(Boot).where(Boot.naam == "Reiger")) is None
    assert db.session.scalar(select(Bezettingsimport)) is not None


def test_een_onverwachte_databasefout_bij_het_uploaden_bevat_geen_bestandsinhoud(app, actor):
    """Een lege uploader schendt NOT NULL; de DETAIL van de database noemt dan de hele rij met de
    regels uit het bestand. Die komt niet in de fout en niet in de traceback die naar stdout gaat (#167)."""
    data = bestand("A/1/1;Geheimeboot;Kajak;;")  # niet in de aanroep: de traceback toont de regel van de test
    with pytest.raises(RuntimeError) as fout:
        bezetting_csv.uploaden(data, SimpleNamespace(id=None))
    tekst = "".join(traceback.format_exception(fout.value))
    assert "Onverwachte databasefout bij het uploaden" in tekst and "Geheimeboot" not in tekst
    assert db.session.scalar(select(Bezettingsimport)) is None


@pytest.mark.parametrize(("soort_naam", "teken"), [("danger", "!"), ("warning", "!"), ("info", "i"), ("success", "i")])
def test_een_melding_heeft_het_teken_van_haar_soort(app, soort_naam, teken):
    with app.test_request_context():
        html = render_template_string('{% from "_melding.html" import meldingblok %}'
                                      '{% call meldingblok(soort) %}x{% endcall %}', soort=soort_naam)
    assert f'aria-hidden="true">{teken}</span>' in html


# Vergrendelen en races


def bevestig_in_thread(app, actor, anders):
    actie = alleen_regelfouten(lambda: bezetting_csv.bevestigen(actor), anders)

    def doe():
        with app.app_context():
            try:
                actie()
            except Regelfout:
                pass

    return threading.Thread(target=doe)


def wacht_tot_geblokkeerd(verbinding, draad, houder, seconden=10):
    """Wacht tot een databasesessie op het slot van houder (een pid) wacht, niet een vaste tijd:
    bevestigen heeft dan de eerdere sloten al, want het neemt ze een voor een. Alleen sessies die
    op houder wachten tellen, niet sloten van een andere suite op dezelfde server."""
    einde = time.monotonic() + seconden
    while time.monotonic() < einde and draad.is_alive():
        sql = "SELECT count(*) FROM pg_locks WHERE NOT granted AND :houder = ANY(pg_blocking_pids(pid))"
        if verbinding.execute(text(sql), {"houder": houder}).scalar():
            return True
        draad.join(timeout=0.05)
    return False


def wacht_op_slot(app, actor, vergrendel_sql, probe_sql, params):
    """De eerste verbinding houdt een slot (vergrendel_sql). bevestigen moet daarop wachten en
    houdt dan de eerdere sloten al vast: de probe (FOR UPDATE NOWAIT) mag die niet kunnen nemen."""
    anders, engine = [], create_engine(WEB)
    with engine.connect() as eerste, engine.connect() as probe:
        eerste.execute(text(vergrendel_sql), params)
        houder = eerste.execute(text("SELECT pg_backend_pid()")).scalar()
        draad = bevestig_in_thread(app, actor, anders)
        draad.start()
        assert wacht_tot_geblokkeerd(probe, draad, houder), "bevestigen wacht niet op het slot"
        with pytest.raises(OperationalError, match="could not obtain lock"):
            probe.execute(text(probe_sql), params)
        eerste.commit()
        draad.join(timeout=10)
    engine.dispose()
    assert not draad.is_alive() and not anders
    db.session.expire_all()


def test_bevestigen_vergrendelt_eerst_de_boten_en_dan_de_plaatsen(app, actor, anna):
    """Een andere sessie houdt de plaats vast; bevestigen heeft dan de boot al vast, zoals toewijzen
    (boot, dan plaats). Zonder slot of met de plaats eerst kan de probe de boot wel nemen."""
    _p, b = leg("A/1/1", "Reiger", anna.id)
    q = plaats("A/1/2")
    bezetting_csv.uploaden(bestand("A/1/2;Reiger;Kajak;;1001"), actor)  # verplaatsen
    wacht_op_slot(app, actor, "SELECT id FROM plaats WHERE id = :q FOR UPDATE",
                  "SELECT id FROM boot WHERE id = :b FOR UPDATE NOWAIT", {"q": q.id, "b": b.id})
    assert db.session.get(Plaats, q.id).boot_id == b.id


def test_bevestigen_vergrendelt_de_boten_oplopend_op_id(app, actor, anna):
    plaats("A/1/1")
    plaats("A/1/2")
    laag = boot(anna.id, "Kajak", "Laag")
    hoog = boot(anna.id, "Kajak", "Hoog")
    assert laag.id < hoog.id
    bezetting_csv.uploaden(bestand("A/1/1;Hoog;Kajak;;1001", "A/1/2;Laag;Kajak;;1001"), actor)
    wacht_op_slot(app, actor, "SELECT id FROM boot WHERE id = :hoog FOR UPDATE",
                  "SELECT id FROM boot WHERE id = :laag FOR UPDATE NOWAIT",
                  {"hoog": hoog.id, "laag": laag.id})


def test_bevestigen_vergrendelt_de_plaatsen_oplopend_op_id(app, actor, anna):
    laag, hoog = plaats("A/1/1"), plaats("A/1/2")
    assert laag.id < hoog.id
    bezetting_csv.uploaden(bestand("A/1/2;Eerste;Kajak;;1001", "A/1/1;Tweede;Kajak;;1001"), actor)
    wacht_op_slot(app, actor, "SELECT id FROM plaats WHERE id = :hoog FOR UPDATE",
                  "SELECT id FROM plaats WHERE id = :laag FOR UPDATE NOWAIT",
                  {"hoog": hoog.id, "laag": laag.id})


@pytest.mark.parametrize("tabel", ["boot", "plaats"])
def test_vergrendel_houdt_zowel_de_boten_als_de_plaatsen_vast(app, anna, tabel):
    """_vergrendel direct: toewijzen vergrendelt de plaatsen later ook, dus alleen zo valt een
    ontbrekend slot op boten of op plaatsen op. Een tweede sessie kan de rij niet nemen."""
    p = plaats("A/1/1")
    b = boot(anna.id, "Kajak", "Reiger")
    rij = {"boot": b.id, "plaats": p.id}[tabel]
    engine = create_engine(WEB)
    try:
        with engine.connect() as probe:
            bezetting_csv._vergrendel({b.id}, {p.id})
            with pytest.raises(OperationalError, match="could not obtain lock"):
                probe.execute(text(f"SELECT id FROM {tabel} WHERE id = :id FOR UPDATE NOWAIT"), {"id": rij})
    finally:
        db.session.rollback()
        engine.dispose()


def test_twee_beheerders_bevestigen_niet_tegelijk_de_tweede_wacht_op_de_lopende_import(app, actor, anna):
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    anders = []
    fouten = race(app, ["SELECT id FROM bezettingsimport FOR UPDATE",
                        "DELETE FROM bezettingsimport"], {},
                  alleen_regelfouten(lambda: bezetting_csv.bevestigen(actor), anders))
    assert fouten == ["Er loopt geen bezettingsimport, of die is verlopen. Upload het bestand opnieuw."]
    assert not anders and not technisch()


@pytest.mark.parametrize("wat", ["koppelen", "annuleren"])
def test_koppelen_en_annuleren_wachten_op_een_lopende_bevestiging(app, actor, anna, wat):
    """De eerste sessie bevestigt (verwijdert de import); de tweede ziet daarna geen import."""
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    actie = {"koppelen": lambda: bezetting_csv.koppelen({"overslaan-2": "1"}, actor),
             "annuleren": lambda: bezetting_csv.annuleren(actor)}[wat]
    fouten = race(app, ["SELECT id FROM bezettingsimport FOR UPDATE",
                        "DELETE FROM bezettingsimport"], {}, actie)
    assert fouten == ["Er loopt geen bezettingsimport, of die is verlopen. Upload het bestand opnieuw."]


def test_een_boot_of_plaats_die_intussen_verandert_wordt_na_het_vergrendelen_opnieuw_beoordeeld(app, actor, anna):
    """Tussen de eerste beoordeling en het slot legt een andere beheerder een boot op de plaats.
    De regel is dan een overschrijving van een boot die we niet vergrendelden: niets gebeurt."""
    p = plaats("A/1/1")
    gast = boot(anna.id, "Kajak", "Gast")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    anders = []
    fouten = race(app, ["SELECT id FROM plaats WHERE id = :p FOR UPDATE",
                        "UPDATE plaats SET boot_id = :g WHERE id = :p"], {"p": p.id, "g": gast.id},
                  alleen_regelfouten(lambda: bezetting_csv.bevestigen(actor), anders))
    assert fouten == [
        "Er is intussen iets veranderd aan de boten, plaatsen of leden. Probeer het opnieuw."]
    assert not anders
    db.session.expire_all()
    assert db.session.get(Plaats, p.id).boot_id == gast.id
    assert db.session.scalar(select(Boot).where(Boot.naam == "Reiger")) is None
    assert db.session.scalar(select(Bezettingsimport)) is not None


def test_bevestigen_en_ledenimport_die_het_lid_oud_lid_maakt_tegelijk(app, actor, anna):
    """#495: de ledenimport (eerste sessie, FOR UPDATE op de leden, zoals leden.importeer) maakt het
    lid oud-lid; bevestigen wacht op het slot op het lid, leest het lid opnieuw en weigert. Zonder
    slot wacht bevestigen niet (race() faalt); zonder populate_existing wijst de toewijzing naar
    een lid dat nog lid lijkt. Een bestaande boot: een nieuwe boot neemt zelf al een FK-slot op het
    lid, en dat verbergt het ontbrekende slot."""
    p = plaats("A/1/1")
    boot(anna.id, "Kajak", "Reiger")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    anders = []
    fouten = race(app, ["SELECT id FROM lid FOR UPDATE",
                        "UPDATE lid SET opzegdatum = current_date - 1 WHERE id = :l"],
                  {"l": anna.id}, url=API,
                  actie=alleen_regelfouten(lambda: bezetting_csv.bevestigen(actor), anders))
    assert len(fouten) == 1 and "regels te koppelen of met een fout" in fouten[0] and not anders
    assert db.session.get(Plaats, p.id).boot_id is None
    assert db.session.scalar(select(Bezettingsimport)) is not None


def test_leden_vergrendelen_houdt_het_lid_vast(app, anna):
    """_leden_vergrendelen direct: een tweede sessie kan de rij van het lid niet FOR UPDATE nemen."""
    engine = create_engine(WEB)
    try:
        with engine.connect() as probe:
            bezetting_csv._leden_vergrendelen({anna.id})
            with pytest.raises(OperationalError, match="could not obtain lock"):
                probe.execute(text("SELECT id FROM lid WHERE id = :id FOR UPDATE NOWAIT"),
                              {"id": anna.id})
    finally:
        db.session.rollback()
        engine.dispose()


def test_bevestigen_vergrendelt_de_leden_oplopend_voor_de_nieuwe_boten(app, actor, anna):
    """#503: de FK van een nieuwe boot neemt een slot op zijn lid in de volgorde van het bestand.
    Bevestigen vergrendelt de leden daarom eerst, oplopend op id, zoals de ledenimport."""
    bert = lid("1002", "Bert Jansen")
    assert anna.id < bert.id
    plaats("A/1/1")
    plaats("A/1/2")
    bezetting_csv.uploaden(bestand("A/1/1;Hoog;Kajak;;1002", "A/1/2;Laag;Kajak;;1001"), actor)
    sql = []

    def bewaar(_conn, _cursor, statement, *_):
        sql.append(statement)

    event.listen(db.engine, "before_cursor_execute", bewaar)
    try:
        assert bezetting_csv.bevestigen(actor)["nieuw"] == 2
    finally:
        event.remove(db.engine, "before_cursor_execute", bewaar)
    slot = next(i for i, s in enumerate(sql) if "FROM lid" in s and "FOR KEY SHARE" in s)
    assert "ORDER BY lid.id" in sql[slot]
    assert slot < next(i for i, s in enumerate(sql) if s.startswith("INSERT INTO boot"))


def test_bevestigen_vergrendelt_ook_het_lid_van_een_ongewijzigde_regel(app, actor, anna):
    """#503: ook een ongewijzigde regel kan een gekozen naamkoppeling onthouden, en die neemt via
    de FK een slot op het lid. Dat lid hoort dus bij de vooraf vergrendelde leden."""
    leg("A/1/1", "Reiger", anna.id)
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    uitkomsten = bezetting_csv.overzicht()["uitkomsten"]
    assert [u.uitkomst for u in uitkomsten] == ["ongewijzigd"]
    assert bezetting_csv._betrokken(uitkomsten) == (set(), set(), {anna.id})


def test_een_plaats_die_intussen_clubplaats_wordt_geeft_de_algemene_melding_van_de_tweede_controle(app, actor, anna):
    p = plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;;1001"), actor)
    fouten = race(app, ["SELECT id FROM plaats WHERE id = :p FOR UPDATE",
                        "UPDATE plaats SET is_clubplaats = true WHERE id = :p"], {"p": p.id},
                  lambda: bezetting_csv.bevestigen(actor))
    assert len(fouten) == 1 and "regels te koppelen of met een fout" in fouten[0]
    assert db.session.scalar(select(Boot).where(Boot.naam == "Reiger")) is None


# Bootsoort kiezen (#202)


def soortkeuze(nr, naam):
    return {f"soort-{nr}": str(soort(naam))}


def test_een_gekozen_soort_geeft_de_uitkomst_die_de_regel_met_die_soort_zou_hebben(app, actor, anna):
    plaats("A/1/1", ("Kajak", "Surfski"))
    plaats("A/1/2")
    leg("A/1/3", "Reiger", anna.id)  # bestaat al als kajak, ligt al hier: ongewijzigd
    leg("A/1/4", "Gast", anna.id)  # de huidige bewoner: overschrijven
    boot(anna.id, "Kajak", "Wulp")  # bestaat, zonder plaats: de bewoner gaat weg
    uitkomst = beoordeling(bestand(
        "A/1/1;Meeuw;Kayak;Anna de Vries;1001",  # nieuwe boot
        "A/1/3;Reiger;Kayak;Anna de Vries;1001",  # ongewijzigd
        "A/1/4;Wulp;Kayak;Anna de Vries;1001",  # overschrijven
    ), actor)
    assert [uitkomst[n].uitkomst for n in (2, 3, 4)] == ["fout"] * 3  # zonder keuze: fout
    assert all(uitkomst[n].soortlijst for n in (2, 3, 4))
    bezetting_csv.annuleren(actor)
    keuzes = {f"soort-{n}": str(soort("Kajak")) for n in (2, 3, 4)}
    uitkomst = beoordeling(bestand(
        "A/1/1;Meeuw;Kayak;Anna de Vries;1001", "A/1/3;Reiger;Kayak;Anna de Vries;1001",
        "A/1/4;Wulp;Kayak;Anna de Vries;1001"), actor, keuzes)
    assert [uitkomst[n].uitkomst for n in (2, 3, 4)] == ["nieuwe boot", "ongewijzigd", "overschrijven"]
    assert uitkomst[2].soort.naam == "Kajak" and uitkomst[2].soortlijst and not uitkomst[2].eigenaar_open


def test_een_gekozen_soort_kan_een_andere_fout_geven_en_een_boot_wijzigt_niet(app, actor, anna):
    plaats("A/1/1", ("Kajak", "Surfski"))
    boot(anna.id, "Surfski", "Fuut")
    uitkomst = beoordeling(bestand("A/1/1;Fuut;Kayak;Anna de Vries;1001"), actor, soortkeuze(2, "Kajak"))
    assert regel_van(uitkomst[2]) == ("fout", "Boot Fuut bestaat al als een surfski. De import wijzigt geen boot.")
    bezetting_csv.koppelen(soortkeuze(2, "Surfski"), actor)
    assert bezetting_csv.overzicht()["uitkomsten"][0].uitkomst == "toewijzen"  # met zijn eigen soort komt de bestaande boot op de plaats


def test_een_gekozen_soort_wordt_bij_bevestigen_de_soort_van_de_nieuwe_boot(app, actor, anna):
    plaats("A/1/1", ("Kajak", "Surfski"))
    beoordeling(bestand("A/1/1;Meeuw;Kayak;Anna de Vries;1001"), actor, soortkeuze(2, "Surfski"))
    bezetting_csv.bevestigen(actor)
    b = db.session.scalar(select(Boot).where(Boot.naam == "Meeuw"))
    assert b.bootsoort.naam == "Surfski" and b.lid_id == anna.id
    assert db.session.scalar(select(Plaats).where(Plaats.boot_id == b.id)) is not None


@pytest.mark.parametrize("keuzes", [
    {"soort-2": "424242"},  # bestaat niet
    {"soort-2": "abc"},
    {"soort-2": "club"},  # een eigenaarwaarde is geen soort
    {"soort-9": "1"},  # onbekende regel
    {"soort-2": "overslaan"},  # overslaan is geen soort meer maar een vakje (#295)
    {"soort-3": "1"},  # regel 3 heeft een onbekende plaats: alleen overslaan
], ids=["onbekend-id", "geen-getal", "club", "onbekende-regel", "oude-overslaanwaarde", "onbekende-plaats"])
def test_koppelen_weigert_een_ongeldige_soort_en_laat_de_oude_keuzes_staan(app, actor, keuzes):
    plaats("A/1/1")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kayak;;", "Z/9/9;Meeuw;Kajak;;"), actor)
    bezetting_csv.koppelen({"overslaan-2": "1"}, actor)
    with pytest.raises(Regelfout, match="keuzes kloppen niet"):
        bezetting_csv.koppelen(keuzes, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-2": "1"}


def test_koppelen_weigert_een_soort_die_de_plaats_niet_toelaat(app, actor):
    plaats("A/1/1", ("Kajak",))
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kayak;;"), actor)
    with pytest.raises(Regelfout, match="keuzes kloppen niet"):
        bezetting_csv.koppelen(soortkeuze(2, "Surfski"), actor)
    bezetting_csv.koppelen(soortkeuze(2, "Kajak"), actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"soort-2": str(soort("Kajak"))}


def test_koppelen_bewaart_het_vakje_overslaan_en_wist_een_lege_keuze(app, actor):
    plaats("A/1/1")
    plaats("A/1/2")
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kayak;;", "Z/9/9;Meeuw;Kajak;;"), actor)
    bezetting_csv.koppelen({"soort-2": str(soort("Kajak")), "overslaan-3": "on"}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"soort-2": str(soort("Kajak")),
                                                                  "overslaan-3": "1"}
    bezetting_csv.koppelen({"soort-2": "", "overslaan-3": "on"}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-3": "1"}
    bezetting_csv.koppelen({"soort-2": "", "overslaan-3": ""}, actor)  # een uitgevinkt vakje wordt niet bewaard
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {}
    u = {u.regel: u for u in bezetting_csv.overzicht()["uitkomsten"]}
    assert u[3].uitkomst == "fout"


@pytest.mark.parametrize("sleutel", ["overslaan-9", "overslaan-x", "overslaan-"], ids=["onbekende-regel", "tekst", "leeg"])
def test_koppelen_weigert_een_vakje_overslaan_zonder_regel(app, actor, sleutel):
    bezetting_csv.uploaden(bestand("A/1/1;Reiger;Kajak;X;"), actor)
    with pytest.raises(Regelfout, match="keuzes kloppen niet"):
        bezetting_csv.koppelen({sleutel: "1"}, actor)


def test_een_verdwenen_soort_geeft_een_fout_en_bevestigen_weigert(app, actor, anna):
    p = plaats("A/1/1", ("Kajak", "Surfski"))
    beoordeling(bestand("A/1/1;Meeuw;Kayak;Anna de Vries;1001"), actor, soortkeuze(2, "Surfski"))
    indeling.plaats_wijzigen(p.id, [soort("Kajak")], False, CLI)  # Surfski past niet meer
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert regel_van(u) == ("fout", "De gekozen bootsoort bestaat niet meer of past niet op de plaats. Kies opnieuw.")
    assert u.soortlijst
    voor = stand()
    with pytest.raises(Regelfout, match="regels te koppelen of met een fout"):
        bezetting_csv.bevestigen(actor)
    assert stand() == voor


def test_een_regel_met_een_onbekende_soort_en_een_onbekende_eigenaar_vraagt_twee_keuzes(app, actor, anna):
    plaats("A/1/1")
    u = beoordeling(bestand("A/1/1;Reiger;Kayak;S. de Vrees;"), actor)[2]
    assert u.uitkomst == "fout" and u.soortlijst and u.eigenaar_open
    assert u.melding == ("De bootsoort Kayak bestaat niet of is dubbelzinnig, kies hem in de lijst. "
                         "Geen lid gevonden, of meer dan één. Kies een lid of de vereniging.")
    bezetting_csv.koppelen(soortkeuze(2, "Kajak"), actor)  # alleen de soort: de eigenaar blokkeert nog
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert u.uitkomst == "te koppelen" and u.soortlijst and u.eigenaar_open
    bezetting_csv.koppelen({**soortkeuze(2, "Kajak"), "2": str(anna.id)}, actor)
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert u.uitkomst == "nieuwe boot" and u.lid == anna and u.via == "keuze"


def test_de_eigenaar_en_de_soort_blijven_bewaard_als_de_regel_wordt_overgeslagen(app, actor, anna):
    """Toets Design System (a): een overgeslagen regel toont alleen het vakje; de eerder gekozen
    soort en eigenaar komen terug als de beheerder het vakje uitvinkt."""
    plaats("A/1/1")
    beoordeling(bestand("A/1/1;Reiger;Kayak;S. de Vrees;"), actor, {**soortkeuze(2, "Kajak"), "2": str(anna.id)})
    bezetting_csv.koppelen({**soortkeuze(2, "Kajak"), "2": str(anna.id), "overslaan-2": "on"}, actor)  # alle velden op het scherm
    bezetting_csv.koppelen({"overslaan-2": "on"}, actor)  # nu staat alleen het vakje op het scherm
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {
        "overslaan-2": "1", "2": str(anna.id), **soortkeuze(2, "Kajak")}
    assert bezetting_csv.overzicht()["uitkomsten"][0].uitkomst == "overgeslagen"
    bezetting_csv.koppelen({}, actor)  # uitgevinkt: het scherm toonde de velden niet, de keuzes blijven
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert (u.uitkomst, u.lid, u.via) == ("nieuwe boot", anna, "keuze") and u.soortlijst
    bezetting_csv.koppelen({"overslaan-2": "on", "2": "club"}, actor)  # gepost (oud tabblad) gaat voor bewaard
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-2": "1", "2": "club"}


def test_een_bewaarde_eigenaar_die_oud_lid_is_geworden_blijft_niet_kiesbaar(app, actor, anna):
    plaats("A/1/1")
    beoordeling(bestand("A/1/1;Reiger;Kayak;S. de Vrees;"), actor, {"overslaan-2": "on", "2": str(anna.id)})
    eigenaar("UPDATE lid SET opzegdatum = '2020-01-01' WHERE id = :i", i=anna.id)
    bezetting_csv.koppelen({"overslaan-2": "on"}, actor)
    assert db.session.scalar(select(Bezettingsimport)).keuzes == {"overslaan-2": "1"}  # het oud-lid vervalt
    bezetting_csv.koppelen({}, actor)
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert u.uitkomst == "fout" and u.lid is None


def test_een_regel_met_een_onbekende_soort_en_een_leeg_eigenaar_vraagt_een_keuze(app, actor, anna):
    plaats("A/1/1")
    u = beoordeling(bestand("A/1/1;Reiger;Kayak;;"), actor)[2]  # leeg is eigenaar onbekend (#204)
    assert u.soortlijst and not u.eigenaar_open and u.onbekend
    assert u.melding == "De bootsoort Kayak bestaat niet of is dubbelzinnig, kies hem in de lijst."
    bezetting_csv.annuleren(actor)
    u = beoordeling(bestand("A/1/1;Reiger;Kayak;;1001"), actor)[2]  # de eigenaar is wel te koppelen
    assert u.soortlijst and not u.eigenaar_open and u.lid.lidnummer == "1001"


def test_een_fout_in_de_plaats_toont_geen_lijst_maar_alleen_het_vakje_overslaan(app, actor):
    plaats("A/1/1")
    uitkomst = beoordeling(bestand("Z/9/9;Reiger;Kayak;;", ";Meeuw;Kajak;;", "A/1/1;;Kajak;;"), actor)
    assert not uitkomst[2].soortlijst and not uitkomst[2].eigenaar_open  # de plaats bestaat niet
    assert not uitkomst[3].soortlijst  # de plaats ontbreekt
    assert not uitkomst[4].soortlijst  # een andere fout


def test_een_overgeslagen_regel_telt_als_overgeslagen_en_een_soort_kiezen_werkt_in_een_keer(app, actor, anna):
    """#218 en #295: het vakje Overslaan laat de regel buiten de import; uitvinken en een soort kiezen
    is één keer opslaan."""
    plaats("A/1/1", ("Kajak", "Surfski"))
    uitkomst = beoordeling(bestand("A/1/1;Reiger;Kayak;Anna de Vries;1001", "Z/9/9;Meeuw;Kajak;;"), actor,
                           {"overslaan-2": "on", "overslaan-3": "on"})
    assert uitkomst[2].uitkomst == "overgeslagen" and uitkomst[3].uitkomst == "overgeslagen"
    bezetting_csv.koppelen({"soort-2": str(soort("Surfski")), "overslaan-3": "on"}, actor)
    u = bezetting_csv.overzicht()["uitkomsten"][0]
    assert (u.uitkomst, u.soort.naam) == ("nieuwe boot", "Surfski")
    bezetting_csv.bevestigen(actor)
    assert db.session.scalar(select(Boot).where(Boot.naam == "Reiger")).bootsoort.naam == "Surfski"
