"""#524: api weigert elk verzoek zonder de geheime kop die Traefik zet (ADR-013)."""

import re
from pathlib import Path

import pytest
from sqlalchemy import select
from werkzeug.test import EnvironBuilder

from app import create_app
from app.config import ConfigFout
from app.models import Logregel, Token, db
from tests.unit.conftest import API, PROXY_GEHEIM, PROXY_KOP, WEB
from tests.unit.test_tokens import KOPPEL, bearer, maak_als_web

ROOT = Path(__file__).parents[2]


def geweigerd():
    return db.session.scalars(select(Logregel).where(Logregel.actie == "api.geweigerd")).all()


@pytest.mark.api
def test_met_de_juiste_kop_werkt_de_aanroep(client):
    waarde = maak_als_web()
    assert client.get("/api/v1/ik", headers=bearer(waarde) | KOPPEL).status_code == 200


@pytest.mark.api
def test_zonder_kop_404_met_logregel_en_zonder_tokengebruik(client):
    """Geen kop: 404 van de app, een regel api.geweigerd met reden zonder_proxy, en het token is
    niet gebruikt."""
    waarde = maak_als_web()
    client.environ_base.pop(PROXY_KOP)
    r = client.get("/api/v1/ik", headers=bearer(waarde) | KOPPEL)
    assert r.status_code == 404
    [regel] = geweigerd()
    assert regel.soort == "api" and regel.gegevens["reden"] == "zonder_proxy"
    assert regel.gegevens["endpoint"] == "/api/v1/ik"
    assert db.session.scalar(select(Token.laatst_gebruikt_op)) is None


@pytest.mark.api
@pytest.mark.parametrize("kop", [PROXY_GEHEIM + "x", PROXY_GEHEIM[:-1], "", "fout-" + "q" * 40,
                                 PROXY_GEHEIM.upper()],
                         ids=["langer", "korter", "leeg", "andere_waarde", "hoofdletters"])
def test_foute_kop_404_en_de_waarde_komt_niet_in_het_log(client, kop):
    client.environ_base[PROXY_KOP] = kop
    r = client.get("/api/v1/ik", headers=bearer("x") | KOPPEL)
    assert r.status_code == 404
    [regel] = geweigerd()
    assert regel.gegevens["reden"] == "zonder_proxy"
    assert kop not in repr(regel.gegevens) or kop == ""
    assert PROXY_GEHEIM not in repr(regel.gegevens)


def wsgi_environ(kop, pad="/api/v1/ik"):
    return EnvironBuilder(pad, headers={"X-Forwarded-For": "198.51.100.77"} | bearer("x" * 64),
                          environ_base={"REMOTE_ADDR": "10.9.0.5"} | kop).get_environ()


def via_wsgi(client, kop, pad="/api/v1/ik"):
    """Roept de app aan zoals Gunicorn: de environ na afloop is wat de toegangslog leest."""
    environ = wsgi_environ(kop, pad)
    status = []
    b"".join(client.application(environ, lambda s, h, e=None: status.append(s)))
    return status[0].split()[0], environ["REMOTE_ADDR"], [x.gegevens["ip"] for x in geweigerd()]


@pytest.mark.api
@pytest.mark.parametrize("kop,adres", [({}, "10.9.0.5"), ({PROXY_KOP: PROXY_GEHEIM}, "198.51.100.77")],
                         ids=["zonder_kop", "met_kop"])
def test_health_toont_zonder_kop_het_verbindingsadres(client, kop, adres):
    """#557: /health/ slaat de proxycontrole over, maar de toegangslog schrijft een healthverzoek
    met X-Forwarded-For wel. Zonder kop staat daar het verbindingsadres; geen logregel."""
    assert via_wsgi(client, kop, "/health/live") == ("200", adres, [])


@pytest.mark.api
def test_een_fout_bij_het_loggen_toont_het_verbindingsadres(client, monkeypatch):
    """#557: faalt de logregel (500), dan staat in de toegangslog toch het verbindingsadres."""
    def fout():
        raise RuntimeError("database weg")
    monkeypatch.setattr(db.session, "commit", fout)
    environ = wsgi_environ({})
    with pytest.raises(RuntimeError):
        client.application(environ, lambda s, h, e=None: None)
    assert environ["REMOTE_ADDR"] == "10.9.0.5"


@pytest.mark.api
def test_zonder_kop_logt_het_verbindingsadres_niet_x_forwarded_for(client):
    """#549: zonder Traefik kiest de aanroeper X-Forwarded-For zelf. De logregel en de toegangslog
    tonen het verbindingsadres."""
    assert via_wsgi(client, {}) == ("404", "10.9.0.5", ["10.9.0.5"])


@pytest.mark.api
def test_met_kop_blijft_het_adres_uit_x_forwarded_for(client):
    """Via Traefik is het verbindingsadres dat van Traefik; daar telt X-Forwarded-For (ADR-013)."""
    assert via_wsgi(client, {PROXY_KOP: PROXY_GEHEIM}) == ("401", "198.51.100.77", ["198.51.100.77"])


@pytest.mark.api
def test_de_proxycontrole_komt_voor_de_tokencontrole(client):
    """Een onbekend token zonder kop geeft reden zonder_proxy, niet onbekend."""
    client.environ_base.pop(PROXY_KOP)
    client.get("/api/v1/ik", headers=bearer("x" * 64))
    assert [r.gegevens["reden"] for r in geweigerd()] == ["zonder_proxy"]


@pytest.mark.api
def test_de_404_heeft_niet_de_tekst_van_traefik(client):
    """koppeling/__init__.py probeert opnieuw bij een 404 met de tekst van Traefik; een foute
    kop mag niet als 'api start nog' gelden (#372)."""
    bron = (ROOT / "integratie/koppeling/__init__.py").read_text()
    traefik = re.search(r'TRAEFIK_404 = b"([^"]+)"', bron).group(1).encode()
    client.environ_base.pop(PROXY_KOP)
    r = client.get("/api/v1/ik")
    assert r.status_code == 404 and r.data.strip() != traefik
    assert r.json == {"fout": "Onbekend pad."}


@pytest.mark.api
def test_health_zonder_kop_zonder_logregel(client):
    """De healthcheck van Docker op 127.0.0.1 stuurt geen kop."""
    client.environ_base.pop(PROXY_KOP)
    assert client.get("/health/live").status_code == 200
    assert geweigerd() == []


@pytest.mark.api
@pytest.mark.parametrize("pad", ["/api/v1/health/live", "/api/v1/ik", "/healthz", "/", "/api/v1/"])
def test_uitzondering_geldt_alleen_voor_paden_onder_health(client, pad):
    client.environ_base.pop(PROXY_KOP)
    assert client.get(pad).status_code == 404
    assert [r.gegevens["reden"] for r in geweigerd()] == ["zonder_proxy"]


@pytest.mark.api
def test_ook_een_schrijfroute_zonder_kop_404(client):
    client.environ_base.pop(PROXY_KOP)
    r = client.put("/api/v1/leden", json=[], headers=bearer("x" * 64))
    assert r.status_code == 404 and [x.gegevens["reden"] for x in geweigerd()] == ["zonder_proxy"]


# Configuratie (ADR-009)


def api_app(monkeypatch, **omgeving):
    monkeypatch.setenv("DIENST", "api")
    for naam, waarde in omgeving.items():
        if waarde is None:
            monkeypatch.delenv(naam, raising=False)
        else:
            monkeypatch.setenv(naam, waarde)
    return create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": API})


def test_api_start_niet_zonder_geheim_of_met_een_kort_geheim(monkeypatch):
    with pytest.raises(ConfigFout, match="API_PROXY_GEHEIM ontbreekt"):
        api_app(monkeypatch, API_PROXY_GEHEIM=None)
    with pytest.raises(ConfigFout, match="minstens 32"):
        api_app(monkeypatch, API_PROXY_GEHEIM="k" * 31)
    assert api_app(monkeypatch, API_PROXY_GEHEIM="k" * 32).config["API_PROXY_GEHEIM"] == "k" * 32


@pytest.mark.parametrize("dienst", ["web", "worker"])
def test_web_en_worker_lezen_het_geheim_niet(monkeypatch, dienst):
    monkeypatch.setenv("DIENST", dienst)
    monkeypatch.delenv("API_PROXY_GEHEIM")
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": API})
    assert app.config["API_PROXY_GEHEIM"] is None


def test_web_kent_de_kop_niet(monkeypatch):
    """Alleen api eist de kop; een verzoek aan web zonder kop gaat gewoon door."""
    monkeypatch.setenv("DIENST", "web")
    client = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": WEB}).test_client()
    client.environ_base.pop(PROXY_KOP)
    assert client.get("/inloggen").status_code == 200
