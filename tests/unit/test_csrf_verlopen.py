"""Een verlopen of ontbrekend CSRF-token geeft een melding en een terugverwijzing, geen 400 (#489).
De unittests zetten CSRF standaard uit; hier gaat het aan, zoals in productie."""

import re
import time
from types import SimpleNamespace

import itsdangerous.timed
import pytest

from app.domein import instellingen
from app.web import FORMULIER_VERLOPEN
from app.web.inloggen import MISLUKT
from tests.unit.hulp import WACHTWOORD, beheerder_met_wachtwoord, logo_zetten
from tests.unit.test_web_beheer import ingelogd  # noqa: F401  fixture

THUIS = {"Referer": "http://localhost/inloggen?volgende=%2Flog"}


@pytest.fixture
def csrf_aan(app):
    app.config["WTF_CSRF_ENABLED"] = True


def token_van(r):
    return re.search(r'name="csrf_token" value="([^"]+)"', r.text)[1]


def test_een_token_van_twee_uur_oud_slaagt_binnen_de_sessie(client, csrf_aan, monkeypatch):
    token = token_van(client.get("/inloggen"))
    # Alleen itsdangerous ziet de latere klok; de rest van de app blijft op de echte tijd.
    later = SimpleNamespace(time=lambda: time.time() + 7200)
    monkeypatch.setattr(itsdangerous.timed, "time", later)
    formulier = {"csrf_token": token, "gebruikersnaam": "x", "wachtwoord": "y"}
    r = client.post("/inloggen", data=formulier, follow_redirects=True)
    assert MISLUKT in r.text and FORMULIER_VERLOPEN not in r.text


def test_zonder_sessie_komt_er_een_melding_zonder_cookie_en_geen_400_pagina(client, csrf_aan):
    r = client.post("/inloggen", data={"gebruikersnaam": "x", "wachtwoord": "y"})
    assert r.status_code == 302 and r.location == "/inloggen?verlopen=1"
    assert "Set-Cookie" not in r.headers  # een cookie overschrijft een ingelogde sessie
    gevolg = client.get(r.location)
    assert gevolg.status_code == 200 and FORMULIER_VERLOPEN in gevolg.text
    assert "Foutcode" not in gevolg.text


def test_een_ongeldig_token_stuurt_terug_naar_de_pagina_van_het_formulier(client, csrf_aan):
    client.get("/inloggen")  # sessie met een echt token
    r = client.post("/inloggen", data={"csrf_token": "vals"}, headers=THUIS)
    assert r.status_code == 302 and r.location == "/inloggen?volgende=%2Flog"
    assert FORMULIER_VERLOPEN in client.get(r.location).text


def test_een_referer_van_een_andere_host_wordt_niet_gevolgd(client, csrf_aan):
    client.get("/inloggen")
    r = client.post("/inloggen", headers={"Referer": "https://elders.example/inloggen"})
    assert r.location == "/inloggen"


def test_een_vals_token_laat_de_inlogpoging_niet_door(client, csrf_aan):
    beheerder_met_wachtwoord()
    client.get("/inloggen")
    r = client.post("/inloggen", data={"csrf_token": "vals", "gebruikersnaam": "anna",
                                       "wachtwoord": WACHTWOORD})
    assert r.location == "/inloggen"
    with client.session_transaction() as s:
        assert "totp_beheerder" not in s


def test_een_wijziging_zonder_token_gebeurt_niet(ingelogd, csrf_aan):  # noqa: F811
    vorig = logo_zetten()
    thuis = {"Referer": "http://localhost/instellingen"}
    r = ingelogd.post("/instellingen/logo/verwijderen", headers=thuis)
    assert r.status_code == 302 and r.location == "/instellingen"
    assert instellingen.logo() == vorig
    assert FORMULIER_VERLOPEN in ingelogd.get("/instellingen").text


def test_een_json_aanroep_zonder_token_krijgt_een_json_fout(client, csrf_aan):
    r = client.post("/inloggen/passkey/opties", json={})
    assert r.status_code == 400 and r.json == {"fout": FORMULIER_VERLOPEN}


@pytest.mark.api
def test_de_api_is_vrijgesteld_en_houdt_zijn_json_fouten(client, csrf_aan):
    r = client.put("/api/v1/leden", json=[])  # CSRF staat aan voor de dienst api
    assert r.status_code == 401 and r.is_json and FORMULIER_VERLOPEN not in r.text


def test_een_post_van_elders_laat_de_sessie_van_een_beheerder_staan(ingelogd, csrf_aan):  # noqa: F811
    ingelogd.get("/rekoverzicht")  # de sessie bevat nu het csrf_token
    anders = ingelogd.application.test_client()  # een andere site stuurt geen cookie mee
    r = anders.post("/inloggen", data={"gebruikersnaam": "x", "wachtwoord": "y"})
    assert r.location == "/inloggen?verlopen=1" and "Set-Cookie" not in r.headers
    assert ingelogd.get("/rekoverzicht").status_code == 200
