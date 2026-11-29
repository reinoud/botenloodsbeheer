"""Integratiecontainer (ADR-012): haalt de leden uit de bron en stuurt ze naar de API.

Naar de API alleen met de standaardbibliotheek en alleen de aanroepen uit
documentatie/beheer/integratiecontainer.md; zeep is alleen voor de bron e-boekhouden.
Elke ronde: is er een importverzoek, of is SYNC_TIJDSTIP gepasseerd zonder geslaagde import die
dag, dan importeert hij. Na een fout hooguit één geplande poging per uur; een verzoek van een
beheerder wacht niet (#28). Een 404 van Traefik (geen router geladen) of een 503 van het vangnet
telt niet als fout van de API: elke minuut opnieuw, hooguit vijf keer, daarna het gewone uur (#372). De log bevat nooit het
token, inloggegevens van de bron of gegevens van leden.
"""

import json
import logging
import urllib.error
import urllib.request
from datetime import UTC, datetime, time, timedelta
from zoneinfo import ZoneInfo

from koppeling import bronnen

NIEUWE_POGING = timedelta(hours=1)
TRAEFIK_POGING = timedelta(minutes=1)
TRAEFIK_HERHALINGEN = 5
# De grenzen van PUT /api/v1/leden; daarboven meldt de container de bron als onleesbaar.
MAX_RECORDS = 5000
MAX_BYTES = 2 * 1024 * 1024
# De antwoorden van de API zijn kleine JSON-objecten; meer leest de container niet (#109).
ANTWOORD_MAX = 256 * 1024  # ruim genoeg voor GET /bootaantallen met veel bootsoorten
IMPORT_LOOPT = b"Er loopt al een import."  # de tekst van de 409 bij een vastgehouden importslot
# De 404 van Traefik zonder router is platte tekst; de 404 van de API is JSON met "fout" (#372).
TRAEFIK_404 = b"404 page not found"

log = logging.getLogger("koppeling")


class _GeenRedirect(urllib.request.HTTPRedirectHandler):
    """Een redirect wordt een HTTPError, zodat het token nooit naar een ander adres gaat (#23)."""

    def redirect_request(self, *_):
        return None


_opener = urllib.request.build_opener(_GeenRedirect)


class ApiFout(Exception):
    """Een aanroep mislukte; de tekst is alleen de HTTP-status of het soort fout."""


def instellingen(omgeving):
    try:
        tijdstip = time.fromisoformat(omgeving.get("SYNC_TIJDSTIP", "03:00"))
    except ValueError:
        raise ValueError("SYNC_TIJDSTIP moet een tijd zijn als 03:00") from None
    bron = bronnen.kies(omgeving)
    schakelaar = omgeving.get("BOOTAANTALLEN_SCHRIJVEN", "uit").strip().lower()
    if schakelaar not in ("aan", "uit"):
        raise ValueError("BOOTAANTALLEN_SCHRIJVEN moet aan of uit zijn")
    if schakelaar == "aan" and not (bron and bron.kan_terugschrijven):
        raise ValueError("BOOTAANTALLEN_SCHRIJVEN=aan vraagt LEDENBRON=eboekhouden")
    return {
        "api_url": omgeving.get("API_URL", "http://traefik:8081/api/v1").rstrip("/"),
        "token_bestand": omgeving.get("API_TOKEN_FILE", "/run/secrets/api_token"),
        "tijdstip": tijdstip,
        "tz": ZoneInfo(omgeving.get("TZ", "Europe/Amsterdam")),
        "bron": bron,
        "schrijven": schakelaar == "aan",
    }


class Koppeling:
    def __init__(self, cfg):
        self.cfg = cfg
        self.geslaagd_op = None  # dag van de laatste geslaagde import
        self.fout_op = None
        self.fout_token = None
        self.fout_van_api = False
        self.traefik_404 = 0  # opeenvolgende 404's van Traefik
        self.wacht = NIEUWE_POGING

    def lees_token(self):
        """Bij elke ronde opnieuw, zodat een nieuw token geen herstart vraagt (BLB-039)."""
        try:
            with open(self.cfg["token_bestand"], encoding="utf-8") as f:
                return f.read().strip()
        except OSError:
            return ""

    def roep(self, token, methode, pad, gegevens=None):
        """Geeft het JSON-antwoord, of gooit ApiFout."""
        verzoek = urllib.request.Request(
            self.cfg["api_url"] + pad, method=methode, data=gegevens,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        try:
            with _opener.open(verzoek, timeout=60) as antwoord:
                tekst = antwoord.read(ANTWOORD_MAX + 1)
                if len(tekst) > ANTWOORD_MAX:
                    raise ApiFout("antwoord te groot")
                return json.loads(tekst or b"{}")
        except urllib.error.HTTPError as fout:
            # Een lopende import houdt het slot vast en sluit het verzoek niet (#31).
            slot = fout.code == 409 and IMPORT_LOOPT in fout.read(ANTWOORD_MAX)
            traefik = (fout.code == 404 and fout.read(ANTWOORD_MAX).strip() == TRAEFIK_404
                       # Het vangnet (#440): de 503 van de app (/health/ready) heeft geen
                       # Retry-After; de JSON-sleutel "fout" deelt het vangnet met de app, dus die
                       # onderscheidt niets.
                       or fout.code == 503 and fout.headers.get("Retry-After") is not None)
            raise ApiFout(f"HTTP {fout.code}" + (" importslot" if slot else "")
                          + (" traefik" if traefik else "")) from None
        except (OSError, ValueError) as fout:  # URLError en time-out zijn OSError
            raise ApiFout(type(fout).__name__) from None

    def melden(self, token, reden):
        self.roep(token, "POST", "/leden/import-mislukt", json.dumps({"reden": reden}).encode())

    def importeer(self, token, nu):
        try:
            records = self.cfg["bron"].haal_leden()
            gegevens = json.dumps({"leden": records}).encode()
            if len(records) > MAX_RECORDS or len(gegevens) > MAX_BYTES:
                raise bronnen.LedenbronFout("bron_onleesbaar")
        except bronnen.LedenbronFout as fout:
            self.melden(token, str(fout))
            raise
        aantallen = self.roep(token, "PUT", "/leden", gegevens)
        self.geslaagd_op, self.fout_op = nu.date(), None
        # Alleen getallen; nooit gegevens van leden.
        log.info("Import geslaagd: %s", {k: v for k, v in aantallen.items() if type(v) is int})
        if self.cfg["schrijven"]:
            self.terugschrijven(token)

    def terugschrijven(self, token):
        """Na een geslaagde import: de bootaantallen naar de bron (ADR-004). Een fout maakt de
        import niet mislukt en wordt niet herhaald; de volgende poging is de volgende import."""
        try:
            uitkomst = self.cfg["bron"].schrijf_bootaantallen(
                self.roep(token, "GET", "/bootaantallen"))
        except (ApiFout, bronnen.LedenbronFout) as fout:
            log.warning("Terugschrijven mislukt (%s).", fout)
        except Exception as fout:  # noqa: BLE001  de import is al geslaagd; alleen het soort fout
            log.warning("Terugschrijven mislukt (%s).", type(fout).__name__)
        else:
            log.info("Terugschrijven: %s", uitkomst)

    def ronde(self, nu=None):
        nu = nu or datetime.now(self.cfg["tz"])
        token = self.lees_token()
        if not token:
            log.warning("Geen token in %s; nieuwe poging over een minuut.",
                        self.cfg["token_bestand"])
            return
        # Een nieuw token mag meteen; met hetzelfde token na een fout pas na een uur een geplande
        # import. Een verzoek van een beheerder wacht niet (besluit 2026-10-31, #28).
        wachten = self.fout_op and nu - self.fout_op < self.wacht and token == self.fout_token
        if wachten and self.fout_van_api:
            return  # het verzoek blijft open en een geweigerde aanroep komt in het log van de API
        try:
            verzoek = self.roep(token, "GET", "/leden/importverzoek").get("aangevraagd") is True
            gepland = (not wachten and nu.time() >= self.cfg["tijdstip"]
                       and self.geslaagd_op != nu.date())
            if verzoek or gepland:
                self.importeer(token, nu)
            # Pas na een import, of zonder lopende wachttijd: anders telt een 404 op de PUT of na
            # een bronfout nooit door (reviews aegis en sentinel bij #372).
            if verzoek or not wachten:
                self.traefik_404 = 0
        except bronnen.LedenbronFout as fout:
            self._fout(nu, token, str(fout), van_api=False)
        except ApiFout as fout:
            # De 409 van de veiligheidsgrens sluit het verzoek; een nieuw verzoek gaat direct. Houdt
            # een lopende import of opschoning het slot (#49), dan blijft het verzoek open en
            # wacht de lus een uur, zodat hij niet elke minuut een PUT stuurt (#31).
            self._fout(nu, token, str(fout), van_api=str(fout) != "HTTP 409")
        except Exception as fout:  # noqa: BLE001  de lus draait door; alleen het soort fout
            self._fout(nu, token, type(fout).__name__, van_api=True)

    def _fout(self, nu, token, tekst, van_api):
        # Een 404 van Traefik of een 503 van het vangnet: vijf keer een minuut wachten, de zesde
        # keer het gewone uur (#372). Alleen een geslaagde ronde zet de telling terug; een andere
        # fout ertussen telt dus niet opnieuw vanaf nul (tweede review aegis).
        traefik = tekst.endswith(" traefik")
        self.traefik_404 += traefik
        kort = traefik and self.traefik_404 <= TRAEFIK_HERHALINGEN
        self.wacht = TRAEFIK_POGING if kort else NIEUWE_POGING
        # In UTC: binnen één tijdzone negeert aftrekken fold, dus klopt het uur niet rond
        # de overgang van zomer- en wintertijd (#452).
        self.fout_op, self.fout_token, self.fout_van_api = nu.astimezone(UTC), token, van_api
        log.warning("Import mislukt (%s); nieuwe poging over %s%s.", tekst,
                    "een minuut" if self.wacht == TRAEFIK_POGING else "een uur",
                    "" if van_api else ", of direct na een verzoek van een beheerder")
