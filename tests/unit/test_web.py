"""Inloggen via de webinterface, sessies, CSRF, health en configuratie (BLB-022, ADR-001)."""

import time

import pytest
from cryptography.fernet import Fernet

from app import config, create_app
from app.domein import CLI, beheerders
from app.models import Beheerder, db
from app.web import FORMULIER_VERLOPEN
from tests.unit.hulp import WACHTWOORD, beheerder_met_wachtwoord, code_bij


def inloggen(client, geheim, stappen_verder=1, gebruikersnaam="anna"):
    client.post("/inloggen", data={"gebruikersnaam": gebruikersnaam, "wachtwoord": WACHTWOORD})
    return client.post("/inloggen/code", data={"code": code_bij(geheim, stappen_verder)})


def test_beheerpagina_vraagt_inloggen(client):
    for pad in ("/", "/log", "/log/techniek"):
        r = client.get(pad)
        assert r.status_code == 302 and r.location.startswith("/inloggen")


def test_account_instellen_via_uitnodiging(app, client):
    code = beheerders.uitnodigen("anna", "beheerder", CLI)
    assert client.get(f"/uitnodiging/{code}").status_code == 200
    with client.session_transaction() as s:
        geheim = Fernet(app.config["TOTP_SLEUTEL"]).decrypt(s["totp_nieuw"].encode()).decode()
    r = client.post(f"/uitnodiging/{code}/wachtwoord", data={
        "wachtwoord": WACHTWOORD, "herhaling": WACHTWOORD, "code": code_bij(geheim)})
    assert r.status_code == 302 and r.location == "/rekoverzicht"
    assert b"<h1>Rekoverzicht</h1>" in client.get("/rekoverzicht").data
    assert client.get(f"/uitnodiging/{code}").status_code == 404


def test_onbekende_uitnodiging(client):
    r = client.get("/uitnodiging/onzin")
    assert r.status_code == 404 and b"ongeldig" in r.data


def test_inloggen_en_uitloggen(app, client):
    _b, geheim = beheerder_met_wachtwoord()
    r = inloggen(client, geheim)
    assert r.location == "/rekoverzicht"
    assert client.get("/log").status_code == 200
    with client.session_transaction() as s:
        oude_sessie = dict(s)
    client.post("/uitloggen")
    assert client.get("/rekoverzicht").location.startswith("/inloggen")
    # Een bewaarde kopie van de oude sessie werkt niet meer: de sessieversie is opgehoogd.
    with client.session_transaction() as s:
        s.update(oude_sessie)
    assert client.get("/rekoverzicht").location.startswith("/inloggen")


def test_fout_wachtwoord_en_foute_code_geven_dezelfde_melding(client):
    _b, _geheim = beheerder_met_wachtwoord()
    r1 = client.post("/inloggen", data={"gebruikersnaam": "anna", "wachtwoord": "fout!fout!fout"},
                     follow_redirects=True)
    client.post("/inloggen", data={"gebruikersnaam": "anna", "wachtwoord": WACHTWOORD})
    r2 = client.post("/inloggen/code", data={"code": "000000"}, follow_redirects=True)
    r3 = client.post("/inloggen", data={"gebruikersnaam": "niemand", "wachtwoord": WACHTWOORD},
                     follow_redirects=True)
    melding = b"Inloggen is mislukt."
    assert all(melding in r.data for r in (r1, r2, r3))


def test_codestap_zonder_wachtwoordstap(client):
    r = client.post("/inloggen/code", data={"code": "123456"})
    assert r.location.startswith("/inloggen")


def test_sessie_eindigt_bij_inactief_account(client):
    b, geheim = beheerder_met_wachtwoord()
    inloggen(client, geheim)
    db.session.get(Beheerder, b.id).actief = False
    db.session.commit()
    assert client.get("/rekoverzicht").location.startswith("/inloggen")


def test_sessie_verloopt_na_12_uur(client):
    _b, geheim = beheerder_met_wachtwoord()
    inloggen(client, geheim)
    with client.session_transaction() as s:
        s["ingelogd_op"] = int(time.time()) - 12 * 3600 - 1
    assert client.get("/rekoverzicht").location.startswith("/inloggen")


def test_csrf_verplicht(database):
    app = create_app({"TESTING": True})
    r = app.test_client().post("/inloggen", data={"gebruikersnaam": "a", "wachtwoord": "b"},
                               follow_redirects=True)
    assert FORMULIER_VERLOPEN in r.text  # formulier_verlopen, #489


def test_health(client):
    assert client.get("/health/live").json == {"status": "ok"}
    assert client.get("/health/ready").json == {"status": "ok"}


def test_health_zonder_database(database):
    """BLB-036: live antwoordt zonder database, ready meldt niet gereed, zonder details."""
    app = create_app({"TESTING": True,
                      "SQLALCHEMY_DATABASE_URI": "postgresql+psycopg://x:y@db:1/geen",
                      "SQLALCHEMY_ENGINE_OPTIONS": {"connect_args": {"connect_timeout": 2}}})
    client = app.test_client()
    assert client.get("/health/live").json == {"status": "ok"}
    r = client.get("/health/ready")
    assert r.status_code == 503 and r.json == {"status": "niet gereed"}


def test_config_weigert_ontbrekende_of_onveilige_waarden(monkeypatch, tmp_path):
    monkeypatch.delenv("SECRET_KEY")
    with pytest.raises(config.ConfigFout, match="SECRET_KEY"):
        config.laad()
    geheim = tmp_path / "secret"
    geheim.write_text("y" * 40 + "\n")
    monkeypatch.setenv("SECRET_KEY_FILE", str(geheim))
    assert config.laad()["SECRET_KEY"] == "y" * 40
    monkeypatch.setenv("APP_OMGEVING", "productie")
    with pytest.raises(config.ConfigFout, match="https"):
        config.laad()
    monkeypatch.setenv("BASIS_URL", "https://loods.example.org")
    monkeypatch.setenv("DOMEIN", "loods.example.org")
    monkeypatch.setenv("TRAEFIK_CERTRESOLVER", "letsencrypt")
    monkeypatch.setenv("TOTP_SLEUTEL", "geen-sleutel")
    with pytest.raises(config.ConfigFout, match="TOTP_SLEUTEL"):
        config.laad()


PRODUCTIE = {"APP_OMGEVING": "productie", "BASIS_URL": "https://loods.example.org",
             "DOMEIN": "loods.example.org"}


@pytest.mark.parametrize("omgeving,melding", [
    ({"DOMEIN": ""}, "DOMEIN ontbreekt"),
    ({"DOMEIN": "loods.example.org"}, "DOMEIN moet gelijk"),
    (PRODUCTIE, "TRAEFIK_CERTRESOLVER"),
    (PRODUCTIE | {"TRAEFIK_CERTRESOLVER": ""}, "TRAEFIK_CERTRESOLVER"),
], ids=["domein-leeg", "domein-anders", "certresolver-ontbreekt", "certresolver-leeg"])
def test_ongeldige_traefik_instelling_stopt_het_starten(monkeypatch, omgeving, melding):
    """ADR-013: DOMEIN is de host uit BASIS_URL; web vraagt in productie een certresolver."""
    for naam, waarde in omgeving.items():
        monkeypatch.setenv(naam, waarde)
    with pytest.raises(config.ConfigFout, match=melding):
        create_app({"TESTING": True})


@pytest.mark.parametrize("naam, waarde, melding", [
    ("APP_OMGEVING", "production", "APP_OMGEVING"), ("APP_OMGEVING", "Productie", "APP_OMGEVING"),
    ("APP_OMGEVING", "", "APP_OMGEVING"), ("PROXY_HOPS", "twee", "PROXY_HOPS"),
    ("PROXY_HOPS", "", "PROXY_HOPS"), ("PROXY_HOPS", "-1", "PROXY_HOPS"),
], ids=["production", "hoofdletter", "leeg", "proxy-tekst", "proxy-leeg", "proxy-negatief"])
def test_ongeldige_omgeving_of_proxy_hops_stopt_het_starten(monkeypatch, naam, waarde, melding):
    """#491: tikfout in APP_OMGEVING zette productiecontroles uit; PROXY_HOPS gaf een traceback."""
    monkeypatch.setenv(naam, waarde)
    with pytest.raises(config.ConfigFout, match=melding):
        create_app({"TESTING": True})


@pytest.mark.parametrize("omgeving", ["productie", "ontwikkeling", "test"])
def test_geldige_omgeving_en_proxy_hops(monkeypatch, omgeving):
    monkeypatch.setenv("APP_OMGEVING", omgeving)
    monkeypatch.setenv("PROXY_HOPS", "2")
    if omgeving == "productie":
        monkeypatch.setenv("BASIS_URL", "https://loods.example.org")
        monkeypatch.setenv("DOMEIN", "loods.example.org")
        monkeypatch.setenv("TRAEFIK_CERTRESOLVER", "letsencrypt")
    app = create_app({"TESTING": True})
    assert (app.config["APP_OMGEVING"], app.config["PROXY_HOPS"]) == (omgeving, 2)


def test_geldige_traefik_instellingen(monkeypatch):
    for naam, waarde in (PRODUCTIE | {"TRAEFIK_CERTRESOLVER": "letsencrypt"}).items():
        monkeypatch.setenv(naam, waarde)
    assert create_app({"TESTING": True}).config["BASIS_URL"] == "https://loods.example.org"
    # De api draagt geen router met TLS en heeft de certresolver niet nodig.
    monkeypatch.delenv("TRAEFIK_CERTRESOLVER")
    monkeypatch.setenv("DIENST", "api")
    assert create_app({"TESTING": True}).config["DIENST"] == "api"


def test_totp_code_met_andere_tekens_geeft_gewone_melding(client):
    """#3: geen fout 500."""
    beheerder_met_wachtwoord()
    client.post("/inloggen", data={"gebruikersnaam": "anna", "wachtwoord": WACHTWOORD})
    r = client.post("/inloggen/code", data={"code": "１２３４５６"}, follow_redirects=True)
    assert r.status_code == 200 and b"Inloggen is mislukt." in r.data


def test_worker_heeft_geen_sessie_of_totp_sleutel_nodig(monkeypatch):
    """#7: de worker krijgt alleen de geheimen die hij gebruikt."""
    monkeypatch.setenv("DIENST", "worker")
    monkeypatch.delenv("SECRET_KEY")
    monkeypatch.delenv("TOTP_SLEUTEL")
    instellingen = config.laad()
    assert instellingen["SECRET_KEY"] is None and instellingen["TOTP_SLEUTEL"] is None
    monkeypatch.setenv("DIENST", "web")
    with pytest.raises(config.ConfigFout, match="TOTP_SLEUTEL"):
        config.laad()


# Gecodeerd pad (ADR-013, issue #65): 400 voor web en api, nooit een inlog of doorverwijzing.
@pytest.mark.parametrize("methode, pad", [
    ("post", "/%2Finloggen"),
    ("post", "/%2finloggen/code"),
    ("get", "/%2Fuitnodiging/abc"),
    ("get", "/%69nloggen"),
], ids=["inloggen", "code", "uitnodiging", "gecodeerde_letter"])
def test_gecodeerd_pad_geeft_400(client, methode, pad):
    assert getattr(client, methode)(pad).status_code == 400


@pytest.mark.api
def test_gecodeerd_api_pad_geeft_400(client):
    assert client.get("/api%2Fv1/ik").status_code == 400


def test_procent_in_querystring_wordt_niet_geweigerd(client):
    # Andere kant van de grens: alleen het pad telt, niet de querystring.
    assert client.get("/inloggen?volgende=%2Flog").status_code == 200
    assert client.get("/inloggen").status_code == 200
