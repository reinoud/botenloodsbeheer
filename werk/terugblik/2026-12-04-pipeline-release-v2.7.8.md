# Terugblik pipeline, releasecontrole v2.7.8 (#553), 2026-12-04

## Wat ging goed
Alle fasen liepen op ea29e48. Unitsuite: 1948 geslaagd, 0 mislukt, 0 overgeslagen, in 7 minuten. Trivy (amd64, `--no-cache`): app, integratie en vangnet 0 meldingen CRITICAL of HIGH met oplossing. E2E in pl553b: 65 geslaagd, 0 mislukt, 0 overgeslagen (61 testfuncties plus de vier vangnetfasen, elk 1 geslaagd). `down -v` zonder resten, tokenbestand van pl553b verwijderd. Na elke fase stond de uitkomst direct als commentaar op #553, zodat een herstart niets meer kon wissen.

## Wat kon beter
Bij de start liep een Time Machine-backup op 17%. Het wachten kostte anderhalf uur (00:15 tot 01:42). De unitsuite liep in die tijd al. De eerste start van `draai.sh` stopte vóór de eerste test op de nieuwe controle uit #524 (regel 44). Die zoekt naar de router `botenloods-api`, maar met `INSTALLATIE` van een eigen project heet de router `pl553b-api`. De fout zat er dus al in sinds #524 en valt alleen op bij een release-E2E in een eigen project.

## Wat deed ik zelf goed
De fout in `draai.sh` eerst met `docker compose config` bevestigd (de router heet `pl553b-api`) en de in het geheugen aangepaste regel met `diff` laten zien voordat ik opnieuw startte, volgens overlay #484. Vier builds met `--no-cache` in één minuut vond ik verdacht; het buildlog bevestigde dat elke RUN-stap echt draaide en alleen de basisimages uit de cache kwamen. Trivy geteld uit JSON over alle doelen, de E2E-aantallen met een script uit 32 pytest-samenvattingen.

## Wat verbeterde ik onderweg
De native images heb ik ook met `--no-cache` uit `git archive` gebouwd. Zo was de vraag naar de aanmaakdatum van een gecachet image (overlay #398) niet meer nodig. De toestand van de dev-integratie heb ik vóór de run vastgelegd. Daardoor is de regel `Import mislukt (URLError)` van 23:46 CET aantoonbaar van vóór de run: hij kwam één seconde na de start na de herstart van de Mac.

## Wat kan structureel beter
`draai.sh` regel 44 hoort `${INSTALLATIE:-botenloods}` te gebruiken in plaats van de vaste naam `botenloods`; daar hoort een issue bij. Een nieuwe controle in `draai.sh` die namen uit compose leest, is bij de review alleen op de dev-stack geproefd. Op de tokenbestanden `api_token.pl456b`, `api_token.pl456c` en `api_token.pl544` uit eerdere runs moet de regie nog beslissen. De images `botenloods-app:pl553b`, `botenloods-integratie:pl553b` en de tags `trivy553b-amd64` staan nog lokaal.

Zet in de opdracht: "Een wijziging aan `tests/e2e/draai.sh` wordt vóór de merge ook geproefd met `INSTALLATIE`, `COMPOSE_PROJECT_NAME` en `DRAAI_OVERRIDE=tests/e2e/compose.release.yml` van een eigen project, minstens tot de eerste pytest-run; een vaste naam `botenloods` in een grep op `docker compose config` faalt anders pas bij de release."
