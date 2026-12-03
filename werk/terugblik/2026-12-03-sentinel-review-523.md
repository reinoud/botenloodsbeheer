# Terugblik Sentinel, review #523

**Datum:** 2026-12-03
**Taak:** review vóór de commit van issue #523 (WebAuthn-challenge eenmalig), volledige suite en eigen mutanten.

## Wat ging goed

De brief noemde het ontwerp, de mutanten van de regie met hun uitkomst en het commando voor de volledige suite. Daardoor kon ik de suite direct starten en de diff ondertussen lezen. De migratiecontrole (één head, downgrade naar base, `command.check`) zat al in de bestaande suite.

## Wat kon beter

De volledige suite gaf 2 fouten in de bootsoorttests (`uq_bootsoort_naam`). Die komen uit #522 op main en staan los van #523. Een regie-run met alleen de geraakte testbestanden ziet dat niet. Ik verloor tijd met nagaan of de fouten van deze diff kwamen.

## Wat deed je zelf goed

Eigen mutanten naast die van de regie: zonder `on_conflict_do_nothing` (gevangen), zonder bovengrens op de leeftijd (gevangen) en zonder de `commit` in `challenge_gebruiken` (overleeft). Die laatste laat zien dat de test niet bewijst dat de vastlegging het verzoek overleeft.

## Wat verbeterde je onderweg

Een tweede monitor op dezelfde run per ongeluk gestart en meteen gestopt. Een shellvariabele met het composecommando werkte niet in zsh; omgezet naar een functie.

## Wat kan structureel beter

Zet in de opdracht: "Draai vóór een review de volledige suite op main of noem de bekende rode tests, zodat de reviewer een fout van de diff kan scheiden van een fout die al op main staat."
