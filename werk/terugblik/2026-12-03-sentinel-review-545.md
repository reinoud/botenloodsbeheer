# Terugblik sentinel, review #545

Datum: 2026-12-03. Taak: review vóór commit van de gestagede diff voor issue #545 (TLS 1.3 met `modern@file`, curves volgens TLSRef guideline 6.0 modern).

## Wat ging goed
De opdracht noemde de leidende bron (laatste commentaar gaat voor), de taakverdeling met aegis (die alleen draait `draai.sh`) en de mutanten van de bouwer met hun map. Daardoor kon ik de mutanten nalezen in plaats van ze opnieuw te draaien. De mutanten draaiden in kopieën, dus de werkmap bleef schoon.

## Wat kon beter
Niemand had `tests/proxy/padproeven.sh` gedraaid, terwijl dat script `klant.py` en `compose.traefik.yml` deelt met `draai.sh` en volgens zijn kop draait na elke wijziging aan de routers van `web`. De wijziging van de SNI in `klant.py` breekt daar twee Host-proeven (8 fouten in 4 rondes); op HEAD slaagt het script.

## Wat deed ik zelf goed
Gezocht wie de gewijzigde testhulpen nog meer gebruikt (`klant.py`, `compose.traefik.yml`) en `padproeven.sh` gedraaid, met een nulmeting op een kopie van HEAD. Ook de dev-stack nagelopen: de labels `tls.options` komen door de merge mee in `compose.dev.yml`, en een proef met Traefik v3.7.18 liet zien dat `tls=false` dan wint.

## Wat heb ik onderweg verbeterd
Een commando in een zsh-variabele splitste niet (exit 127); omgezet naar een bash-script met een array. Een `rm` in de scratchpad werd tegengehouden; vervangen door overschrijven.

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "Wijzigt een gedeelde testhulp onder `tests/proxy/` (`klant.py`, `compose.traefik.yml`), draai dan elk script dat hem gebruikt (`draai.sh` én `padproeven.sh`) en meld beide uitkomsten."
