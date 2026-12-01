# Terugblik Aegis, security-review #44 (kolomrecht UPDATE (id) op lid)

Datum: 2026-12-01
Taak: securityrisico toetsen van `GRANT UPDATE (id) ON lid` voor `botenloods_web` en `botenloods_taken` (migratie 0024).

## Wat ging goed

De opdracht was smal en noemde de drie vragen. Daardoor bleef de review proportioneel. Een losse proef in psql op een eigen database `bl_test_44a` gaf binnen een minuut bewijs voor alle drie de vragen, zonder de unitsuite of de migratietest te raken.

## Wat kon beter

De opdracht noemde ADR-004, maar de zin die door het recht onnauwkeurig wordt, staat in ADR-012 (r. 14, "web houdt leesrecht op lid") en ADR-009 (r. 19). Die vond ik pas met een zoekopdracht.

## Wat deed ik zelf goed

Eerst de positieve controle: zonder het recht faalt `FOR KEY SHARE` als web, met het recht slaagt het. Daarna per soort verwijzing (boot, beheerder, naamkoppeling) en voor een lid zonder verwijzing getoetst of `id` te wijzigen is, en na de REVOKE de rechten in `information_schema` en het gedrag opnieuw gecontroleerd. Database direct opgeruimd.

## Wat heb ik onderweg zelf verbeterd

Ik wilde eerst de migratieketen in een container draaien. Een minimaal schema met dezelfde verwijzingen was genoeg voor de vraag (rollen zijn clusterbreed) en liet de images en de gedeelde databases met rust.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: "Raakt de wijziging databaserechten, noem dan elke ADR die de rechten van die rol beschrijft (ADR-004, ADR-009, ADR-012, ADR-014), zodat de reviewer de tekst tegen het nieuwe recht kan houden."
