# Wijzigingen

Per versie de wijzigingen, gelijk aan de releasenotes op GitHub (https://github.com/reinoud/botenloodsbeheer/releases). De nieuwste versie staat bovenaan.

## 2.7.9 (2026-12-10)

Onderhoudsversie (milestone "Proxyrestpunten en release v2.7.9"). Zonder migratie en zonder nieuwe instelling.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.9`
- `ghcr.io/reinoud/botenloods-integratie:2.7.9`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.9.cdx.json` en `botenloods-integratie-2.7.9.cdx.json`.

**Bijwerken vanaf 2.7.8** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie en geen nieuwe instelling; alleen de images wisselen.

**Opgelost**
- Bij een verzoek aan `api` dat niet via Traefik komt, staat in de logregel `api.geweigerd` en in de toegangslog het adres van de verbinding. Eerder stond daar het adres dat de aanroeper zelf in `X-Forwarded-For` zette (#549).
- De E2E-tests draaien weer in een eigen project met een eigen `INSTALLATIE` (#554).

**Onderhoud**
- uv 0.13.10 in het image van de app (was 0.13.8), met de oplossing voor GHSA-vjvj-3m3f-fgmm (ernst laag). Alleen bouwgereedschap; de Python-pakketten blijven gelijk (#565).
- Basisimage `python:3.14-slim` op Debian 13.8 en Python 3.14.11 (was 3.14.10) voor app en integratie, met beveiligingsupdates van glibc (CVE-2026-136270) en OpenSSL (CVE-2026-107494, CVE-2026-124709) (#566).

## 2.7.8 (2026-12-03)

Onderhoudsversie (milestone "Traefik, restpunten en release v2.7.8"). Zonder migratie, met een nieuwe verplichte instelling en een nieuwe eis aan Traefik.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.8`
- `ghcr.io/reinoud/botenloods-integratie:2.7.8`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.8.cdx.json` en `botenloods-integratie-2.7.8.cdx.json`.

**Bijwerken vanaf 2.7.7** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie. Doe vóór de update twee dingen, anders start `api` niet of is de site weg:
- Zet `API_PROXY_GEHEIM` in `.env` (minstens 32 tekens). Haal `docker-compose.yml` en, als je die gebruikt, `compose.api-extern.yml` opnieuw op bij de tag.
- Zet de TLS-optie `modern` uit `documentatie/beheer/voorbeelden/traefik/tls.yml` in de file provider van de gedeelde Traefik. Draai je het vangnet, haal dan ook `vangnet/compose.yml` opnieuw op en start het opnieuw. Controleer daarna met "TLS controleren" in de installatiehandleiding.

**Gewijzigd**
- `api` weigert elk verzoek dat niet via Traefik komt, met 404. Traefik zet daarvoor de kop `X-Botenloods-Proxy` met een geheim. Zo kan een andere container de whitelist van een token niet meer omzeilen (#524, restrisico #20).
- Alleen TLS 1.3, met hybride sleuteluitwisseling `X25519MLKEM768` tegen "harvest now, decrypt later" (NIST IR 8547, TLSRef 6.0 modern). Een client zonder ML-KEM valt terug op X25519 of P-256; een client met alleen TLS 1.2 kan niet meer verbinden (#545).

**Opgelost**
- De code van een uitnodiging komt niet meer in de toegangslog of de foutlog bij een pad als `//uitnodiging/…`, `/a/../uitnodiging/…` of een absolute URI. Een logaanroep met verkeerde argumenten laat de aanroeper niet meer vallen (#533).
- De CSV-imports melden een onbekende bootsoort als "bestaat niet"; de melding "is dubbelzinnig" kon sinds 2.7.7 niet meer voorkomen (#540).

## 2.7.7 (2026-12-03)

Onderhoudsversie (milestone "Restrisico's deel 1 en release v2.7.7"). Met migraties 0025 en 0026, zonder nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.7`
- `ghcr.io/reinoud/botenloods-integratie:2.7.7`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.7.cdx.json` en `botenloods-integratie-2.7.7.cdx.json`.

**Opgelost**
- Bij een fout buiten Flask komt de code van een uitnodiging niet meer in de foutlog van Gunicorn, en ook geen zoekterm uit een querystring (#528).
- De nachtelijke opschoning verwijdert bij een opgeschoond oud-lid ook de logregels over dat lid en zijn boten, zodat de bootnaam niet in het log achterblijft (#525).
- Twee bootsoorten die alleen in hoofdletters verschillen, zijn niet meer mogelijk, ook niet bij twee gelijktijdige verzoeken (migratie 0025, #522).
- Een passkey-inlog met een al gebruikte challenge wordt geweigerd, ook met een oude kopie van de sessiecookie; een challenge geldt 5 minuten (migratie 0026, #523).

## 2.7.6 (2026-12-02)

Onderhoudsversie (milestones "Bidi-tekens in upload" en "Naam vereniging en release v2.7.6"). Zonder migratie en zonder nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.6`
- `ghcr.io/reinoud/botenloods-integratie:2.7.6`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.6.cdx.json` en `botenloods-integratie-2.7.6.cdx.json`.

**Opgelost**
- Een upload of het scherm weigert een boot-, rek- of bootsoortnaam met een onzichtbaar teken, zoals een teken dat de leesrichting omdraait of U+2028. Zo'n teken kon een naam misleidend tonen of de export breken (#512).
- Ook de naam van de vereniging mag zo'n teken niet bevatten (#519).
- Bij een interne fout op een uitnodigingslink komt de code van de uitnodiging niet meer in de applicatielog (#521).

## 2.7.5 (2026-12-02)

Onderhoudsversie (milestone "Restpunten reviews"). Zonder migratie en zonder nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.5`
- `ghcr.io/reinoud/botenloods-integratie:2.7.5`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.5.cdx.json` en `botenloods-integratie-2.7.5.cdx.json`.

**Opgelost**
- Onzichtbare tekens in een ledennaam, zoals tekens die de leesrichting omdraaien en U+2028, worden bij de ledenimport een spatie. Eerst konden ze een naam misleidend tonen of een regel in Excel breken (#498).
- Een ledenimport en het bevestigen van een bezettingsimport op hetzelfde moment kunnen elkaar niet meer vastzetten bij een nieuwe boot (#503).

**Onderhoud**
- Een test bewaakt dat een plaats als A/001/1 niet als A/1/1 wordt gelezen (#508).

## 2.7.4 (2026-12-01)

Onderhoudsversie (milestones "Slot op het lid bij de wachtlijst" en "Auditbevindingen 2026-12-01, v2.7.4"). Met migratie 0024 en zonder nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.4`
- `ghcr.io/reinoud/botenloods-integratie:2.7.4`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.4.cdx.json` en `botenloods-integratie-2.7.4.cdx.json`.

**Let op bij het bijwerken**
- De applicatie start niet meer als `APP_OMGEVING` een andere waarde heeft dan `productie`, `ontwikkeling` of `test`, of als `PROXY_HOPS` geen geheel getal van 0 of hoger is. Eerst startte een tikfout zonder melding als ontwikkelomgeving (#491).

**Opgelost**
- Een lid dat tegelijk oud-lid wordt, komt niet meer op de wachtlijst of via de bezettingsimport aan een plaats (#44, #495).
- Een stuurteken, zoals een tab, in een ledennaam wordt bij de ledenimport een spatie. Eerst blokkeerde zo'n naam de bezettingsexport (#490).
- Een formulier dat langer dan een uur openstond, geeft bij opslaan geen foutpagina meer. Is de sessie verlopen, dan meldt de app dat het formulier verlopen was (#489).
- Inloggen lukt ook als de telefoon de gebruikersnaam met een hoofdletter begint (#494).
- In een CSV-bestand met een andere kolomvolgorde verdwijnt een regel niet meer omdat de eerste kolom met `#` begint. Alleen een `#` in de kolom `rek` of `plaats` maakt een regel commentaar (#492).

**Onderhoud**
- Dubbele hulpfuncties zijn samengevoegd; de bezettingsexport zet nu ook `X-Content-Type-Options: nosniff` (#493).
- `tests/e2e/draai.sh` werkt onder bash 3.2 (#486).

## 2.7.3 (2026-11-29)

Onderhoudsversie (milestone "Losse surrogaat in lidnaam, v2.7.3"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.3`
- `ghcr.io/reinoud/botenloods-integratie:2.7.3`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.3.cdx.json` en `botenloods-integratie-2.7.3.cdx.json`.

**Opgelost**
- Een lid met een losse surrogaat (een ongeldig teken) in de naam telt bij de ledenimport als ongeldig, net als een NUL-teken. Eerst gaf de import dan een serverfout (#478).

**Onderhoud**
- Commentaar in de code is ingekort tot hooguit 100 tekens per regel (#466).

## 2.7.2 (2026-11-28)

Onderhoudsversie (milestone "Restpunten tijd, E2E en proxyproeven, v2.7.2"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.2`
- `ghcr.io/reinoud/botenloods-integratie:2.7.2`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.2.cdx.json` en `botenloods-integratie-2.7.2.cdx.json`.

**Opgelost**
- De wachttijd van de integratiecontainer na een fout is ook rond de overgang van zomer- en wintertijd een uur. Eerst kon die bij de wintertijd twee uur worden en bij de zomertijd een half uur (#452).

**Onderhoud**
- De E2E-tests wachten na een klik op de nieuwe pagina voordat ze tellen (#459).
- De padproeven van ADR-013 staan in het script `tests/proxy/padproeven.sh`, dat bij elke nieuwe Traefik-versie opnieuw draait (#454).

## 2.7.1 (2026-11-27)

Onderhoudsversie (milestone "Restpunten vangnet, Dependabot en E2E-tijdzone, v2.7.1"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.1`
- `ghcr.io/reinoud/botenloods-integratie:2.7.1`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.1.cdx.json` en `botenloods-integratie-2.7.1.cdx.json`.

**Opgelost**
- De integratiecontainer behandelt een 503 van het vangnet als tijdelijk, net als de 404 van Traefik: vijf keer na een minuut opnieuw, de zesde keer het gewone uur. Een 503 van de app zelf blijft een gewone fout (#440).
- De E2E-tests rekenen in de tijdzone van de app, zodat een run rond middernacht niet meer faalt (#449).

**Onderhoud**
- Traefik v3.7.18 in het voorbeeld `voorbeelden/traefik/compose.yml` en de ontwikkelstack; de proeven uit ADR-013 zijn herhaald (#447).
- uv 0.13.8 in het build-image van de app (#448).

## 2.7.0 (2026-11-25)

Minorversie (milestone "Vangnetcontainer, v2.7.0"). Geen migratie. De images zijn opnieuw gebouwd zonder wijziging in `app/` of `integratie/`.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.7.0`
- `ghcr.io/reinoud/botenloods-integratie:2.7.0`

Ook beschikbaar onder de tags `2.7` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.7.0.cdx.json` en `botenloods-integratie-2.7.0.cdx.json`.

**Nieuw**
- Vangnet: een eigen stack (`documentatie/beheer/voorbeelden/vangnet/compose.yml`) die een nette 503-pagina met `Retry-After` toont zolang `web` niet healthy is, en een JSON-fout 503 op het entrypoint `intern` zolang `api` niet healthy is. Traefik antwoordt anders met een kale 404. Het image is `ghcr.io/reinoud/traefik-unavailable:1.0.0`, vastgepind op een digest en opgenomen in Dependabot en in de Trivy-scan vóór een release. Het vangnet is optioneel en wijzigt `docker-compose.yml` niet (#418).

## 2.6.2 (2026-11-25)

Onderhoudsversie (milestone "Restpunten menu, Dependabot en architectuur, v2.6.2"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.6.2`
- `ghcr.io/reinoud/botenloods-integratie:2.6.2`

Ook beschikbaar onder de tags `2.6` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.6.2.cdx.json` en `botenloods-integratie-2.6.2.cdx.json`.

**Opgelost**
- Het menu markeert de kop ook op pagina's na een formulier: Boten na Zoeken bij een nieuwe boot, en Beheer bij de uitnodigingslink, Toegang hersteld, een nieuw token, de waarde van het token en de geprinte kaartjes (#428).

**Overig**
- Een test houdt de Traefik van de proxytest gelijk aan die van de ontwikkelstack (#425).
- De architectuurbeschrijving noemt alle zes containers en dat `integratie` op een gezonde `api` wacht (#429).

## 2.6.1 (2026-11-25)

Onderhoudsversie (milestone "Onderhoud en sessie, v2.6.1"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.6.1`
- `ghcr.io/reinoud/botenloods-integratie:2.6.1`

Ook beschikbaar onder de tags `2.6` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.6.1.cdx.json` en `botenloods-integratie-2.6.1.cdx.json`.

**Opgelost**
- De sessiecookie gaat alleen mee als de sessie gewijzigd is. Een laat antwoord van een gewone pagina zet zo geen oudere sessie meer terug, waardoor bijvoorbeeld een melding of het toevoegen van een passkey verloren kon gaan (#419).
- Beide images hebben `libzstd1` met de beveiligingsupdate uit Debian (CVE-2026-124851) (#432).

**Overig**
- Traefik v3.7.17 staat op de nieuwe digest, in het voorbeeld `documentatie/beheer/voorbeelden/traefik/compose.yml` en in de ontwikkelstack (#412, #413).
- De regels van het oude menu zijn uit `stijl.css`; het uiterlijk is gelijk (#422).
- De release-workflow gebruikt trivy 0.76.2 en docker/login-action 4.8.0 (#415, #410).

## 2.6.0 (2026-11-24)

Minorversie (milestone "Hoofdmenu met vijf koppen en v2.6.0"). Geen migratie.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.6.0`
- `ghcr.io/reinoud/botenloods-integratie:2.6.0`

Ook beschikbaar onder de tags `2.6` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.6.0.cdx.json` en `botenloods-integratie-2.6.0.cdx.json`.

**Gewijzigd**
- Het menu heeft vijf koppen met een uitklapmenu: Loods, Boten, Leden, Beheer en Account. De kop en het item van de huidige pagina zijn gemarkeerd. Escape of een klik ernaast sluit een open kop; zonder JavaScript werkt het menu ook. Een kijker ziet dezelfde koppen met alleen zijn items, nu ook Boten zonder plaats (#402).

**Opgelost**
- Een statisch bestand zet geen sessiecookie meer. Een laat antwoord kon een oudere sessie terugzetten, waardoor het toevoegen van een passkey soms mislukte met "Start het toevoegen opnieuw." (#402; restrisico voor andere late antwoorden in #419).

## 2.5.0 (2026-11-24)

Minorversie (milestone "Boten zonder plaats en v2.5.0"). Geen migratie.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.5.0`
- `ghcr.io/reinoud/botenloods-integratie:2.5.0`

Ook beschikbaar onder de tags `2.5` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.5.0.cdx.json` en `botenloods-integratie-2.5.0.cdx.json`.

**Nieuw**
- Het scherm Boten zonder plaats (`/boten/zonder-plaats`, in het menu onder Dagelijks) toont alle boten zonder plaats, ook die op de wachtlijst. Met de knop Zet op de wachtlijst zet een beheerder een boot op de wachtlijst met de datum van vandaag. Een kijker ziet de lijst zonder knop en zonder wachtliststatus (#399).
- Op Leden staat in de grijze regel van elk lid het aantal boten, ongeacht plaats of wachtlijst (#400, #406).

**Gewijzigd**
- De knop Leden nu ophalen en de laatste importruns staan op Import/export, in het paneel "Leden uit e-boekhouden", en niet meer op Leden (#401).
- Op Opgezegd en Gaan opzeggen zoekt het zoekveld vanaf 3 tekens, zonder knop, zoals op de andere lijsten. Zonder JavaScript blijft de knop werken (#403).

## 2.4.0 (2026-11-24)

Minorversie (milestone "Restpunten toegankelijkheid en weergave"). Geen migratie.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.4.0`
- `ghcr.io/reinoud/botenloods-integratie:2.4.0`

Ook beschikbaar onder de tags `2.4` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.4.0.cdx.json` en `botenloods-integratie-2.4.0.cdx.json`.

**Gewijzigd**
- Op Leden zoekt het zoekveld vanaf 3 tekens, zonder knop, zoals op Boten. Alleen de lijst ververst; het blok Import blijft staan. Zonder JavaScript werkt de knop Toon leden (#395).

**Overig**
- De gestapelde tabellen en de lijstfilters zijn getest met VoiceOver, zonder bevindingen (#151).
- Het restrisico van de menuknop in browsers zonder `::details-content` is aanvaard tot 2027-04-30 (#384).

## 2.3.0 (2026-11-23)

Minorversie (milestones "Filters en restpunten" en "Ongeldige leden zichtbaar en v2.3.0"). Geen migratie.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.3.0`
- `ghcr.io/reinoud/botenloods-integratie:2.3.0`

Ook beschikbaar onder de tags `2.3` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.3.0.cdx.json` en `botenloods-integratie-2.3.0.cdx.json`.

**Nieuw**
- De statuspagina toont bij de laatste ledenimport hooguit 10 lidnummers van ongeldige records, met de reden (naam ontbreekt, datum niet als JJJJ-MM-DD, lidnummer dubbel of ongeldige tekst) en het aantal records zonder lidnummer. Alleen beheerders zien de lijst; de volgende import haalt hem weg, ook uit de database. Het antwoord van de API en de logs bevatten geen lidnummers (#381).

**Gewijzigd**
- Op Boten, Vrije plaatsen en Wachtlijst filtert de keuze van een bootsoort direct, en het zoekveld zoekt vanaf 3 tekens, zonder knop. Zonder JavaScript blijft de knop werken (#380).
- Op een smal scherm staat de menuknop op één lijn met het zoekveld en de zoekknop (#379).

**Overig**
- Een vaste compose-override voor de E2E-tests van een release: `tests/e2e/compose.release.yml` (#378).

## 2.2.2 (2026-11-23)

Onderhoudsversie (milestone "Integratie robuuster en v2.2.2"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.2.2`
- `ghcr.io/reinoud/botenloods-integratie:2.2.2`

Ook beschikbaar onder de tags `2.2` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.2.2.cdx.json` en `botenloods-integratie-2.2.2.cdx.json`.

**Gewijzigd**
- Geeft Traefik een 404 omdat de API nog niet bereikbaar is (bijvoorbeeld kort na een start), dan probeert de integratiecontainer het elke minuut opnieuw, hooguit vijf keer, en daarna weer na een uur. Een importverzoek van een beheerder wacht zo niet meer onnodig een uur (#372).

**Overig**
- De E2E-tests zetten op de ontwikkelstack het oorspronkelijke tokenbestand van de integratiecontainer terug, ook na een mislukte run (#374).

## 2.2.1 (2026-11-21)

Onderhoudsversie met restpunten na 2.2.0 (milestone "Restpunten en v2.2.1"). Geen migratie en geen nieuwe functies.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.2.1`
- `ghcr.io/reinoud/botenloods-integratie:2.2.1`

Ook beschikbaar onder de tags `2.2` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.2.1.cdx.json` en `botenloods-integratie-2.2.1.cdx.json`.

**Gewijzigd**
- Een ongeldig verzoek (foutcode 400) toont de foutpagina in de huisstijl, in het Nederlands, zoals bij 403 en 404. Dat geldt ook als een formulier verlopen is (#364).
- De keuzerondjes op Token maken komen uit de basis van het designsystem (`ds-radio`); het uiterlijk is gelijk (#366).

**Opgelost**
- Lid loskoppelen bij een account zonder gekoppeld lid meldt niet meer dat de koppeling is losgemaakt (#364).

**Overig**
- In `docker-compose.yml` is het pad van het tokenbestand van de integratiecontainer instelbaar met `API_TOKEN_BESTAND`, alleen voor testomgevingen naast elkaar. Zonder die variabele blijft het `./secrets/api_token`; een installatie hoeft niets te doen (#368).
- De E2E-tests wachten tot Traefik de route naar de API heeft (#368).

## 2.2.0 (2026-11-21)

Versie met de koppeling van een gebruiker aan een lid (milestone "Koppeling met leden en v2.2.0"). Een minorversie, omdat er een migratie bij komt en je na het inloggen op een andere pagina uitkomt.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.2.0`
- `ghcr.io/reinoud/botenloods-integratie:2.2.0`

Ook beschikbaar onder de tags `2.2` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.2.0.cdx.json` en `botenloods-integratie-2.2.0.cdx.json`.

**Nieuw**
- Een beheerder koppelt een account aan een lid op een eigen pagina per account (**Lid koppelen** op Gebruikers), met zoeken op naam of lidnummer. Gebruikers toont onder de naam het gekoppelde lid, of "niet gekoppeld". Eén lid mag bij meer accounts horen. Een kijker kan niet aan een oud-lid worden gekoppeld (#353).
- De nachtelijke opschoning verwijdert een kijker van wie het gekoppelde lid geen lid meer is, met een regel in het technische log. Een kijker zonder koppeling en elke beheerder blijven staan (#353).
- De statuspagina en `/status.json` melden de beheerders met een gekoppeld lid dat geen lid meer is, en de accounts zonder koppeling, met hun naam. Op de pagina staan die regels alleen als het aantal groter is dan nul (#353).

**Gewijzigd**
- Na het inloggen kom je terug op de pagina die je opende, ook na een verlopen sessie of de vraag om opnieuw in te loggen. Een adres buiten de applicatie telt niet (#354).
- Bij het uitnodigen staat geen lidveld; het lid koppel je daarna op Gebruikers (#353).
- Op Leden staat de tag oud-lid rechts, onder de tag lid (#362).
- Het keuzerondje komt uit de basis van het designsystem (`ds-radio`, basis 1.0.1); het uiterlijk is gelijk (#345).

**Opgelost**
- Je kunt jezelf geen kijker maken als geen andere actieve beheerder een inlogmethode heeft (#348).

**Overig**
- Licentie EUPL-1.2, gedragscode, `CONTRIBUTING.md`, `SECURITY.md` en sjablonen voor issues en pull requests (#360).

**Bijwerken vanaf 2.1.0** (zie `documentatie/beheer/bijwerken.md`). Migratie 0023 voegt de koppeling met een lid toe en geeft de worker het recht om kijkers te verwijderen. `docker-compose.yml` en `.env` zijn niet gewijzigd. Na de upgrade is niemand gekoppeld; de opschoning verwijdert pas kijkers nadat een beheerder ze koppelt. De downgrade verwijdert de koppelingen.

## 2.1.0 (2026-11-19)

Versie met de restpunten na 2.0.0 (milestone "Restpunten na v2.0.0"). Een minorversie, omdat de foutpagina voor 403 en 404 zichtbaar verandert.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.1.0`
- `ghcr.io/reinoud/botenloods-integratie:2.1.0`

Ook beschikbaar onder de tags `2.1` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.1.0.cdx.json` en `botenloods-integratie-2.1.0.cdx.json`.

**Gewijzigd**
- Bij 403 en 404 toont de webinterface een eigen foutpagina in de huisstijl, met de kopbalk en een knop terug: naar het rekoverzicht als je bent ingelogd, anders naar inloggen. Een ingelogde gebruiker houdt zijn menu, ook bij een onbekend adres. De API geeft ongewijzigd zijn JSON-fouten (#341).

**Opgelost**
- De worker nam na de opschoning van die dag elke 15 seconden kort het importslot. Een ledenimport die precies dan binnenkwam, kreeg een 409 en de integratiecontainer wachtte een uur. Dat gebeurt niet meer (#346).

**Tests**
- Een test legt vast welke logacties een kijker ziet; een nieuwe actie wordt pas zichtbaar na een bewuste keuze (#342).
- De controle op `url()` in de CSS vindt ook verwijzingen zonder aanhalingstekens en eist dat het pad binnen `static` blijft (#291).
- Grenstests voor de lidkeuze: een lid met een naam van 100 en een lidnummer van 20 tekens, en een clubboot met een verenigingsnaam van 100 tekens (#333).

**Bijwerken vanaf 2.0.0** (zie `documentatie/beheer/bijwerken.md`). Geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd.

## 2.0.0 (2026-11-19)

Versie met de rol kijker (milestone "Kijkers en v2.0.0"). Een majorversie, omdat elke route een nieuwe autorisatie heeft en het scherm Beheerders Gebruikers heet.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:2.0.0`
- `ghcr.io/reinoud/botenloods-integratie:2.0.0`

Ook beschikbaar onder de tags `2.0` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-2.0.0.cdx.json` en `botenloods-integratie-2.0.0.cdx.json`.

**Nieuw sinds 1.4.0**
- Elk account heeft een rol: beheerder of kijker. Een kijker ziet het rekoverzicht, de vrije plaatsen, de boten, de pagina van een boot en van een plaats, en de zoekresultaten, en wijzigt niets. Hij ziet geen lidnummer, opzegdatum, tag oud-lid of wachtlijst, en heeft geen tokens. Een ander adres of een wijziging weigert de applicatie met 403 (#322).
- Bij het uitnodigen kies je de rol. Op Gebruikers zet een beheerder een account om met **Maak kijker** of **Maak beheerder**. De laatste actieve beheerder kan geen kijker worden. Wordt een account kijker, dan vervallen zijn persoonlijke tokens (#322).

**Gewijzigd**
- Het scherm Beheerders heet Gebruikers en staat op `/gebruikers`. De oude url `/beheerders` verwijst door (#322).
- De handleiding heeft een hoofdstuk Kijkers en nieuwe schermafbeeldingen (#322).

**Bekend open werk**
- Bij 403 en 404 toont de webinterface nog de kale foutpagina, zonder kopbalk of menu. Een kijker ziet die alleen via een oude bladwijzer of een getypte url (#341).
- Een test die vastlegt welke logacties een kijker ziet, ontbreekt nog (#342).

**Bijwerken vanaf 1.4.0** (zie `documentatie/beheer/bijwerken.md`). Migratie 0022 geeft elk bestaand account de rol beheerder; `docker-compose.yml` en `.env` zijn niet gewijzigd. `flask beheerder uitnodigen` maakt altijd een beheerder; een kijker nodig je uit op `/gebruikers`. Maak vóór het bijwerken een back-up: een downgrade blokkeert elke kijker, omdat 1.4.0 geen rollen kent.

## 1.4.0 (2026-11-18)

Versie met lijsten en restpunten na 1.3.0 (milestone "Lijsten, restpunten en afhankelijkheden na v1.3.0").

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.4.0`
- `ghcr.io/reinoud/botenloods-integratie:1.4.0`

Ook beschikbaar onder de tags `1.4` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-1.4.0.cdx.json` en `botenloods-integratie-1.4.0.cdx.json`.

**Nieuw sinds 1.3.0**
- Onder Beheer staat de lijst Boten zonder foto, direct na Kaartjes. Per boot staan de naam, de bootsoort, de eigenaar en de plaats, in de volgorde van de loods. Zo maak je tijdens een ronde door de loods gericht foto's (#315).

**Gewijzigd**
- Boten zonder eigenaar is alleen nog een lijst, met per boot de naam, de bootsoort en de plaats. Een eigenaar kies je bij Boot wijzigen op de pagina van de boot (#321).
- Een boot van een lid met een lange naam kan worden opgeslagen zonder het veld Eigenaar opnieuw te kiezen. Eerder gaf dat een foutregel (#316).
- Het image is gebouwd met uv 0.13.7 (#319).
- Testonderhoud: een verse teststack importeert de leden één keer; commentaar en een ongebruikte sleutel opgeruimd (#323, #327).

**Bijwerken vanaf 1.3.0** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd.

## 1.3.0 (2026-11-17)

Versie met oud-leden als eigenaar en een SBOM per image (milestone "Oud-leden als eigenaar en SBOM"). Neemt ook twee zichtbare wijzigingen uit milestone 7 mee.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.3.0`
- `ghcr.io/reinoud/botenloods-integratie:1.3.0`

Ook beschikbaar onder de tags `1.3` en `latest`. Bij de release staat per image een SBOM in CycloneDX-formaat: `botenloods-app-1.3.0.cdx.json` en `botenloods-integratie-1.3.0.cdx.json` (#297).

**Nieuw sinds 1.2.0**
- Een boot van een oud-lid is vast te leggen en krijgt een plaats, maar geen clubplaats en geen plek op de wachtlijst. Een oud-lid van wie de opzegdatum hooguit 5 jaar geleden is, staat met de tag oud-lid in de keuze Eigenaar en op Leden. Daarbuiten is het oud-lid niet te kiezen en krijgt zijn boot geen nieuwe plaats; verplaatsen mag wel (#298).
- De ledenimport neemt oud-leden op tot 5 jaar na hun opzegdatum. Voor oud-leden schrijft de applicatie geen bootaantal naar e-boekhouden (#298).
- Een lid kiezen gaat met een zoekveld en een tussenstap, bij Nieuwe boot, Boot wijzigen, Boten zonder eigenaar en de bezettingsimport, in plaats van een lijst met ruim 200 namen (#295).
- Per image een SBOM als bijlage bij de release (#297).

**Gewijzigd**
- De veiligheidsgrens van de ledenimport telt opgezegde en ongeldige records niet meer mee (#307).
- De bezettingsimport en het koppelscherm blijven een oud-lid weigeren (#298).
- Op de pagina van een plaats en in de zoekresultaten staat de tag oud-lid achter de naam (#268, #298).
- De knop Zoeken in de kop toont op een smal scherm een vergrootglas (#275).
- Testonderhoud: opruimen van E2E-gegevens en een slottest op vergrendelen (#278, #283, #300).

**Bijwerken vanaf 1.2.0** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd. Let op bij de eerste ledenimport na het bijwerken:
- Oud-leden met een opzegdatum van hooguit 5 jaar geleden komen erbij, ook oud-leden zonder boot die eerder zijn verwijderd. Na 5 jaar ruimt de opschoning ze weer op.
- Levert e-boekhouden `lid_sinds` of de opzegdatum niet als JJJJ-MM-DD, dan stopt de import met een 409 en blijven de leden ongewijzigd (#307).

## 1.2.0 (2026-11-15)

Versie met schermverbeteringen en een leesbaar log na 1.1.0 (milestone "Schermen en log na v1.1.0").

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.2.0`
- `ghcr.io/reinoud/botenloods-integratie:1.2.0`

Ook beschikbaar onder de tags `1.2` en `latest`.

**Nieuw sinds 1.1.0**
- Het log toont leesbare tekst: "plaats toegewezen" en "Plaats F/4/1, Boot Zwaluw 7, Lid Anna de Boer (1184)" in plaats van de interne namen. Het technische log blijft de opgeslagen namen tonen (#174).
- Het zoekformulier in de kop en de zoekformulieren op de schermen hebben elk een eigen naam voor een schermlezer (#267).

**Gewijzigd**
- Op een telefoon (360 px) loopt het scherm Boot niet meer buiten de breedte (#270, #169).
- De tokentabel stapelt als kaart onder 67rem, zodat Intrekken zonder scrollen in beeld blijft (#192).
- Bezettingsimport: na Regel overslaan staan de soorten van de plaats weer in de lijst (#218). Een onverwachte databasefout bij het uploaden zet geen inhoud uit het bestand meer in de log (#167).
- De CSV-download van de rekindeling heeft `X-Content-Type-Options: nosniff`. De standaardbootsoort per verdieping gaat niet mee in de CSV; een rek uit een import heeft geen standaard (#164).
- Extra tests op volgorde, migratieheads en de uploadgrenzen van 10 en 25 MB via Traefik (#153, #149, #161, #209).

**Bijwerken vanaf 1.1.0** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd.

## 1.1.0 (2026-11-14)

Featureversie na 1.0.2 (milestone "Features na v1.0.2").

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.1.0`
- `ghcr.io/reinoud/botenloods-integratie:1.1.0`

Ook beschikbaar onder de tags `1.1` en `latest`.

**Nieuw sinds 1.0.2**
- Zoeken naar een plaats, boot of eigenaar vanuit de kop van elk beheerscherm (#154).
- Een boot verplaatsen vanaf het scherm Boot, in één handeling (#206).
- Een QR-code bij de uitnodigingslink en bij "Toegang hersteld" (#159).
- Het menu staat in vier groepen; Indeling en Import/export zijn aparte pagina's (#262).

**Gewijzigd**
- e-boekhouden: een Def2 met een hoofdletter of spaties, zoals `Actief_gewoon`, telt nu als lid (#226).
- De images worden bij een release zonder buildcache gebouwd, zodat ze de beveiligingsupdates van Debian bevatten, zoals libpq5 17.12 (#272).
- pytest 9.2.0 in integratie en E2E (#258); docker-socket-proxy v0.5.0 in het voorbeeld van Traefik (#249).

**Bijwerken vanaf 1.0.2** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd.

## 1.0.2 (2026-11-12)

Onderhoudsversie na 1.0.1 (milestone "Restpunten na v1.0.1").

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.0.2`
- `ghcr.io/reinoud/botenloods-integratie:1.0.2`

Ook beschikbaar onder de tags `1.0` en `latest`.

**Gewijzigd sinds 1.0.1**
- Een robottoken weigert een whitelist breder dan /8 (IPv4) of /32 (IPv6), zoals `0.0.0.0/0` (#243).
- Een boot van een oud-lid op de wachtlijst kan van de wachtlijst af (#176).
- De melding bij "eigenaar onbekend" leest niet meer als een andere eigenaar (#240).
- Een geweigerde foto of nieuwe boot houdt het blok open, met de melding erbij (#208).
- Een lid met de naam "clubboot" komt door export en import van de bezetting (#214).
- Dependabot vindt beide compose-bestanden (#230).

**Bijwerken vanaf 1.0.1** (zie `documentatie/beheer/bijwerken.md`). Er is geen migratie; `docker-compose.yml` en `.env` zijn niet gewijzigd. De grens op de whitelist geldt bij het maken van een token: een bestaand token met een bredere reeks blijft werken tot het verloopt of wordt ingetrokken.

**Bekend, ernst laag:** #226 (Def2 met een hoofdletter in e-boekhouden).

## 1.0.1 (2026-11-11)

Onderhoudsversie na 1.0.0 (milestone "Onderhoud na v1.0.0").

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.0.1`
- `ghcr.io/reinoud/botenloods-integratie:1.0.1`

Ook beschikbaar onder de tags `1.0` en `latest`.

**Gewijzigd sinds 1.0.0**
- Zoeken in leden en boten maakt geen onderscheid meer in accenten: "Bertrand" vindt ook "Bértrand" (#232).
- Een boot met een eigenaar kan weer op "eigenaar onbekend" (#233).
- Op het plaatsscherm linkt de naam van de eigenaar naar het lid (#234).
- Een whitelist van een token met een IPv6-adres met zone-index geeft een melding in plaats van een fout 500 (#231).
- Het voorbeeld voor Traefik gebruikt images op digest, staat onder Dependabot en draait met minder rechten (#230).
- Afhankelijkheden bijgewerkt binnen de wachttijd van 14 dagen (#235).
- Drie wisselvallige E2E-tests hersteld (#172, #217, #213).

**Bijwerken vanaf 1.0.0** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0021 zet de PostgreSQL-extensie `unaccent` aan. Die extensie is vertrouwd; de eigenaar van de database mag haar aanmaken.
- `docker-compose.yml` en `.env` zijn niet gewijzigd. Wie het voorbeeld voor Traefik gebruikt, haalt `documentatie/beheer/voorbeelden/traefik/compose.yml` opnieuw op bij de tag `v1.0.1`.

**Bekend, ernst laag:** #226 (Def2 met een hoofdletter in e-boekhouden).

## 1.0.0 (2026-11-10)

Eerste volledige versie van botenloodsbeheer, na een securityronde (statische analyse door aegis en DAST door probe; verslagen in `werk/security/2026-11-10-*`). Er is geen bevinding met ernst hoog of middel.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:1.0.0`
- `ghcr.io/reinoud/botenloods-integratie:1.0.0`

Ook beschikbaar onder de tags `1.0` en `latest`.

**Nieuw en gewijzigd sinds 0.4.1**
- Een boot heeft een eigenaar, is clubboot of heeft een onbekende eigenaar. Er is een scherm Boten zonder eigenaar, en de API levert clubboten (#204, #207, #212).
- Een clubboot mag ook op een gewone plaats liggen (#205).
- Bezettingsimport: bij een onbekende bootsoort kies je de soort (#202).
- De ledenimport neemt geen nieuw lid op dat al opgezegd is. Bij e-boekhouden wordt een relatie op "opgezegd" zonder opzegdatum overgeslagen (#203, #221).
- Een foto of logo boven 10 MB geeft een melding op het formulier (#190).
- Een lange tokennaam breekt af; het keuzeteken bij Soort is rond (#191).
- uv in de build naar 0.13.5, trivy naar 0.76.1 (#196, #183).

**Bijwerken vanaf 0.4.1** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0019 zet elke bestaande boot zonder lid op clubboot.
- Migratie 0020 verwijdert oud-leden zonder boot (opzegdatum op of vóór de dag van de migratie). De downgrade zet ze niet terug.
- `docker-compose.yml` is gewijzigd: de grens voor foto's en logo in Traefik gaat van 10 naar 25 MB, zodat de applicatie de melding kan geven. Haal het bestand opnieuw op bij de tag `v1.0.0`.
- Geen nieuwe variabelen in `.env`.

**Bekend, ernst laag:** #226 (Def2 met een hoofdletter in e-boekhouden), #230 (voorbeeld van Traefik zonder digest), #231 (IPv6 met zone-index in de whitelist van een token geeft een fout 500).

## 0.4.1 (2026-11-09)

Vierde release van botenloodsbeheer, gelijk aan 0.4.0 plus de zlib-fix (0.4.0 heeft geen images): de rest van het nieuwe ontwerp, de koppeling met e-boekhouden, het logo uploaden in de applicatie en geen contactgegevens van leden meer.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:0.4.1`
- `ghcr.io/reinoud/botenloods-integratie:0.4.1`

Ook beschikbaar onder de tags `0.4` en `latest`.

**Nieuw en gewijzigd**
- Nieuw ontwerp, blokken 2 tot en met 4: openbare plaatspagina, scherm met vrije plaatsen, lijsten met zoeken en filters, log per dag, detail van boot en lid, en toegang en beheer met de passkey eerst (#150 deel 2, #181).
- Integratiecontainer met de ledenbron e-boekhouden; terugschrijven van bootaantallen staat standaard uit tot na de live proef (#178).
- Logo uploaden en verwijderen op Instellingen, zonder herstart; het logo in de installatie vervalt (#186).
- Adres, telefoon en e-mail van leden en het tokenrecht `persoonsgegevens` zijn weg (#180).
- De lidpagina toont geen lijst "Aantal boten per bootsoort" meer (#179).
- Na een mislukte poging staat het wachtwoordblok op Uitnodiging en Profiel open (#188).
- zlib1g in beide images bijgewerkt (CVE-2026-85091, CVE-2026-76844); Trivy stopte daarop de release 0.4.0 (#199).

**Bijwerken vanaf 0.3.0** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0017 zet het logo in de database. Upload een bestaand logo één keer op Instellingen. De downgrade verwijdert een geüpload logo.
- Migratie 0018 verwijdert de contactgegevens van leden en het recht `persoonsgegevens`; een actief token met alleen dat recht wordt ingetrokken. De downgrade zet de gegevens niet terug.
- `docker-compose.yml` is gewijzigd (geen koppeling van `./huisstijl` meer, een router voor `/instellingen/logo`, variabelen voor e-boekhouden): haal hem opnieuw op bij de tag `v0.4.1`.
- Nieuw in `.env`, alleen bij `LEDENBRON=eboekhouden`: `EBOEKHOUDEN_USERNAME`, `EBOEKHOUDEN_CODE1`, `EBOEKHOUDEN_CODE2` en `BOOTAANTALLEN_SCHRIJVEN`. `LOGO_BESTAND` vervalt.

## 0.4.0 (2026-11-09)

**Deze release heeft geen images.** Trivy stopte de workflow op twee meldingen HIGH in zlib1g (#199). Gebruik v0.4.1: dezelfde inhoud plus de fix.

Vierde release van botenloodsbeheer: de rest van het nieuwe ontwerp, de koppeling met e-boekhouden, het logo uploaden in de applicatie en geen contactgegevens van leden meer.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:0.4.0`
- `ghcr.io/reinoud/botenloods-integratie:0.4.0`

Ook beschikbaar onder de tags `0.4` en `latest`.

**Nieuw en gewijzigd**
- Nieuw ontwerp, blokken 2 tot en met 4: openbare plaatspagina, scherm met vrije plaatsen, lijsten met zoeken en filters, log per dag, detail van boot en lid, en toegang en beheer met de passkey eerst (#150 deel 2, #181).
- Integratiecontainer met de ledenbron e-boekhouden; terugschrijven van bootaantallen staat standaard uit tot na de live proef (#178).
- Logo uploaden en verwijderen op Instellingen, zonder herstart; het logo in de installatie vervalt (#186).
- Adres, telefoon en e-mail van leden en het tokenrecht `persoonsgegevens` zijn weg (#180).
- De lidpagina toont geen lijst "Aantal boten per bootsoort" meer (#179).
- Na een mislukte poging staat het wachtwoordblok op Uitnodiging en Profiel open (#188).

**Bijwerken vanaf 0.3.0** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0017 zet het logo in de database. Upload een bestaand logo één keer op Instellingen. De downgrade verwijdert een geüpload logo.
- Migratie 0018 verwijdert de contactgegevens van leden en het recht `persoonsgegevens`; een actief token met alleen dat recht wordt ingetrokken. De downgrade zet de gegevens niet terug.
- `docker-compose.yml` is gewijzigd (geen koppeling van `./huisstijl` meer, een router voor `/instellingen/logo`, variabelen voor e-boekhouden): haal hem opnieuw op bij de tag `v0.4.0`.
- Nieuw in `.env`, alleen bij `LEDENBRON=eboekhouden`: `EBOEKHOUDEN_USERNAME`, `EBOEKHOUDEN_CODE1`, `EBOEKHOUDEN_CODE2` en `BOOTAANTALLEN_SCHRIJVEN`. `LOGO_BESTAND` vervalt.

## 0.3.0 (2026-11-07)

Derde release van botenloodsbeheer: het nieuwe ontwerp in de Dajaks-huisstijl, nieuwe silhouetten in het rekoverzicht en de rekindeling en bezetting als CSV.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:0.3.0`
- `ghcr.io/reinoud/botenloods-integratie:0.3.0`

Ook beschikbaar onder de tags `0.3` en `latest`.

**Nieuw en gewijzigd**
- Dajaks-huisstijl (basis 0.3.0) met Rubik en PT Sans, alleen licht thema. De kleuren zijn niet meer instelbaar; naam en logo blijven dat wel (#150 deel 1).
- Kop en menu in drie groepen (Dagelijks, Registers, Beheer), rekoverzicht dat op een telefoon opzij schuift, plaatspagina in twee kolommen op een groot scherm, indeling met tabellen die op een telefoon kaarten worden (#150 deel 2, blok 1).
- Nieuwe silhouetten in het rekoverzicht: bezet gevuld, vrij alleen een omtrek, ook zonder kleur te onderscheiden (#155).
- Rekindeling als CSV: export, leeg sjabloon en import (#157).
- Bezetting als CSV: export, sjabloon en import met een koppelscherm dat koppelingen onthoudt (#158).
- Compose start niet meer als `docker/db-init.sh` ontbreekt (#156).

**Bijwerken vanaf 0.2.0** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0015 verwijdert de instelbare kleuren; de downgrade zet ze niet terug.
- Migratie 0016 voegt de tabellen voor de bezettingsimport toe; bestaande gegevens veranderen niet.
- `docker-compose.yml` is gewijzigd (lange syntaxis voor `docker/db-init.sh`): haal hem opnieuw op bij de tag `v0.3.0`.
- Geen nieuwe variabelen in `.env`.

## 0.2.0 (2026-11-06)

Tweede release van botenloodsbeheer: de indeling met rek, verdieping en vak, het rekoverzicht, het nieuwe kaartje en een reeks verbeteringen in beveiliging en beheer.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:0.2.0`
- `ghcr.io/reinoud/botenloods-integratie:0.2.0`

Ook beschikbaar onder de tags `0.2` en `latest`.

**Nieuw en gewijzigd**
- Indeling per rek met verdiepingen en vakken, met een bootsoort per verdieping (#80, #83, #94, #110).
- Rekoverzicht met een plaatje per plaats, bezet of vrij, per bootsoort (#87 en vervolg).
- Het kaartje toont de bootsoorten van de plaats, zonder omschrijving van het rek en zonder eigenaar (#143).
- Op de plaatspagina staan alleen boten die passen; een boot zonder plaats is toe te wijzen vanaf de bootpagina (#131, #132).
- Recente inlog voor blokkeren, deblokkeren en verwijderen van beheerders (#12); het recht `leden:importeren` alleen via de CLI (#55, #118).
- Load balancer vóór Traefik via het PROXY protocol (#54); gecodeerde tekens in het pad geweigerd (#127, #133).
- Basisimages op een digest, psycopg met libpq uit Debian (#25, #86, #124).

**Bijwerken vanaf 0.1.0** (zie `documentatie/beheer/bijwerken.md`). Maak eerst een back-up van de database.
- Migratie 0011 verwijdert alle bestaande rekken en plaatsen; boten blijven bestaan, zonder plaats. Bouw de indeling daarna opnieuw op.
- Migraties 0012 tot en met 0014 veranderen geen bestaande gegevens.
- `docker-compose.yml` is gewijzigd (postgres op een digest): haal hem opnieuw op bij de tag `v0.2.0`.
- Geen nieuwe variabelen in `.env`.

**Bekend:** zorg dat `docker/db-init.sh` als bestand op de host staat vóór de eerste start; ontbreekt het, dan maakt Docker er een map van en krijgen de databaserollen geen wachtwoord (#156, herstel in `documentatie/beheer/installatie.md`).

## 0.1.0 (2026-11-03)

Eerste release van botenloodsbeheer: slice 1 tot en met 11 en de restpunten van de securityronde.

**Images** (linux/amd64), gescand met trivy vóór de push:
- `ghcr.io/reinoud/botenloods-app:0.1.0`
- `ghcr.io/reinoud/botenloods-integratie:0.1.0`

Ook beschikbaar onder de tags `0.1` en `latest`. Zie `documentatie/beheer/voorbeelden.md` voor de installatie met deze images.

**Bekend:** psycopg-binary wordt na 2026-11-17 bijgewerkt (#63).
