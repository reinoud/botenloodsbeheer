# Terugblik pipeline, releasecontrole v2.7.7 (#544), 2026-12-03

## Wat ging goed
Alle stappen liepen in één keer op cfe2946: unitsuite 1919 geslaagd, 0 mislukt, 0 overgeslagen; trivy 0 meldingen voor app, integratie en vangnet; E2E 65 geslaagd (61 testfuncties plus de vier vangnetfasen), 0 mislukt, 0 overgeslagen; `down -v` zonder resten. De builds en trivy draaiden naast de unitsuite; de suite was in 9 minuten klaar.

## Wat kon beter
Om 14:14 startte een Time Machine-backup, vlak nadat de builds klaar waren. De E2E moest daarop wachten (tot 14:21), dus de E2E begon later dan nodig. Het tokenbestand `secrets/api_token.pl544` staat nog (de hook houdt `rm` tegen), naast `api_token.pl456b` en `api_token.pl456c`. De 404 van 12:00:56 in de dev-integratie is niet bewezen te verklaren; ik kon alleen vaststellen dat er geen 401 is sinds de laatste start.

## Wat deed ik zelf goed
Hosttoestand voor de start vastgelegd (geen backup, netstroom, klep open) en opnieuw voor de E2E toen de backup liep. Trivy telde ik uit JSON over alle doelen (2 per image), niet alleen op de exitcode. `pip freeze` in `botenloods-e2e` naast `requirements.txt` gelegd. Pytest-samenvattingen met een script geteld (32 runs). Het tijdstip van `down -v` in UTC vastgelegd en daarna gewacht tot twee minuten erna voor de leesquery.

## Wat verbeterde ik onderweg
Een gedeeld `env.sh` met losse stapscripts (`up.sh`, `draai.sh`, `scan.sh`), zoals in de vorige terugblik; `compose logs` en `down -v` gebruiken zo dezelfde variabelen. De leesquery op `token.laatst_gebruikt_op` heb ik aangevuld met de regel in het api-log van de dev-stack (`GET /api/v1/leden/importverzoek` 200 om 14:55:13 CET), omdat de integratie na een geslaagde poll niets logt.

## Wat kan structureel beter
Een log van `integratie` bewijst alleen een import of een fout; een gewone poll staat alleen in het api-log. Een 404 tijdens een herlaad van de dev-api laat de integratie een uur wachten zonder nieuwe regel.

## Als letterlijke regel voor de volgende brief
Zet in de opdracht: "Start de builds en trivy pas als `tmutil status` Running = 0 geeft, en controleer dat opnieuw vlak vóór `up`; een backup kan midden in de run beginnen. Bewijs dat de dev-integratie werkt: de leesquery op `token.laatst_gebruikt_op` plus een regel `GET /api/v1/leden/importverzoek` 200 in het log van `api` na het opruimen."
