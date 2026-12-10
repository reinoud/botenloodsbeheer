# Terugblik Sentinel: review #565 (uv 0.13.10)

**Datum:** 2026-12-10
**Taak:** review vóór commit van uv 0.13.8 naar 0.13.10 in `docker/Dockerfile` en de regel in `CHANGELOG.md`, branch `fix/565-uv`. Oordeel: akkoord.

## Wat ging goed

De brief noemde wat de regie al had gedaan (`uv lock --check` op arm64, bouw, unitsuite, trivy) en wat ik moest laten. Daardoor bleef de review bij vier vragen. De digest, de platforms en de annotatie `created` kwamen in één aanroep van `docker buildx imagetools inspect`. De releasenotes van 0.13.9 en 0.13.10 kwamen met `gh release view` direct uit astral-sh/uv.

## Wat kon beter

De tekst van #565 noemt onder Actie nog "#563 mergen" en de releasenotes tot 0.13.13. Het besluit in het commentaar zegt 0.13.10. De issuetekst en het besluit lopen dus uiteen. In de CHANGELOG staat de uv-regel onder het kopje **Bijgewerkt**. Eerdere versies gebruiken voor dezelfde soort wijziging **Onderhoud** (2.7.1, #447 en #448).

## Wat deed ik zelf goed

Ik keek of v2.7.9 al getagd of gepubliceerd is, voordat ik de regel in de sectie van 2.7.9 goedkeurde. Dat is niet zo. Ik las de GHSA die 0.13.10 oplost (GHSA-vjvj-3m3f-fgmm, ernst laag) om te weten of de CHANGELOG die moet noemen.

## Wat heb ik onderweg zelf verbeterd

Eerst zocht ik alleen op `0.13.8`. Daarna zocht ik ook op `setup-uv`, `astral` en `0.13.` buiten de CHANGELOG, om een pin in CI of een tweede Dockerfile uit te sluiten. Alleen `docker/Dockerfile:2` noemt uv.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: werk bij een afwijkend besluit ook de secties Actie en Acceptatiecriteria van het issue bij, niet alleen het commentaar, en noem in de CHANGELOG voor versie-updates van gereedschap het kopje **Onderhoud**.
