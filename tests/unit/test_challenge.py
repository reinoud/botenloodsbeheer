"""Een WebAuthn-challenge geldt één keer, ook met een oude kopie van de sessiecookie (#523)."""

import time
from datetime import timedelta

import pytest
from sqlalchemy import select

from app.domein import beheerders
from app.models import GebruikteChallenge, db
from app.web import inloggen
from tests.unit.hulp import beheerder_met_wachtwoord

ROUTES = ("/inloggen/passkey", "/uitnodiging/code/passkey")


@pytest.fixture
def gebruikt(monkeypatch):
    """De challenges die bij de verificatie aankomen; de verificatie zelf slaagt altijd."""
    b, _ = beheerder_met_wachtwoord()
    gezien = []

    def verifieer(*args):
        gezien.append(args[-1])  # de challenge is in beide het laatste argument
        return b

    monkeypatch.setattr(beheerders, "passkey_inloggen", verifieer)
    monkeypatch.setattr(beheerders, "passkey_registreren", verifieer)
    return gezien


@pytest.mark.parametrize("url", ROUTES)
def test_oude_kopie_van_de_cookie_wordt_geweigerd(client, gebruikt, url):
    assert client.post("/inloggen/passkey/opties").status_code == 200
    kopie = client.get_cookie("session").value
    assert client.post(url, json={"id": "x"}).status_code == 200
    client.set_cookie("session", kopie)
    assert client.post(url, json={"id": "x"}).status_code == 400
    assert len(gebruikt) == 1


@pytest.mark.parametrize("waarde", ["Y2hhbGxlbmdl",
                                    ["Y2hhbGxlbmdl", int(time.time()) - inloggen.CHALLENGE_GELDIG - 5]])
def test_oud_formaat_of_te_oude_challenge_geweigerd_en_niet_vastgelegd(client, gebruikt, waarde):
    with client.session_transaction() as s:
        s["webauthn_challenge"] = waarde
    assert client.post("/inloggen/passkey", json={"id": "x"}).status_code == 400
    assert gebruikt == [] and db.session.scalars(select(GebruikteChallenge)).all() == []


def test_vastgelegde_challenges_worden_opgeruimd(app):
    nu = beheerders._nu()
    for naam, leeftijd in (("oud", inloggen.CHALLENGE_GELDIG + 1), ("jong", inloggen.CHALLENGE_GELDIG - 5)):
        db.session.add(GebruikteChallenge(challenge=naam, gebruikt_op=nu - timedelta(seconds=leeftijd)))
    db.session.commit()
    assert beheerders.challenge_gebruiken("nieuw", inloggen.CHALLENGE_GELDIG)
    assert not beheerders.challenge_gebruiken("jong", inloggen.CHALLENGE_GELDIG)
    db.session.expire_all()
    assert set(db.session.scalars(select(GebruikteChallenge.challenge))) == {"jong", "nieuw"}
