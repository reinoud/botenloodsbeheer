# Terugblik Sentinel, review #469

Datum: 2026-11-29. Taak: review vóór commit van fix/469-padproef-api (padproef `/api/v1/%2Fik` op websecure, `wacht()` in klant.py).

## Wat ging goed
De opdracht noemde de afwijking van het issue (404 in plaats van 400), de oorzaak van de eerste mislukte run en de logbestanden. Daardoor kon ik de redenering direct toetsen aan de routerregels in docker-compose.yml en aan beide logs.

## Wat kon beter
De opdracht vroeg of rij 64 van werk/traefik-proeven.md of ADR-013 bijgewerkt moet worden, maar noemde niet op welk entrypoint rij 64 gemeten is. Dat moest ik zelf afleiden.

## Wat deed ik zelf goed
Het gedrag bij een verkeerde poort nagerekend (40 keer 0,5 s, daarna een onafgevangen fout in de echte aanroep) in plaats van het aan te nemen, en padproeven.sh één keer zelf gedraaid.

## Wat heb ik onderweg verbeterd
Eerst de logs van de regie gecontroleerd en pas daarna de eigen run gestart, zodat de run alleen nog als onafhankelijke bevestiging diende.

## Wat kan structureel beter
Zet in de opdracht: noem bij een proefuitkomst altijd het entrypoint (web, websecure of intern), ook in werk/traefik-proeven.md, want dezelfde URL geeft per entrypoint een andere status.
