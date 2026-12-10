# Terugblik Pipeline, release-E2E v2.7.9

Datum: 2026-12-10. Taak: release-E2E in project pl560 vanaf releasecommit 0ca3cd7 (#560).

## Wat ging goed

- Alle fasen in één run: images, stack, 65 geslaagd, 0 mislukt, 0 overgeslagen, opruimen, dev-integratie zonder 401.
- `draai.sh` kwam in een eigen project met `INSTALLATIE=pl560` tot de eerste pytest-run zonder aanpassing (#554).
- De overlay-sectie E2E was volledig genoeg om zonder vragen te starten.

## Wat kon beter

- Eerste buildcommando zonder `--target app` en zonder `--platform`: de Dockerfile eindigt op de dev-stage, dus het image `botenloods-app:pl560` was eerst het dev-image (337 MB). Ik zag dat aan de grootte en bouwde opnieuw; kostte enkele minuten.
- Een build in een achtergrondsubshell gestart voordat ik de build-opties had gecontroleerd.
- Mijn zsh-functie met `$C` als string werkte niet (geen woordsplitsing); logs moesten opnieuw.

## Wat deed je zelf goed

- Controle van de afmeting en architectuur van beide images na de bouw, voor `up`.
- Hosttoestand, dev-integratiebasislijn (tokens, nul regels `mislukt`/`401` sinds laatste start) vooraf vastgelegd, en logs plus `docker inspect` bewaard vóór `down -v`.
- Aantallen met een script uit de pytest-regels geteld en vergeleken met het aantal testfuncties (61 plus 4 vangnetfasen).

## Wat heb je onderweg zelf verbeterd

- Het fout gebouwde image vervangen door een build met `--target app --platform linux/arm64 --no-cache`.
- Compose-aanroep als shellfunctie of vaste regel in plaats van een variabele.

## Wat kan structureel beter in de opdracht of de afspraken

- Zet in de opdracht: "Bouw het app-image met `docker build --no-cache --platform linux/arm64 --target app -f docker/Dockerfile -t botenloods-app:<tag> .` en het integratie-image met `docker build --no-cache --platform linux/arm64 -f integratie/Dockerfile -t botenloods-integratie:<tag> integratie`; zonder `--target app` bouwt de Dockerfile de dev-stage."
- Zet in de overlay (E2E): het exacte `up`-commando en de omgevingsvariabelen als vast blok, zodat een agent ze niet hoeft af te leiden: `COMPOSE_PROJECT_NAME`, `KOPPELNET`, `INSTALLATIE`, `DRAAI_OVERRIDE`, `RELEASE_TAG`, `API_TOKEN_BESTAND`, daarna `docker compose -f docker-compose.yml -f compose.dev.yml -f $DRAAI_OVERRIDE up -d --no-build --wait`.
- Zet in de opdracht: "Wacht op een run van meer dan tien minuten met lussen van maximaal 170 seconden; een foreground-aanroep gaat na 180 seconden naar de achtergrond."
