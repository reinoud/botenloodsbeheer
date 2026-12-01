# Terugblik Sentinel, 2026-12-01, review issue #44 (slot op het lid)

## Wat ging goed

De brief noemde de bekende afwijking (kolomrecht ook voor `botenloods_taken`) en de databasenamen per reviewer. Daardoor kon ik gericht een mutant per recht draaien en zat ik Aegis niet in de weg.

## Wat kon beter

De brief vroeg naar ADR-004 en ADR-015, maar de volledige lijst rechten van `botenloods_taken` staat in ADR-007 §41. Die vond ik pas met een brede zoekopdracht.

## Wat deed ik zelf goed

Drie mutanten, elk op één controle: zonder slot op het lid, zonder recht voor web, zonder recht voor de worker. Daarnaast een ACL-vergelijking van `lid` vóór, op en na de head op een eigen database, en een deadlockanalyse langs alle sloten in `app/domein`.

## Wat heb ik onderweg verbeterd

De migratietest gebruikt de gedeelde database `botenloods_migratie`. In mijn kopie van de conftest heb ik die naam omgeleid naar een eigen database, zodat ik de migratietest kon draaien terwijl Aegis bezig was.

## Wat kan structureel beter

Zet in de opdracht: "Wijzigt een migratie de rechten van een rol, noem dan het document dat de volledige rechtenlijst van die rol bijhoudt (voor `botenloods_taken` ADR-007, `docs/architecture/adr/ADR-007-achtergrondtaken.md`), en werk dat in dezelfde commit bij."

Zet in de opdracht: "Een reviewer die `test_migratie_en_taken.py` naast een ander draait, leidt in zijn kopie van de conftest `nieuwe_database('botenloods_migratie')` om naar een eigen naam."
