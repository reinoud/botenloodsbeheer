# Terugblik Sentinel, review #533

Datum: 2026-12-03
Taak: review vóór commit van de gestagede diff voor #533 (masker uitnodigingscode in afwijkende padvormen, `getMessage()` afvangen), plus de volledige unitsuite.

## Wat ging goed
De brief noemde de mutanten met hun uitvoer en de herkomst van de Gunicorn-melding. Daardoor kon ik de dekking toetsen zonder zelf mutanten te bouwen.

## Wat kon beter
De brief noemde niet welke niet-gestagede bestanden er in de werkmap stonden (overlay, reviewregels). Hier waren er geen, maar ik moest het zelf nagaan.

## Wat deed ik zelf goed
De suite als eerste in de achtergrond gestart, en de melding van `InvalidRequestLine` in de testcontainer zelf gecontroleerd (gunicorn 26.2.0) in plaats van op de brief te vertrouwen.

## Wat heb ik onderweg verbeterd
Een `tail` over een glob met `...` in het pad faalde; daarna de volledige paden gebruikt.

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "Er zijn geen niet-gestagede bestanden in de werkmap" of noem ze, zoals de overlay voor reviewbriefs vraagt.
