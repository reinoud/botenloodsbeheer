# Terugblik Sentinel, review #466

Datum: 2026-11-29
Taak: review vóór commit van fix/466-commentaarlengte (commentaarregels in app/ en integratie/ op breedte 100).

## Wat ging goed

De brief noemde scope, buitenscope (E501, docstrings, commentaar achter code) en de ene extra regel. Daardoor was de toets mechanisch: één python3-script op de gestagede inhoud en de diff was genoeg.

## Wat kon beter

De brief vroeg om een betekenischeck, maar niet hoe. Ik heb die mechanisch gedaan (woordreeks per diffblok gelijk), en de markers en opsommingen alleen met het oog nagelopen.

## Wat deed ik zelf goed

Ik telde op de gestagede inhoud (`git show :pad`), niet op de werkmap, en vergeleek per diffblok de woordreeks, de inspringing en of elke regel commentaar is. Zo is "alleen herverdeeld" bewezen en niet geschat.

## Wat heb ik onderweg verbeterd

Ik heb de unitsuite niet opnieuw gedraaid, zoals gevraagd, en de vervanging `r` naar `_` apart gecontroleerd op gebruik van `r` verderop in de functie.

## Wat kan structureel beter

Zet in de opdracht: bij een herverdeling van commentaar met een script toetst de reviewer per diffblok dat de woordreeks gelijk blijft en dat er geen weesregel van één woord of één verwijzing ontstaat.
