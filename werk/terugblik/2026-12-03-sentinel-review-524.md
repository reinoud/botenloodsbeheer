# Terugblik sentinel, review #524 (api alleen via Traefik)

Datum: 2026-12-03. Taak: review vóór de commit van de gestagede diff voor #524, met unitsuite, ruff, twee eigen mutanten en een controle van documentatie en ADR's.

## Wat ging goed

- De brief noemde wie de unitsuite draait (sentinel) en wie de proxyproef (aegis). Er was geen botsing op de gedeelde testdatabase.
- De mutanten van de bouwer stonden per naam in de scratchpad, met uitvoer. Zo was in een minuut te zien welke gevallen al gedekt waren en welke ik zelf moest kiezen.
- Het besluitcommentaar in het issue was concreet genoeg om elk criterium als ja of nee te toetsen (404, `hmac.compare_digest`, `/health/`, alleen api, volgorde).

## Wat kon beter

- De mutanten van de bouwer raakten alleen Python. Een mutant op `docker-compose.yml` (het geheim in de gedeelde omgeving) ontbrak; die heb ik zelf gedraaid.
- `commando.txt` van de bouwer noemt per mutant alleen de naam en het bestand, niet de volledige run. De mountwijze moest ik afleiden uit de overlay.

## Wat deed je zelf goed

- De suite als eerste in de achtergrond gestart en de mutanten en de padproef pas daarna gedraaid, omdat de fixture `botenloods_test` opnieuw aanmaakt (overlay, Review).
- Naast de mutanten een proef op de uitzondering `/health/` gedaan: `/health/../api/v1/ik`, `/health/./../api/v1/ik` en `/health//api/v1/ik` zonder kop geven 404. De routering van Werkzeug normaliseert het pad niet, dus de uitzondering geeft geen omweg.
- Elke kopie met een assert gecontroleerd op verschil met het origineel vóór de run.

## Wat heb je onderweg verbeterd

- Eerst wilde ik de proef in `tests/` mounten. Op grond van de overlay heb ik hem op `/scratch` gemount met `-p tests.unit.conftest`, zodat er geen bestand in de werkmap ontstaat.
- Twee wachtlussen tegelijk gestart op dezelfde uitvoer; één was genoeg.

## Wat kan structureel beter in de opdracht

Bij een wijziging die zowel code als compose-labels raakt, dekken de mutanten van de bouwer vaak alleen de code. De regie kan de bouwer vragen om ten minste één mutant per gewijzigd bestandstype.

## Als regel die de regie letterlijk kan overnemen

- Zet in de opdracht: raakt de wijziging naast Python ook `docker-compose.yml` of `compose.*.yml`, dan levert de bouwer ook een mutant op elk van die bestanden, met de test die erop valt.
- Zet in de opdracht: `commando.txt` van een mutantreeks bevat het volledige `docker compose run`-commando met de mount, niet alleen de naam van de mutant.
