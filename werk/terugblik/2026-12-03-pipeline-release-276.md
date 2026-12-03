# Terugblik pipeline, releasecontrole v2.7.6 (#530), 2026-12-03

## Wat ging goed
Alle stappen liepen in één keer: unitsuite 1907 geslaagd, trivy nul meldingen voor app, integratie en vangnet, E2E 65 geslaagd met de vier vangnetfasen, `down -v` zonder resten. Van start tot het tokenbewijs duurde het 45 minuten. De Time Machine-backup stond bij de start stil en begon pas om 09:21, toen de builds al klaar waren.

## Wat kon beter
De integratie kwam uit de buildcache (aangemaakt 2026-12-01). Dat klopt, want `integratie/` is sinds v2.7.5 niet gewijzigd, maar het vraagt elke release dezelfde controle. Het E2E-image is ouder dan de commit die `tests/e2e/requirements.txt` het laatst wijzigde (ecdb5c7); pas met `pip freeze` in het image bleek dat de versies kloppen. In `secrets/` staan nog `api_token.pl456b` en `api_token.pl456c` van eerdere runs; die heb ik laten staan.

## Wat deed ik zelf goed
Hosttoestand opnieuw vastgelegd. Na de native build de hash van de vier gewijzigde app-bestanden in het image vergeleken met de werkmap. De trivy-uitkomst met een script geteld over alle 46 doelen, niet alleen op de exitcode. De E2E pas gestart na de unitsuite en trivy.

## Wat heb ik onderweg verbeterd
Een gedeeld `env.sh` naast de drie stapscripts, zodat `up`, `draai.sh` en `logs` plus `down -v` zeker dezelfde projectvariabelen gebruiken.

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "Controleer vóór de E2E met `pip freeze` in `botenloods-e2e` dat de versies gelijk zijn aan `tests/e2e/requirements.txt`; de aanmaakdatum van het image zegt daar niets over."
