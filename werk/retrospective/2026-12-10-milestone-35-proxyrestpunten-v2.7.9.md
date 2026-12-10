# Retrospective milestone 35: proxyrestpunten en release v2.7.9

**Datum:** 2026-12-10
**Issues:** #554, #549, #565, #566; release #560 (v2.7.9)
**Bronnen:** terugblikken in `werk/terugblik/` van 2026-12-04 en 2026-12-10

## Wat ging goed

- De twee fixes waren klein en kregen bij de eerste review akkoord. Mutanten vingen beide fouten.
- Trivy hield de release tegen vóór de E2E, zoals bedoeld. Het herstel (nieuwe digest) kostte een kwartier.
- De release-E2E in een eigen project liep in één keer groen (65 geslaagd) en bewees meteen #554.

## Wat kon beter

- De proefregel voor `draai.sh` vroeg een run tot pytest, ook bij een wijziging in de statische kop. Daardoor week de regie af van de overlay.
- De uitzondering op de cooldown voor het basisimage stond alleen in issues, zodat reviewers hem opnieuw moesten afleiden.
- De pipeline-agent bouwde eerst de dev-stage, omdat `--target app` niet in de opdracht stond.

## Waar de lessen landen

| Les | Landt in |
|---|---|
| Proefregel `draai.sh` gesplitst | Overlay v0.6.71 |
| Tekst met oud gedrag bijwerken bij een fix | Overlay v0.6.71 |
| Buildcommando's en `up` letterlijk in de opdracht voor de release-E2E | Overlay v0.6.72 |
| Nieuwe digest van het basisimage binnen de cooldown bij een trivy-melding | Overlay v0.6.72 |
| Shortcut-regels nalopen bij een nieuwe digest | Overlay v0.6.72, issue #567 |
| Kopje Onderhoud; Actie en criteria bijwerken bij een afwijkend besluit | Overlay v0.6.72 |
| Vervalst adres via `/health/` en bij een 500 | Issue #557 |
| Traefik v3.7.19 met proeven | Issue #564 |
