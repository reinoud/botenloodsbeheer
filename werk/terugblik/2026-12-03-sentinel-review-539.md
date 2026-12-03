# Terugblik Sentinel, review #539

Datum: 2026-12-03
Taak: review vóór de commit van de aangepaste tests voor bootsoortnamen zonder verschil in hoofdletters (#539).

## Wat ging goed
De brief noemde de bijbehorende code met functienaam en regel. Daardoor was de dekking in vier leesacties te toetsen.

## Wat kon beter
Er staat geen ruff of pyflakes in het systeem-Python en de werkmap heeft geen `.venv`. De lintproef werd een syntaxcontrole met `ast` plus grep op het verwijderde import.

## Wat deed ik zelf goed
Per test nagegaan welke mutant hij doodt (exact zoeken zonder `lower()`), en of de verloren beweringen nog een bereikbaar pad dekken.

## Wat verbeterde ik onderweg
Ik controleerde of `Bootsoort` in test_rekindeling_csv.py nog nodig is (ja, regels 88 en 511) voordat ik een ongebruikt import zou melden.

## Wat kan structureel beter
Zet in de opdracht: "Lint zonder database met `<pad-naar-ruff>` (de projectomgeving), niet met het systeem-Python."
