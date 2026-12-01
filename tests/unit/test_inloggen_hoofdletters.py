"""Een gebruikersnaam bestaat uit kleine letters; een hoofdletter van de telefoon breekt het
inloggen niet (#494)."""

from sqlalchemy import select

from app.models import Beheerder, db
from tests.unit.hulp import WACHTWOORD, beheerder_met_wachtwoord


def test_het_veld_laat_de_telefoon_geen_hoofdletter_zetten(client):
    assert 'autocapitalize="none"' in client.get("/inloggen").text


def test_inloggen_met_hoofdletters_en_spaties_lukt(client):
    beheerder_met_wachtwoord("piet")
    r = client.post("/inloggen", data={"gebruikersnaam": " Piet ", "wachtwoord": WACHTWOORD})
    assert r.status_code == 302 and r.location == "/inloggen/code"


def test_mislukte_pogingen_tellen_per_gebruiker_ongeacht_hoofdletters(client):
    beheerder_met_wachtwoord("piet")
    for naam in ("Piet", "piet", "PIET", "pIeT", "Piet"):
        client.post("/inloggen", data={"gebruikersnaam": naam, "wachtwoord": "fout wachtwoord!"})
    piet = db.session.scalar(select(Beheerder).where(Beheerder.gebruikersnaam == "piet"))
    assert piet.geblokkeerd_tot is not None  # de vijfde poging vergrendelt
    r = client.post("/inloggen", data={"gebruikersnaam": "piet", "wachtwoord": WACHTWOORD})
    assert r.location == "/inloggen"  # vergrendeld, ook met het juiste wachtwoord
