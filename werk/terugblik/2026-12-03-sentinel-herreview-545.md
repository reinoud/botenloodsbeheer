# Terugblik Sentinel, herreview #545

**Datum:** 2026-12-03
**Taak:** herreview van het herstel in `tests/proxy/klant.py` (SNI) en twee documentatiewijzigingen, met één mutant op `padproeven.sh`.

## Wat ging goed

De opdracht noemde het eerdere punt, de logs van de regie en de vorm van de mutant. Daardoor kon ik de uitvoer van de regie in een paar regels nalopen (138 OK, alle vier Host-varianten in alle vier rondes) en hoefde ik `padproeven.sh` niet zelf opnieuw te draaien.

## Wat kon beter

De opdracht zei dat de eerdere versie `server_hostname=DOMEIN` zette; de gestagede diff toont tegen HEAD `server_hostname=host` (het IP-adres uit `DOEL`, dus zonder SNI). Beide kloppen, maar de lezer van de diff moet zelf ontdekken dat er twee oude vormen zijn. De mutant op HEAD (geen SNI) heb ik niet gedraaid; die viel buiten de opdracht.

## Wat deed ik zelf goed

De kopie kwam uit de gestagede index (`git checkout-index -a --prefix=`), niet uit de werkmap. Zo toetst de mutant precies wat gecommit wordt, en de uitvoerbit op `docker/db-init.sh` bleef staan. De mutant ging met python3 en een assert dat de vervanging één keer raakte. Vóór de run legde ik de stand van containers, netwerken en volumes vast om resten te kunnen vergelijken.

## Wat heb ik onderweg verbeterd

Ik zocht eerst alle waarden van `DOMEIN` in `tests/` op, in plaats van alleen de Host-varianten uit de opdracht te toetsen. Zo staat vast dat geen script een IPv6-letterlijke of een andere vorm met dubbele punt gebruikt.

## Wat kan structureel beter in de opdracht

Zet in de opdracht: "Noem bij een herstel dat een eerdere tussenversie vervangt zowel de regel in HEAD als de regel uit de afgekeurde versie, en zeg welke van de twee de mutant terugzet."
