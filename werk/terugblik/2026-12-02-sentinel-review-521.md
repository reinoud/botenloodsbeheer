# Terugblik Sentinel, review #521

Datum: 2026-12-02
Taak: review vóór de commit van fix/521-code-in-log (code van een uitnodiging uit de applicatielog)

## Wat ging goed
De brief noemde het leidende issue, de toegangslog als vergelijking, het compose-commando en de naam van de testdatabase. Daardoor was de review in een paar stappen rond.

## Wat kon beter
Het opruimen van de testdatabase liep eerst mis: ik gebruikte de rol `postgres`, terwijl de overlay (regel 417 en 480) `botenloods` noemt. Een gecombineerd commando met `rm -rf` van de mutantkopie bleef tien minuten hangen in Blast Radius en is niet uitgevoerd. De kopie van `app` staat nog in `scratchpad/sentinel521a/app`.

## Wat deed ik zelf goed
Naast de mutant van de regie draaide ik een tweede mutant (één teken maskeren in plaats van de hele code). Die valt alleen op de eerste assert van de test; de tweede assert zou hem missen. Daarnaast heb ik de regex losgetoetst op alle vier routes, met GET en POST, en op een bericht zonder uitnodiging.

## Wat heb ik onderweg verbeterd
Ik heb het opruimen gesplitst: de database met een apart commando weggegooid, de map in de scratchpad laten staan.

## Wat kan structureel beter in de opdracht
Zet in de opdracht: "Verwijder je testdatabase met `docker compose exec -T db psql -U botenloods -d botenloods -c 'DROP DATABASE IF EXISTS <naam> WITH (FORCE)'`, en zet `rm -rf` in de scratchpad niet in hetzelfde commando."
