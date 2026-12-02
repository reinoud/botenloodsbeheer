# Herbeoordeling waivers #103

Datum: 2026-12-02. Opgesteld door aegis op main `b3b5c70`. Bron voor de stand is de code; het issue geeft het oorspronkelijke risico. Alleen statische review, plus één leesscript op de lokale stack. De stakeholder beslist.

## #5 Uitnodigingscode in de foutlog

Het risico bestaat nog, maar alleen in de log van Flask. Het deel over Nginx is vervallen: de toegangslog van Gunicorn maskeert de code (`app/toegangslog.py:20-21`), de routers van `web` loggen niets in Traefik (`docker-compose.yml:108`, `:130`) en de voorbeeld-Traefik heeft geen accesslog en het standaardniveau ERROR (`documentatie/beheer/voorbeelden/traefik/compose.yml:28-59`). Bij een 500 schrijft Flask 3.1.3 `Exception on <request.path>` en `_JsonLog` neemt dat ongewijzigd over (`app/__init__.py:28-31`). Dat pad bevat de code. Gunicorn logt de URI alleen bij een fout die buiten Flask valt (`gunicorn/workers/base.py:264-266`). ADR-013 regel 109 zegt hetzelfde.

Advies: oplossen. In `_JsonLog.format` het bericht maskeren met `re.sub(r"/uitnodiging/[^/ ]+", "/uitnodiging/...", ...)`, ongeveer 3 regels plus een unittest van ongeveer 10 regels.

## #6 WebAuthn-challenge in een ondertekende cookie

Het risico bestaat ongewijzigd. De challenge staat in de sessiecookie en `session.pop` maakt alleen de nieuwe cookie leeg; een oude kopie blijft 12 uur geldig (`app/web/inloggen.py:37-45`, `app/config.py:122`). De tellercontrole (`app/domein/beheerders.py:362`) helpt niet bij gesynchroniseerde passkeys, die teller 0 geven. Misbruik vraagt nog steeds een onderschepte assertion, dus een aanval op TLS. TLS eindigt nu in Traefik met Let's Encrypt; dat verandert het risico niet.

Advies: waiver verlengen tot 2027-10-31. Echt eenmalig maken vraagt opslag van gebruikte challenges op de server, met een migratie (ongeveer 30 regels). Een tijdslimiet van 5 minuten op de challenge (ongeveer 4 regels plus test) verkleint het venster, maar sluit het niet.

## #20 Whitelist omzeilen door Traefik over te slaan

Het risico bestaat nog; alleen de proxy heet nu Traefik. `ProxyFix` vertrouwt de kop van elke directe peer (`app/__init__.py:63`) en de whitelist toetst dat adres (`app/domein/tokens.py:224-229`). `web` en `api` staan samen op `achterkant` en `voorkant` (`docker-compose.yml:79`, `:151`); ook `migrate` en `worker` bereiken `api` (`:62`, `:189`). Wie `web` overneemt, heeft al schrijfrecht op `token`. De integratiecontainer staat alleen op `koppeling` en `buiten` (`:223`) en kan niet om Traefik heen. ADR-005 regel 20 en ADR-013 regel 56 beschrijven de grens correct.

Advies: waiver verlengen tot 2027-10-31. Oplossen kan met een geheime kop die Traefik zet en `api` eist: ongeveer 25 regels, met geheimbeheer en een test.

## #50 Bootnaam in jongere logregels

Het risico bestaat ongewijzigd en hangt niet af van de hosting. `boot.aangemaakt` en `boot.verwijderd` bewaren de naam (`app/domein/boten.py:107`, `:220`); de opschoning verwijdert alleen logregels ouder dan 5 jaar (`app/domein/opschonen.py:44-45`). Het contract Bewaartermijn blijft gerespecteerd.

Advies: waiver verlengen tot 2027-10-31. Het risico verandert alleen als ADR-006 verandert.

## #57 Bootsoorten die alleen in hoofdletters verschillen

Het risico bestaat nog. `bootsoort.naam` heeft een unieke index die op hoofdletters let (`app/models.py:175`); de `shortcut:` staat er nog (`app/domein/indeling.py:136-139`). Voor `rek` bestaat het patroon al: `uq_rek_naam` op `lower(naam)` (`app/models.py:163`, `migrations/versions/0011_indeling_rek_verdieping_vak.py:37`).

Advies: oplossen. Een migratie met een index op `lower(naam)`, de modelregel en de naam van de constraint in `indeling.py`: ongeveer 20 regels plus een racetest. De migratie faalt als er al dubbele namen staan; controleer dat eerst.

## #384 Menuknop te laag in oudere browsers

Het risico bestaat nog en is alleen visueel. De algemene `details { margin-top }` (`app/web/static/stijl.css:31`) wordt alleen onder 56.25rem opgeheven (`:65`); het menu opent op een breed scherm alleen met `::details-content` (`app/web/static/dj/dj-components.css:269-272`). Het aandeel browsers zonder die selector daalt vanzelf.

Advies: waiver verlengen tot 2027-10-31. Herstel is ongeveer 2 regels CSS, maar het criterium vraagt een byte-identieke kop op 1100 px en een test.

## Aanvulling: Cf, Zl en Zp in bestaande namen

De controle blijft nodig vóór de eerste uitrol in productie. Sinds #512 weigert de export een naam met zo'n teken (`app/domein/bezetting_csv.py:73`) en weigert de import zo'n veld (`app/domein/csvbestand.py:104`, `app/domein/indeling.py:37-40`). PostgreSQL kent geen Unicode-categorie in een regex, dus de controle is een leesscript in de container `web` met `unicodedata`. Het staat in `/private/tmp/claude-502/-Users-reinoud-git-botenloods/a4283d05-9599-41fb-92a6-3ca519fb80b8/scratchpad/aegis-103/tekens.py` (tijdelijk; de regie neemt het over), leest `rek.naam`, `rek.omschrijving`, `boot.naam` en `bootsoort.naam`, en gaf op de lokale stack geen treffers. Het is niet op productie gedraaid. De export toetst ook de naam van de eigenaar; ledennamen van vóór #498 kunnen nog zo'n teken bevatten.

## Overzicht

| Nr | Titel | Stand nu | Advies |
|----|-------|----------|--------|
| #5 | Uitnodigingscode in foutlog | Nginx vervallen; log van Flask bij 500 bestaat nog | Oplossen, ±3 regels plus test |
| #6 | Challenge in ondertekende cookie | Ongewijzigd | Verlengen tot 2027-10-31 |
| #20 | Whitelist omzeilen via interne netwerken | Ongewijzigd, nu met Traefik | Verlengen tot 2027-10-31 |
| #50 | Bootnaam in jongere logregels | Ongewijzigd | Verlengen tot 2027-10-31 |
| #57 | Bootsoorten in hoofdletters | Ongewijzigd, patroon van `rek` bruikbaar | Oplossen, ±20 regels plus racetest |
| #384 | Menuknop oudere browsers | Ongewijzigd, aandeel daalt | Verlengen tot 2027-10-31 |
| Aanvulling | Cf, Zl en Zp in namen | Niet op productie gedraaid | Script draaien vóór de eerste uitrol |
