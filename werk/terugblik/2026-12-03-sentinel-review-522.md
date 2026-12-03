# Terugblik: review #522, bootsoortnaam uniek zonder hoofdletters

Datum: 2026-12-03. Taak: review van de gestagede diff op fix/522-bootsoort-lower (Sentinel).

## Wat ging goed
De brief noemde de criteria, het patroon (`uq_rek_naam`, migratie 0011), de mutant van de regie en het exacte testcommando. Daardoor was de review in een paar stappen klaar: 61 geslaagd, 0 overgeslagen, eigen database bl_test_522s, daarna verwijderd.

## Wat kon beter
De brief gaf geen manier om een mutant in de app-code te draaien zonder de worktree te wijzigen. Ik heb het gemuteerde bestand extra over `/app/app/domein/indeling.py` gemount; dat werkte, maar moest ik zelf uitzoeken.

## Wat deed ik zelf goed
Een tweede mutant gedraaid die de mutant van de regie aanvult: de oude constraintnaam in `_flush_soortnaam` laat 2 tests falen. Zo is ook de vertaling naar een Regelfout gedekt, niet alleen de index.

## Wat verbeterde ik onderweg
Met `grep` gecontroleerd dat de conftest-kopie echt `bl_test_522s` gebruikt voordat ik iets draaide, en `-rs` aan pytest meegegeven om overgeslagen tests zichtbaar te maken.

## Wat kan structureel beter
Zet in de opdracht: "Een mutant in app-code draai je door het gemuteerde bestand uit je scratchpad extra read-only te mounten met `-v <kopie>:/app/app/<pad>:ro`; wijzig de worktree niet."
