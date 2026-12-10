# Terugblik sentinel: review digest python:3.14-slim (issue #566)

Datum: 2026-12-10. Taak: review vóór commit van de nieuwe digest van `python:3.14-slim` in `docker/Dockerfile` en `integratie/Dockerfile`, plus de CHANGELOG-regel. Oordeel: akkoord.

## Wat ging goed

De brief scheidde het te toetsen deel (`566.diff`) van het al goedgekeurde uv-deel en zei welke controles de regie zelf al deed of nog draaide. Daardoor hoefde ik niets dubbel te doen. `docker buildx imagetools inspect` bevestigde in één aanroep de index, de platforms amd64 en arm64/v8, de Python-versie 3.14.11 en de bouwdatum 2026-12-08.

## Wat kon beter

`docker run` op de index-digest faalde met "cannot overwrite digest", waarschijnlijk omdat de regie hetzelfde image op dat moment ophaalde. Via de digest van het amd64-manifest werkte het wel. De brief noemde niet dat de host het image tegelijk binnenhaalde.

## Wat deed je zelf goed

Ik keek verder dan de drie vragen naar wat de nieuwe digest nog meer verandert. In de amd64-variant staan `zlib1g` en `libzstd1` op deb13u1. Daarmee is de voorwaarde van de `shortcut:`-regel in `docker/Dockerfile:13` en `integratie/Dockerfile:26` vervuld.

## Wat heb je onderweg zelf verbeterd

Na de mislukte `docker run` stapte ik over op de manifestdigest van amd64 in plaats van het lokale image te verwijderen of opnieuw op te halen. Zo verstoorde ik de lopende build van de regie niet.

## Wat kan structureel beter in de opdracht of de afspraken

De uitzondering op de cooldown voor een beveiligingsupdate van het officiële basisimage staat alleen in issues (#124, #566) en niet in de overlay. Elke reviewer moet hem dus opnieuw afleiden.

Zet in de opdracht: controleer bij een nieuwe digest van het basisimage of een `shortcut:`-regel in de Dockerfiles nu weg kan, en meld dat als restpunt.
