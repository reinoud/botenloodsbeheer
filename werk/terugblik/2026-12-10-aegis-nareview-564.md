# Terugblik aegis, nareview #564 (Traefik v3.7.20)

**Datum:** 2026-12-10
**Taak:** nareview vóór commit van het verschil tussen 564.diff (v3.7.19) en 564b.diff (v3.7.20). Oordeel: akkoord.

## Wat ging goed

De opdracht was smal en noemde precies wat te toetsen was: digest, cooldown, releasenotes met de TLS-fix, vindplaatsen en tekst. De diff tussen beide diffs was klein en de gestagede diff was gelijk aan 564b.diff. De logs van de regie stonden klaar, zodat ik niets hoefde te draaien.

## Wat kon beter

De opdracht noemde de cooldown zonder de duur. Ik heb de 14 dagen in de overlay opgezocht. Dat kostte één zoekopdracht, maar een reviewer die de overlay niet kent, kan de verkeerde drempel aannemen.

## Wat deed je zelf goed

Ik heb de fix voor de TLS-opties niet alleen in de releasenotes gelezen, maar ook in de codewijziging van de PR (alleen de conflictdetectie in `aggregator.go`) en in het advisory (GHSA-9657-c2gv-wjpj). Daarmee was te zien dat de uitspraak in ADR-013 over een SNI met een punt aan het eind blijft kloppen, en dat onze routers geen conflict hebben omdat ze allemaal `modern@file` gebruiken.

## Wat heb je onderweg zelf verbeterd

Ik controleerde eerst of de gestagede diff gelijk was aan 564b.diff voordat ik het verschil beoordeelde. Zo toetste ik wat echt gecommit wordt en niet alleen het bestand in de scratchpad.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: "De cooldown voor images is 14 dagen (overlay, Security en proxy); noem de bron van de datum."
