"""Beheerschermen: indeling, plaatsdetail, boten, leden, gebruikers en de technische status.
Schermen over boten en plaatsen tonen de bootmutaties die erbij horen (BLB-025, BLB-043, ADR-006)."""

import json
from functools import partial

import segno
from flask import abort, current_app, flash, g, redirect, render_template, request, url_for
from markupsafe import Markup

from app.domein import (
    Actor,
    Regelfout,
    beheerders,
    bezetting_csv,
    boten,
    csvbestand,
    indeling,
    instellingen,
    leden,
    lidkeuze,
    log,
    rekindeling_csv,
    status,
    toewijzing,
    vandaag,
    wachtlijst,
    zoekopdracht,
)
from app.domein.csvbestand import CsvFout
from app.web import bp, getal, inloggen_vereist, is_kijker, recent_ingelogd, uitvoeren


def _of_404(functie, *args):
    try:
        return functie(*args)
    except Regelfout:
        abort(404)


# Indeling


def _vakken():
    """De paren (verdieping, vak) uit het raster, waarde "2-3". Een misvormde waarde wordt (0, 0):
    het domein weigert dat met zijn eigen melding."""
    paren = set()
    for waarde in request.form.getlist("vak"):
        try:
            verdieping, vak = (getal(d) for d in waarde.split("-"))
        except ValueError:
            verdieping = vak = 0
        paren.add((verdieping, vak))
    return paren


def _bootsoorten_per_verdieping():
    """{verdieping: id} uit de keuzes bootsoort-<verdieping>. Leeg is geen keuze; tekst die geen
    geldig getal is wordt 0, een id die niet bestaat: het domein weigert dat met zijn melding."""
    keuze = {}
    for verdieping in indeling.VERDIEPINGEN:
        waarde = request.form.get(f"bootsoort-{verdieping}", "")
        if waarde:
            try:
                keuze[verdieping] = getal(waarde)
            except ValueError:
                keuze[verdieping] = 0
    return keuze


def _indeling_scherm(**extra):
    return render_template("indeling.html", rekken=indeling.rekken(), status=indeling.status,
                           bootsoorten=indeling.bootsoorten(),
                           verdiepingen=indeling.VERDIEPINGEN, vakken=indeling.VAKKEN,
                           naam_max=indeling.NAAM_MAX, omschrijving_max=indeling.OMSCHRIJVING_MAX, **extra)


def _import_export_scherm(**extra):
    # Ook de 422 uit een importroute markeert Import/export in het menu (BV-76).
    return render_template("import_export.html", huidig="web.import_export_scherm",
                           csv_max=csvbestand.MAX_BYTES // 1024,
                           lopende_import=bezetting_csv.lopend(),
                           runs=leden.laatste_runs(), **extra)


@bp.get("/import-export")
@inloggen_vereist
def import_export_scherm():
    return _import_export_scherm()


@bp.get("/indeling")
@inloggen_vereist
def indeling_overzicht():
    return _indeling_scherm()


@bp.get("/rekindeling.csv")
@inloggen_vereist
def rekindeling_export():
    leeg = request.args.get("leeg") == "1"
    try:
        inhoud = rekindeling_csv.export(leeg)
    except Regelfout as fout:
        flash(str(fout), "fout")
        return redirect(url_for("web.import_export_scherm"))
    return inhoud, {
        "Content-Type": "text/csv; charset=utf-8",
        "Content-Disposition": f'attachment; filename="rekindeling{"-leeg" if leeg else ""}.csv"',
        "X-Content-Type-Options": "nosniff",
    }


def _csv_data():
    """De inhoud van het geüploade CSV-bestand, of None met een melding (ADR-014 §1)."""
    bestand = request.files.get("bestand")
    if bestand is None or not bestand.filename:
        flash("Kies een CSV-bestand.", "fout")
    elif not bestand.filename.lower().endswith(".csv"):
        flash("Kies een bestand met de extensie .csv.", "fout")
    else:
        # Eén byte meer dan de grens: de import weigert dan, zonder verder te lezen.
        return bestand.stream.read(csvbestand.MAX_BYTES + 1)
    return None


@bp.post("/rekindeling/import")
@inloggen_vereist
@recent_ingelogd
def rekindeling_importeren():
    data = _csv_data()
    if data is not None:
        try:
            n = rekindeling_csv.importeren(data, Actor.van(g.beheerder))
        except CsvFout as fout:
            return _import_export_scherm(import_fouten=fout.regels), 422
        except Regelfout as fout:
            flash(str(fout), "fout")
        else:
            flash(f"De indeling is geïmporteerd. Rekken: {n['rekken_nieuw']} nieuw, "
                  f"{n['rekken_gewijzigd']} gewijzigd. Plaatsen: {n['plaatsen_nieuw']} nieuw, "
                  f"{n['plaatsen_gewijzigd']} gewijzigd.", "info")
    return redirect(url_for("web.import_export_scherm"))


# Bezetting als CSV (issue #158, ADR-014 §3 en §5). Geen naam of veld uit het bestand in een
# flash: de sessiecookie is leesbaar. Het overzicht toont ze, geëscapet, in het antwoord zelf.


@bp.get("/bezetting.csv")
@inloggen_vereist
def bezetting_export():
    leeg = request.args.get("leeg") == "1"
    try:
        inhoud = bezetting_csv.export(leeg)
    except Regelfout as fout:
        flash(str(fout), "fout")
        return redirect(url_for("web.import_export_scherm"))
    return inhoud, {
        "Content-Type": "text/csv; charset=utf-8",
        "Content-Disposition": f'attachment; filename="bezetting{"-leeg" if leeg else ""}.csv"',
    }


@bp.post("/bezetting/import")
@inloggen_vereist
@recent_ingelogd
def bezetting_uploaden():
    data = _csv_data()
    if data is not None:
        try:
            bezetting_csv.uploaden(data, Actor.van(g.beheerder))
        except CsvFout as fout:
            return _import_export_scherm(import_fouten=fout.regels), 422
        except Regelfout as fout:
            flash(str(fout), "fout")
        else:
            return redirect(url_for("web.bezetting_import"))
    return redirect(url_for("web.import_export_scherm"))


def _importvelden(uitkomsten, gezocht):
    """{regel: Keuzeveld} voor elke regel met een zoekveld Eigenaar. Het veld toont de naam uit het
    bestand; na Zoeken (gezocht, per regel als tekst) staat de gezochte term erin met zijn treffers;
    bij een opgeslagen keuze staat "Naam (lidnummer)" erin, met dat ene rondje."""
    velden = {}
    for u in uitkomsten:
        if u.uitkomst == bezetting_csv.OVERGESLAGEN or not (u.eigenaar_open or u.via == "keuze"):
            continue
        # Een opgeslagen keuze krijgt een term die haar terugvindt: Zoeken elders laat haar zo
        # staan.
        start = _lidtekst(u.lid) if u.via == "keuze" else u.tekst["eigenaar"] or u.tekst["lidnummer"]
        velden[u.regel] = gezocht.get(str(u.regel)) or (
            lidkeuze.veld_gekozen(start, u.lid) if u.via == "keuze" else lidkeuze.Keuzeveld(start))
    return velden


def _importscherm(gezocht=None):
    """Het overzicht van de lopende import. Na Zoeken (gezocht) noemt een melding de regels die nog
    een keuze nodig hebben."""
    overzicht = bezetting_csv.overzicht()
    if overzicht is None:
        flash("Er loopt geen bezettingsimport. Upload een bestand op de pagina Import/export.", "info")
        return redirect(url_for("web.import_export_scherm"))
    velden = _importvelden(overzicht["uitkomsten"], gezocht or {})
    open_regels = [r for r, veld in velden.items() if gezocht and not veld.gekozen]
    return render_template("bezetting_import.html", velden=velden, open_regels=open_regels, **overzicht)


@bp.get("/bezetting/import")
@inloggen_vereist
def bezetting_import():
    return _importscherm()


def _importkeuzes(form, gezocht):
    """Het formulier als keuzes voor bezetting_csv.koppelen. Een rondje keuze-N heeft het lidnummer als
    waarde: de server zoekt het lid zelf op, alleen onder de kiesbare leden (nooit een oud-lid), en
    weigert een ander nummer. Na Zoeken vervalt een rondje dat geen treffer van de nieuwe zoekterm is."""
    per_nummer = {lid.lidnummer: str(lid.id) for lid in lidkeuze.kiesbare_leden()}
    keuzes = {}
    for naam, waarde in form.items():
        if naam.startswith("keuze-"):
            regel = naam.removeprefix("keuze-")
            if regel in gezocht and gezocht[regel].gekozen != waarde:
                continue
            if waarde and waarde != lidkeuze.CLUBBOOT and waarde not in per_nummer:
                raise Regelfout(lidkeuze.KEUZES_ONGELDIG)
            keuzes[regel] = "club" if waarde == lidkeuze.CLUBBOOT else per_nummer.get(waarde, "")
        elif naam.startswith(("soort-", "overslaan-")):
            keuzes[naam] = waarde
    return keuzes


@bp.post("/bezetting/import/koppelen")
@inloggen_vereist
def bezetting_koppelen():
    """Keuzes opslaan; na de knop Zoeken ook de treffers per regel tonen. De zoektermen worden alleen
    gelezen voor de regels van de lopende import."""
    zoeken = request.form.get("actie") == "zoeken"
    gezocht = {}
    if zoeken and (imp := bezetting_csv.lopend()) is not None:
        for r in (str(regel["regel"]) for regel in imp.regels):
            if (term := request.form.get("zoek-" + r)) is not None:
                gezocht[r] = lidkeuze.veld(term, request.form.get("keuze-" + r, ""))
    try:
        bezetting_csv.koppelen(_importkeuzes(request.form, gezocht), Actor.van(g.beheerder))
    except Regelfout as fout:
        flash(str(fout), "fout")
        return redirect(url_for("web.bezetting_import"))
    if zoeken:
        return _importscherm(gezocht)
    flash("De keuzes zijn opgeslagen.", "info")
    return redirect(url_for("web.bezetting_import"))


@bp.post("/bezetting/import/bevestigen")
@inloggen_vereist
@recent_ingelogd
def bezetting_bevestigen():
    n = uitvoeren(bezetting_csv.bevestigen)
    if n is None:
        return redirect(url_for("web.bezetting_import"))
    flash(f"De bezetting is geïmporteerd. Nieuwe boten: {n['nieuw']}, toegewezen: "
          f"{n['toegewezen']}, overschreven: {n['overschreven']}, verplaatst: {n['verplaatst']}, "
          f"ongewijzigd: {n['ongewijzigd']}, overgeslagen: {n['overgeslagen']}.", "info")
    return redirect(url_for("web.import_export_scherm"))


@bp.post("/bezetting/import/annuleren")
@inloggen_vereist
def bezetting_annuleren():
    uitvoeren(bezetting_csv.annuleren, gelukt="De import is geannuleerd.")
    return redirect(url_for("web.import_export_scherm"))


@bp.get("/bezetting/koppelingen")
@inloggen_vereist
def bezetting_koppelingen():
    return render_template("bezetting_koppelingen.html", koppelingen=bezetting_csv.koppelingen())


@bp.post("/bezetting/koppelingen/<int:koppeling_id>/verwijderen")
@inloggen_vereist
def bezetting_koppeling_verwijderen(koppeling_id):
    uitvoeren(bezetting_csv.koppeling_verwijderen, koppeling_id,
              gelukt="De koppeling is verwijderd.")
    return redirect(url_for("web.bezetting_koppelingen"))


@bp.get("/rekoverzicht")
@inloggen_vereist
def rekoverzicht():
    return render_template("rekoverzicht.html", rekken=indeling.rekken(),
                           vakken_van=indeling.rekoverzicht)


@bp.post("/rekken")
@inloggen_vereist
def rek_aanmaken():
    uitvoeren(partial(indeling.rek_aanmaken, bootsoort_per_verdieping=_bootsoorten_per_verdieping()),
              request.form.get("naam"), request.form.get("omschrijving"), _vakken(),
              gelukt="Het rek is aangemaakt.")
    return redirect(url_for("web.indeling_overzicht"))


@bp.post("/rekken/<int:rek_id>/naam")
@inloggen_vereist
def rek_wijzigen(rek_id):
    uitvoeren(indeling.rek_wijzigen, rek_id, request.form.get("naam"),
              request.form.get("omschrijving"), gelukt="Het rek is opgeslagen.")
    return redirect(url_for("web.indeling_overzicht"))


@bp.post("/rekken/<int:rek_id>/indeling")
@inloggen_vereist
def indeling_instellen(rek_id):
    uitvoeren(indeling.indeling_instellen, rek_id, _vakken(), gelukt="De indeling is opgeslagen.")
    return redirect(url_for("web.indeling_overzicht"))


@bp.post("/rekken/<int:rek_id>/verwijderen")
@inloggen_vereist
def rek_verwijderen(rek_id):
    uitvoeren(indeling.rek_verwijderen, rek_id, gelukt="Het rek is verwijderd.")
    return redirect(url_for("web.indeling_overzicht"))


# Plaatsdetail (BLB-012) en toewijzen (BLB-010)


@bp.get("/plaatsen/<int:plaats_id>")
@inloggen_vereist
def plaats_detail(plaats_id):
    p = _of_404(indeling.plaats, plaats_id)
    # BLB-014: de wachtenden voor een passende bootsoort bovenaan, de langst wachtende eerst.
    # Een clubplaats krijgt nooit een boot van een lid (toewijzen weigert dat), dus geen wachtenden.
    wachtend = sorted((w for s, rij in wachtlijst.lijsten() if s in p.bootsoorten for w in rij),
                      key=lambda w: w.aangemeld_op) if p.boot is None and not p.is_clubplaats else []
    return render_template(
        "plaats.html", plaats=p, oud_lid=p.boot and p.boot.lid and leden.is_oud_lid(p.boot.lid),
        boten=[b for b in boten.zonder_plaats() if toewijzing.past(p, b)] if p.boot is None else [], wachtend=wachtend,
        bootsoorten=indeling.bootsoorten(),
        openbare_url=f"{current_app.config['BASIS_URL']}/p/{p.publieke_sleutel}",
        regels=log.regels([f"plaats:{p.id}"]))


@bp.post("/plaatsen/<int:plaats_id>/toewijzen")
@inloggen_vereist
def plaats_toewijzen(plaats_id):
    uitvoeren(toewijzing.toewijzen, plaats_id, request.form.get("boot_id", type=getal),
              gelukt="De boot heeft de plaats gekregen.")
    return redirect(url_for("web.plaats_detail", plaats_id=plaats_id))


@bp.post("/plaatsen/<int:plaats_id>/vrijgeven")
@inloggen_vereist
def plaats_vrijgeven(plaats_id):
    uitvoeren(toewijzing.vrijgeven, plaats_id, gelukt="De plaats is vrijgegeven.")
    return redirect(url_for("web.plaats_detail", plaats_id=plaats_id))


@bp.post("/plaatsen/<int:plaats_id>")
@inloggen_vereist
def plaats_wijzigen(plaats_id):
    uitvoeren(indeling.plaats_wijzigen, plaats_id,
              request.form.getlist("bootsoort", type=getal), "clubplaats" in request.form,
              gelukt="De plaats is opgeslagen.")
    return redirect(url_for("web.plaats_detail", plaats_id=plaats_id))


# Boten (BLB-005)


def _foto():
    bestand = request.files.get("foto")
    return bestand.read() if bestand and bestand.filename else None


def _boten_scherm(code=200, **extra):
    """Boten met het blok Nieuwe boot. Na Zoeken of een foutregel bij het veld Eigenaar staat het blok
    open, met de ingevulde waarden (invoer) en het zoekveld (eigenaarveld)."""
    zoek = request.args.get("zoek", "")
    soort_id = request.args.get("bootsoort", type=getal)
    context = {"nieuw_open": request.args.get("open") == "nieuw", "invoer": {},
               "eigenaarveld": lidkeuze.Keuzeveld()} | extra
    return render_template("boten.html", boten=boten.boten(zoek, soort_id), zoek=zoek, soort_id=soort_id,
                           bootsoorten=indeling.bootsoorten(), regels=log.regels(acties=("boot.",)),
                           **context), code


@bp.get("/boten")
@inloggen_vereist
def boten_overzicht():
    return _boten_scherm()


def _lidtekst(lid):
    """"Naam (lidnummer)", of "Vereniging (clubboot)" bij lid None: een term die lidkeuze.veld terugvindt."""
    return f"{lid.naam} ({lid.lidnummer})" if lid else f"{instellingen.huidig()['naam']} (clubboot)"


def _eigenaar_tekst(b):
    """Het zoekveld Eigenaar van een bestaande boot: wat het scherm nu toont."""
    return _lidtekst(b.lid) if b.lid or b.clubboot else ""


def _eigenaar(boot=None):
    """((lid_id, clubboot), None) uit de velden eigenaar (rondje) en zoek van het formulier, of
    (None, Keuzeveld met foutregel). Zie lidkeuze.eigenaar."""
    return lidkeuze.eigenaar(request.form.get("eigenaar"), request.form.get("zoek"), boot,
                             _eigenaar_tekst(boot) if boot else "")


def _na_zoeken():
    """Het veld Eigenaar na de knop Zoeken: de treffers van de term, met het rondje dat nog geldt."""
    return lidkeuze.veld(request.form.get("zoek"), request.form.get("eigenaar", ""), oud=True)


@bp.post("/boten")
@inloggen_vereist
def boot_aanmaken():
    # Na een weigering of Zoeken staat het blok Nieuwe boot open, met de melding erboven (#208).
    if request.form.get("actie") == "zoeken":
        return _boten_scherm(nieuw_open=True, invoer=request.form, eigenaarveld=_na_zoeken())
    eigenaar, veld = _eigenaar()
    if veld:
        return _boten_scherm(422, nieuw_open=True, invoer=request.form, eigenaarveld=veld)
    lid_id, clubboot = eigenaar
    b = uitvoeren(partial(boten.boot_aanmaken, clubboot=clubboot), request.form.get("naam"),
                  request.form.get("bootsoort", type=getal), lid_id, _foto(),
                  gelukt="De boot is vastgelegd.")
    if b is None:
        return redirect(url_for("web.boten_overzicht", open="nieuw"))
    return redirect(url_for("web.boot_detail", boot_id=b.id))


@bp.get("/zoeken")
@inloggen_vereist
def zoeken():
    """Zoekveld in de kop (#154). Eén treffer gaat direct naar zijn scherm. De term staat niet in een
    log: Gunicorn laat de querystring weg (toegangslog) en de applicatie logt hem niet."""
    term = zoekopdracht.schoon(request.args.get("q"))
    resultaat = zoekopdracht.zoek(term, met_leden=not is_kijker())
    if resultaat and resultaat.totaal == 1:
        soort, gevonden = resultaat.treffers[0]
        return redirect(url_for(f"web.{soort}_detail", **{f"{soort}_id": gevonden.id}))
    return render_template("zoeken.html", zoekterm=term, resultaat=resultaat, is_oud_lid=leden.is_oud_lid)


@bp.get("/boten-zonder-foto")
@inloggen_vereist
def boten_zonder_foto():
    return render_template("boten_zonder_foto.html", boten=boten.zonder_foto(), is_oud_lid=leden.is_oud_lid)


@bp.get("/boten/zonder-eigenaar")
@inloggen_vereist
def boten_zonder_eigenaar():
    return render_template("boten_zonder_eigenaar.html", boten=boten.zonder_eigenaar())


@bp.get("/boten/zonder-plaats")
@inloggen_vereist
def boten_zonder_plaats():
    return render_template("boten_zonder_plaats.html", boten=boten.zonder_plaats(),
                           weigering=wachtlijst.weigering, is_oud_lid=leden.is_oud_lid)


def _boot_scherm(boot_id, code=200, eigenaarveld=None):
    """Detail Boot. Na Zoeken of een foutregel bij het veld Eigenaar (eigenaarveld) staat het blok
    Boot wijzigen open; anders toont het veld de huidige eigenaar."""
    b = _of_404(boten.boot, boot_id)
    oud_lid = b.lid is not None and leden.is_oud_lid(b.lid)
    # #132, #205: een boot zonder plaats kiest uit de vrije plaatsen die toewijzen accepteert; een
    # clubboot ook uit de clubplaatsen. Bij een oud-lid buiten de termijn toont boot.html ze niet
    # (#298).
    vrij = indeling.vrije_plaatsen(b.bootsoort_id, ook_club=b.clubboot)
    return render_template("boot.html", boot=b, regels=log.regels([f"boot:{b.id}"]),
                           bootsoorten=indeling.bootsoorten(),
                           oud_lid=oud_lid, buiten_termijn=b.lid is not None and leden.lid_buiten_termijn(b.lid),
                           vrij=vrij, vandaag=vandaag(),
                           foto_open=request.args.get("open") == "foto",
                           verplaatsen_open=request.args.get("open") == "verplaatsen",
                           wijzigen_open=eigenaarveld is not None, invoer=request.form if eigenaarveld else {},
                           eigenaarveld=eigenaarveld or lidkeuze.Keuzeveld(_eigenaar_tekst(b))), code


@bp.get("/boten/<int:boot_id>")
@inloggen_vereist
def boot_detail(boot_id):
    return _boot_scherm(boot_id)


@bp.post("/boten/<int:boot_id>/toewijzen")
@inloggen_vereist
def boot_toewijzen(boot_id):
    uitvoeren(toewijzing.toewijzen, request.form.get("plaats_id", type=getal), boot_id,
              gelukt="De boot heeft de plaats gekregen.")
    return redirect(url_for("web.boot_detail", boot_id=boot_id))


@bp.post("/boten/<int:boot_id>/verplaatsen")
@inloggen_vereist
def boot_verplaatsen(boot_id):
    _of_404(boten.boot, boot_id)
    if uitvoeren(toewijzing.verplaatsen, boot_id, request.form.get("plaats_id", type=getal),
                 gelukt="De boot is verplaatst.") is None:
        return redirect(url_for("web.boot_detail", boot_id=boot_id, open="verplaatsen"))
    return redirect(url_for("web.boot_detail", boot_id=boot_id))


def _melding_wachtlijst(boot_id):
    """Na een nieuwe eigenaar van een boot die op de wachtlijst stond: zegt dat hij eraf is, en waarom."""
    b = boten.boot(boot_id)
    if b.wachtlijst is None:
        flash("De eigenaar is oud-lid. De boot is van de wachtlijst gehaald."
              if b.lid is not None and leden.is_oud_lid(b.lid)
              else "De boot heeft een andere eigenaar en is van de wachtlijst gehaald.", "info")


@bp.post("/boten/<int:boot_id>")
@inloggen_vereist
def boot_wijzigen(boot_id):
    b = _of_404(boten.boot, boot_id)
    if request.form.get("actie") == "zoeken":
        return _boot_scherm(boot_id, eigenaarveld=_na_zoeken())
    eigenaar, veld = _eigenaar(b)
    if veld:
        return _boot_scherm(boot_id, 422, veld)
    lid_id, clubboot = eigenaar
    was_wachtend = b.wachtlijst is not None
    if uitvoeren(partial(boten.boot_wijzigen, clubboot=clubboot), boot_id, request.form.get("naam"),
                 request.form.get("bootsoort", type=getal), lid_id,
                 gelukt="De boot is opgeslagen.") and was_wachtend:
        _melding_wachtlijst(boot_id)
    return redirect(url_for("web.boot_detail", boot_id=boot_id))


@bp.post("/boten/<int:boot_id>/foto")
@inloggen_vereist
def boot_foto(boot_id):
    foto = _foto()
    if foto is None:
        flash("Kies een foto.", "fout")
        gelukt = False
    else:
        gelukt = uitvoeren(boten.foto_vervangen, boot_id, foto, gelukt="De foto is opgeslagen.")
    # Na een weigering staat het blok Foto vervangen open, met de melding erboven (#208).
    return redirect(url_for("web.boot_detail", boot_id=boot_id, **({} if gelukt else {"open": "foto"})))


@bp.post("/boten/<int:boot_id>/verwijderen")
@inloggen_vereist
def boot_verwijderen(boot_id):
    if uitvoeren(boten.boot_verwijderen, boot_id, gelukt="De boot is verwijderd.") is None:
        return redirect(url_for("web.boot_detail", boot_id=boot_id))
    return redirect(url_for("web.boten_overzicht"))


# Wachtlijst (BLB-013, BLB-014): de beheerder kiest zelf; de applicatie wijst niet toe


@bp.get("/wachtlijst")
@inloggen_vereist
def wachtlijst_overzicht():
    zoek = request.args.get("zoek", "")
    soort_id = request.args.get("bootsoort", type=getal)
    return render_template("wachtlijst.html", lijsten=wachtlijst.lijsten(zoek, soort_id), zoek=zoek,
                           soort_id=soort_id, bootsoorten=indeling.bootsoorten(),
                           wachttijd=wachtlijst.wachttijd, regels=log.regels(acties=("wachtlijst.",)))


@bp.post("/boten/<int:boot_id>/wachtlijst")
@inloggen_vereist
def boot_op_wachtlijst(boot_id):
    uitvoeren(wachtlijst.erop_zetten, boot_id, request.form.get("aangemeld_op"),
              gelukt="De boot staat op de wachtlijst.")
    if request.form.get("terug") == "zonder-plaats":
        return redirect(url_for("web.boten_zonder_plaats"))
    return redirect(url_for("web.boot_detail", boot_id=boot_id))


@bp.post("/boten/<int:boot_id>/wachtlijst/verwijderen")
@inloggen_vereist
def boot_van_wachtlijst(boot_id):
    uitvoeren(wachtlijst.eraf_halen, boot_id, gelukt="De boot is van de wachtlijst gehaald.")
    if request.form.get("terug") == "wachtlijst":
        return redirect(url_for("web.wachtlijst_overzicht"))
    return redirect(url_for("web.boot_detail", boot_id=boot_id))


# Leden (BLB-006): alleen lezen; de bron is leidend en de integratiecontainer importeert


@bp.get("/leden")
@inloggen_vereist
def leden_overzicht():
    zoek = request.args.get("zoek", "")
    return render_template("leden.html", leden=leden.alle_leden(zoek), zoek=zoek,
                           is_oud_lid=leden.is_oud_lid)


@bp.get("/leden/<int:lid_id>")
@inloggen_vereist
def lid_detail(lid_id):
    # BLB-019: boten met plaats.
    lid = _of_404(leden.lid, lid_id)
    return render_template("lid.html", lid=lid, oud_lid=leden.is_oud_lid(lid),
                           regels=log.regels([f"lid:{lid.id}"]))


@bp.post("/leden/ophalen")
@inloggen_vereist
def leden_ophalen():
    uitvoeren(leden.import_aanvragen,
              gelukt="De import is aangevraagd. De integratiecontainer begint binnen een minuut; "
                     "ververs daarna de pagina.")
    return redirect(url_for("web.import_export_scherm"))


# Gebruikers (BLB-023, BLB-050): in de interface heten de beheerders gebruikers, met een rol
# (ADR-015)


@bp.get("/beheerders")
def beheerders_oud():
    """De oude url van Gebruikers; de oude POST-routes vervallen."""
    return redirect(url_for("web.beheerders_overzicht"), 301)


@bp.get("/gebruikers")
@inloggen_vereist
def beheerders_overzicht():
    return render_template("beheerders.html", beheerders=beheerders.alle(), is_oud_lid=leden.is_oud_lid)


def _lid_scherm(doel, veld=None, code=200):
    return render_template("beheerder_lid.html", doel=doel, veld=veld or lidkeuze.Keuzeveld(),
                           is_oud_lid=leden.is_oud_lid), code


def _lid_veld(doel, fout=""):
    """Het zoekveld van Lid koppelen na Zoeken of een weigering. Een kijker krijgt geen oud-leden als treffer
    (besluit 7); de server weigert ze ook als de waarde toch komt (beheerders.lid_koppelen). `fout` vervangt
    de fout van het zoeken: de groep treffers krijgt zelf nooit een fout (BV-96)."""
    veld = lidkeuze.veld(request.form.get("zoek"), request.form.get("lid_id", ""), club=False,
                         oud=doel.rol == "beheerder")
    veld.fout = fout or veld.fout
    return veld


@bp.route("/gebruikers/<int:beheerder_id>/lid", methods=["GET", "POST"])
@inloggen_vereist
@recent_ingelogd
def beheerder_lid(beheerder_id):
    """Een account aan een lid koppelen of losmaken (#353, BV-96). Elke knop stuurt een eigen `actie`, zodat
    een vergeten keuze nooit als loskoppelen wordt gelezen."""
    doel = _of_404(beheerders.account, beheerder_id)
    if request.method == "GET":
        return _lid_scherm(doel)
    actie = request.form.get("actie")
    if actie == "zoeken":
        return _lid_scherm(doel, _lid_veld(doel))
    if actie not in ("koppelen", "loskoppelen"):
        abort(400)
    lid = None
    if actie == "koppelen":
        keuze = request.form.get("lid_id", "").strip()
        lid = lidkeuze.lid_van_waarde(keuze, oud=True)
        if lid is None:
            return _lid_scherm(doel, _lid_veld(doel, lidkeuze.ONGELDIG if keuze else lidkeuze.NIET_GEKOZEN), 422)
    was_gekoppeld = doel.lid_id is not None  # vóór de commit, die doel verloopt
    try:
        naam = beheerders.lid_koppelen(beheerder_id, lid and lid.id, Actor.van(g.beheerder))
    except Regelfout as fout:
        return _lid_scherm(doel, _lid_veld(doel, str(fout)), 422)
    if lid or was_gekoppeld:  # loskoppelen zonder lid verandert niets, dus geen melding (#364)
        flash(f"{naam} is gekoppeld aan {lid.naam} ({lid.lidnummer})." if lid
              else f"De koppeling van {naam} met een lid is losgemaakt.", "info")
    return redirect(url_for("web.beheerders_overzicht"))


def _link(code, titel, uitleg):
    # De link staat alleen in dit antwoord; niet in een flash, want de sessiecookie is leesbaar.
    link = f"{current_app.config['BASIS_URL']}/uitnodiging/{code}"
    qr = segno.make(link, error="m").svg_inline(omitsize=True, svgclass="bl-qr").replace(
        "<svg ", '<svg role="img" aria-label="QR-code van de uitnodigingslink" ', 1)
    return render_template("link.html", titel=titel, uitleg=uitleg, link=link, qr=Markup(qr))


@bp.post("/gebruikers")
@inloggen_vereist
@recent_ingelogd
def beheerder_uitnodigen():
    # De rol gaat als expliciet veld mee, zonder voorkeur: een ontbrekende rol geeft een
    # foutmelding.
    code = uitvoeren(beheerders.uitnodigen, request.form.get("gebruikersnaam", "").strip(),
                     request.form.get("rol", ""))
    if code is None:
        return redirect(url_for("web.beheerders_overzicht"))
    return _link(code, "Gebruiker uitgenodigd",
                 "Geef deze link aan de nieuwe gebruiker. Hij werkt één keer en is 24 uur geldig.")


@bp.post("/gebruikers/<int:beheerder_id>/rol")
@inloggen_vereist
@recent_ingelogd
def beheerder_rol(beheerder_id):
    rol = request.form.get("rol", "")
    naam = uitvoeren(beheerders.rol_wijzigen, beheerder_id, rol)
    if naam is None:
        return redirect(url_for("web.beheerders_overzicht"))
    # Wie zichzelf kijker maakt, kan Gebruikers niet meer openen: terug naar Rekoverzicht met een
    # melding.
    if beheerder_id == g.beheerder.id and rol == "kijker":
        flash("Je bent nu kijker: je ziet de loods en wijzigt niets. Je persoonlijke tokens zijn ingetrokken. "
              "Gebruikers kun je niet meer openen.", "info")
        return redirect(url_for("web.rekoverzicht"))
    flash(f"{naam} is nu {rol}." + (f" De persoonlijke tokens van {naam} zijn ingetrokken." if rol == "kijker" else ""),
          "info")
    return redirect(url_for("web.beheerders_overzicht"))


@bp.post("/gebruikers/<int:beheerder_id>/herstellen")
@inloggen_vereist
@recent_ingelogd
def beheerder_herstellen(beheerder_id):
    code = uitvoeren(beheerders.herstellen, beheerder_id)
    if code is None:
        return redirect(url_for("web.beheerders_overzicht"))
    return _link(code, "Toegang hersteld",
                 "De oude inlogmethodes en sessies zijn ingetrokken. Geef deze link aan de "
                 "beheerder. Hij werkt één keer en is 24 uur geldig.")


@bp.post("/gebruikers/<int:beheerder_id>/<any(blokkeren, deblokkeren, verwijderen):actie>")
@inloggen_vereist
@recent_ingelogd
def beheerder_wijzigen(beheerder_id, actie):
    uitvoeren(getattr(beheerders, actie), beheerder_id, gelukt={
        "blokkeren": "Het account is geblokkeerd.", "deblokkeren": "Het account is gedeblokkeerd.",
        "verwijderen": "Het account is verwijderd."}[actie])
    return redirect(url_for("web.beheerders_overzicht"))


# Technische status (BLB-037)


@bp.get("/status.json")
@bp.get("/status")  # de eerste regel: url_for geeft /status
@inloggen_vereist
def statuspagina():
    """HTML en JSON uit dezelfde gegevens, zodat ze niet uit elkaar lopen (ADR-010)."""
    s = status.status()
    if request.path.endswith(".json"):
        return current_app.response_class(
            json.dumps(s, default=lambda t: t.isoformat(), ensure_ascii=False),
            mimetype="application/json")
    return render_template("status.html", s=s)
