# Terugblik pipeline, releasecontrole v2.7.5 (#516), 2026-12-02

## Wat ging goed
Alle stappen liepen in één keer en zonder herhaling: unitsuite 1902 geslaagd, trivy nul voor app, integratie en vangnet, E2E 65 geslaagd met de vier vangnetfasen, `down -v` zonder resten. De stakeholder bevestigde `up` en `down -v` direct, dus de hook hield niets op.

## Wat kon beter
Om 17:31 liep er opnieuw een Time Machine-backup, terwijl de brief "klaar om 08:32" noemde. De builds wachtten 25 minuten. De unitsuite draaide in die tijd al, dus er ging weinig verloren.

## Wat deed ik zelf goed
Hosttoestand opnieuw vastgelegd in plaats van de waarde uit de brief over te nemen. Na de native build met de hash van de twee gewijzigde bestanden gecontroleerd dat het image de releasecode bevat, en voor de integratie uit de cache de aanmaakdatum en `git log v2.7.4..4bc4f83 -- integratie/` vastgelegd. De E2E pas na trivy gestart.

## Wat heb ik onderweg verbeterd
De stappen `up`, `draai.sh` en `logs` plus `down -v` in drie losse scripts gezet, zodat de stakeholder elke prompt van Blast Radius apart kon bevestigen (les uit #506).

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "De hosttoestand uit de brief is een momentopname; leg hem bij de start opnieuw vast en reken op een backup die binnen het uur opnieuw start."
