# Terugblik sentinel, review #512

**Datum:** 2026-12-02
**Taak:** review van de gestagede diff voor issue #512 (bidi-tekens en U+2028 in een upload en op het scherm)

## Wat ging goed
De brief noemde de aanroepers, de mutanten van de regie en het gerichte testcommando. Daardoor kon ik direct per kant (Cf en Zl/Zp) een eigen mutant draaien, zonder te zoeken.

## Wat kon beter
De mutantlogs van de regie stonden niet in `regie512/`; alleen de mutantbestanden. Ik heb de mutanten daarom zelf opnieuw gedraaid. De brief noemde ook geen eigen `TEST_DB`, terwijl een tweede reviewer tegelijk liep.

## Wat deed je zelf goed
Per controle twee mutanten (zonder Cf, zonder Zl/Zp), met een eigen testdatabase `bl_test_512s`. Zo bleek dat de nieuwe bidi-regel in `test_rekindeling_csv.py` door beide lagen wordt afgevangen en dus geen van beide alleen bewijst.

## Wat heb je onderweg verbeterd
Na de eerste mutant zag ik dat de rekindelingtest bleef slagen; ik heb toen de indelingmutant op dezelfde regel gedraaid om te zien welke laag hem vangt, in plaats van een gat te melden.

## Wat kan structureel beter
Zet in de opdracht: "Bewaar per mutant het uitvoerbestand in de scratchpad en noem het pad; geef een reviewer die tests draait een eigen `TEST_DB`-naam mee."
