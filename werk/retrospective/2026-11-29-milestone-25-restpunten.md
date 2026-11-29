# Retrospective milestone 25

Datum: 2026-11-29. Milestone 25 "Restpunten lengte, padproef en foutmeldingen" is gesloten zonder release, want er wijzigde geen code onder `app/` die gedrag raakt (#466, #469, #139; overlaydeel van #461). Input: de terugblikken van 2026-11-29 in `werk/terugblik/`.

## Wat werkte

- Elk issue kreeg in één ronde akkoord; er was geen tweede review nodig.
- De proef van #469 liet zien dat de verwachting in het issue niet klopte: op websecure geeft `/api/v1/%2Fik` 404, geen 400, omdat het pad geen router heeft. De proef legt nu de echte uitkomst vast.
- De eerste run van `padproeven.sh` vond een fout die sinds #454 in `klant.py` zat (een geweigerde verbinding van een startende Traefik). Die is meteen opgelost, omdat hij het criterium van #469 blokkeerde.
- #139 eindigde zonder codewijziging, met een inventaris per soort uitzondering. De regie controleerde de twee dragende beweringen zelf.

## Wat beter kan

- `gh` stond niet in het PATH van de sessieshell (`/opt/homebrew/bin`). Dat kostte bij de start een paar rondes.
- Het overlaydeel van #461 stond al in de overlay sinds de lessen bij #461 en #472. Het voorstel had dat vooraf kunnen zien.
- Het voorstel voor #469 nam de verwachting van het issue over (400 met de opties aan) zonder het entrypoint te noemen.

## Waar de lessen landen

- Overlay v0.6.50: bestaande tests noemen bij een nalooponderzoek, de woordreeks toetsen na een herverdeling van commentaar, het entrypoint bij elke proefuitkomst.
- Geheugen: `gh` staat in `/opt/homebrew/bin`.
- Issues: #478 (losse surrogaat in een lidnaam lijkt een 500 te geven), #461 (blijft open tot drie release-E2E's zonder hapering; uit de milestone gehaald).
