# Terugblik Bedrock, 2026-12-01, issue #44 slot op het lid

## Wat ging goed
De import bleek al `FOR UPDATE` op alle leden te nemen (`app/domein/leden.py`, regel 234). Daardoor volstond het zwakste slot, `FOR KEY SHARE`, zonder wijziging in de import. De racetest hergebruikt `race()` uit `tests/unit/hulp.py`; de mutant zonder slot laat die test falen.

## Wat kon beter
Ik schreef eerst `with_for_update={"key_share": True}`. SQLAlchemy maakt daar `FOR NO KEY UPDATE` van; voor `FOR KEY SHARE` is ook `read=True` nodig. De suite ving dat pas via de seedtest. Ik schreef ook een tweede racetest die alleen Postgres testte, en heb die weer verwijderd.

## Wat deed je zelf goed
Ik controleerde met een mutant op een kopie van `app` in de scratchpad dat de racetest het slot echt afdwingt. Ik zocht na wie `erop_zetten` nog aanroept, en vond zo de seed.

## Wat heb je onderweg zelf verbeterd
Het kolomrecht ging van alleen `botenloods_web` naar ook `botenloods_taken`, want `flask seed` draait als worker en roept `erop_zetten` aan. Dat is een afwijking van de opdracht (zie antwoord), geen vereenvoudiging.

## Wat kan structureel beter in de opdracht of de afspraken
Zet in de opdracht: bij een nieuw rij-slot of recht in een domeinfunctie noem je alle databaserollen die die functie aanroepen (web, api, taken via seed en CLI), niet alleen de rol van de route.
Zet in de opdracht: SQLAlchemy `with_for_update` kent `read` en `key_share`; `FOR KEY SHARE` is `{"read": True, "key_share": True}`.
