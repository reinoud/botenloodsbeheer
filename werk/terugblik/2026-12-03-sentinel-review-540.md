# Terugblik sentinel, review #540

Datum: 2026-12-03. Taak: review vóór commit van de gestagede diff voor issue #540 (dode code voor de dubbelzinnige bootsoort in de CSV-imports).

## Wat ging goed
De opdracht was compact en volledig: issue, overlayregels, al gedraaide mutant en de suite met commando. De diff was klein en raakte precies de plaatsen uit het issue. De suite (1919 geslaagd, 0 overgeslagen) liep in 7,5 minuut in plaats van de geschatte 18.

## Wat kon beter
De opdracht noemde niet of de regie de mutant per module of samen draaide. Uit "beide opzoekingen" en twee falende tests (elk in een eigen module) volgt dat elke module gedekt is, maar dat moest ik afleiden.

## Wat deed ik zelf goed
De suite eerst in de achtergrond gestart en ondertussen diff, resterende termen, ruff en migratie 0025 nagelopen. Geen eigen mutant gedraaid waar de regie dat al deed.

## Wat heb ik onderweg verbeterd
Mijn eerste grep faalde op zsh-globbing (`--include=*`); opnieuw gedraaid zonder die optie.

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "Noem bij een mutantrun van de regie per mutant welke bestanden gemuteerd zijn en welke tests falen, zodat de reviewer de dekking per module ziet."
