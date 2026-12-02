# Terugblik Sentinel, review #519

Datum: 2026-12-02
Taak: review vóór de commit van #519 (naam van de vereniging weigert stuur- en bidi-tekens).

## Wat ging goed

De brief was compact en noemde de overlayregels voor testdatabase en mutant. De gerichte test en een eigen schermtest liepen in enkele seconden. De eigen mutant (controle pas na de commit) faalt op de bestaande controle "niets opgeslagen" (regel 313); de schermtest vangt hem ook.

## Wat kon beter

Mijn eerste run combineerde een testbestand uit `tests/unit` met `-p tests.unit.conftest` in één pytest-aanroep. Dat geeft "Plugin already registered". Daarna draaide ik ze los. Ook stond de databasegebruiker niet in de brief; `postgres` bestaat niet, het is `botenloods`.

## Wat deed je zelf goed

Een mutant gekozen die de controle niet weghaalt maar verplaatst (na de commit), zodat hij iets anders toetst dan de mutant van de regie. De werkmap bleef ongewijzigd en de database `bl_test_519s` is verwijderd.

## Wat heb je onderweg verbeterd

Het pytest-commando gesplitst in een run voor de suitetest en een run voor de scratchpadtest, in een bash-script in de scratchpad (zsh splitst een variabele niet in woorden).

## Wat kan structureel beter in de opdracht

Zet in de opdracht: draai een test uit `tests/unit` en een eigen test uit `/scratch` in twee aparte pytest-aanroepen; `-p tests.unit.conftest` samen met een bestand uit `tests/unit` faalt. Verwijder de testdatabase met `psql -U botenloods -d botenloods`.
