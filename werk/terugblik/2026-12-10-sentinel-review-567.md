# Terugblik Sentinel, review #567

Datum: 2026-12-10. Taak: review vóór commit van #567 (`shortcut:`-regels voor `zlib1g` en `libzstd1` weg uit `docker/Dockerfile` en `integratie/Dockerfile`).

## Wat ging goed

De opdracht gaf de diff, de acceptatiecriteria, de uitvoer van de regie en de vier toetsvragen. Daardoor kon ik zonder eigen build of testrun oordelen. De logs waren compleet: trivy-exitcode per image, `dpkg-query` per pakket en de eindregel van de unitsuite (1950 geslaagd, 0 overgeslagen).

## Wat kon beter

Het buildscript `trivy.sh` stond in de map met uitvoer. Dat hielp, want zo kon ik zien dat de exitcode van build en scan samen werd gelezen en dat de build `--no-cache` was. Zonder dat script had ik de exitcode in de log moeten aannemen.

## Wat deed je zelf goed

Ik heb de gestagede diff vergeleken met het geëxporteerde bestand (gelijk). Ik heb nagegaan dat `zlib1g` en `libzstd1` al in het basisimage zitten, zodat het weghalen geen pakket verwijdert maar alleen de upgrade overslaat. De imports van `integratie/koppeling` gebruiken alleen de standaardbibliotheek en `zeep`; geen ervan vraagt een Debian-pakket dat nu ontbreekt. Ook heb ik in `images.yml` gecontroleerd dat de release alleen `linux/amd64` bouwt, zodat de scan op amd64 de release dekt.

## Wat heb je onderweg zelf verbeterd

Ik heb de `git grep` op de CVE-nummers verbreed naar de pakketnamen. De resterende treffers staan alleen in `CHANGELOG.md`, `documentatie/beheer/bijwerken.md` en eerdere terugblikken; dat is geschiedenis en hoeft niet mee.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: lever bij een image-review het buildscript mee naast de logs, en noem de platforms die de release bouwt, zodat de reviewer weet welke architectuur de scan moet dekken.
