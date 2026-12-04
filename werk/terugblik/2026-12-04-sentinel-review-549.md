# Terugblik Sentinel, review #549 (verbindingsadres bij weigering)

Datum: 2026-12-04
Taak: review vóór commit van de gestagede diff voor #549 (`app/__init__.py`, `tests/unit/test_api_proxy.py`). Oordeel: akkoord, met de ADR-regel als bijwerking in dezelfde commit.

## Wat ging goed

De opdracht gaf de mutanten, de reden voor `client.application` en het verbod op de unitsuite mee. Daardoor kon ik direct de broncode in de container lezen in plaats van zelf te reproduceren. De broncode van Werkzeug 3 (ProxyFix, `Request.__init__`) en Gunicorn 26.2.0 (`SyncWorker.handle_request`) bevestigde dat de environ-dict gedeeld is.

## Wat kon beter

De opdracht noemde ADR-013 voor het pad met kop, maar niet dat regel 113 van die ADR het oude gedrag als restrisico beschrijft. Die regel vond ik pas met een grep op `#549`. Zonder die grep was de ADR verouderd gecommit.

## Wat deed ik zelf goed

Ik heb de randgevallen in de bron nagelopen en niet aangenomen: `PROXY_HOPS=0` laat ProxyFix het adres ongemoeid (`_get_real_value` geeft `None`), dus de fix is daar een no-op. Ik zag ook dat `request.remote_addr` bij de constructie van `Request` wordt vastgezet, zodat de wijziging van de environ alleen de toegangslog raakt en niet latere code in hetzelfde verzoek.

## Wat heb ik onderweg zelf verbeterd

Eerst zocht ik `controleer_proxy` in `app/tokens.py`; het staat in `app/domein/tokens.py`. Daarna heb ik met `git grep` gezocht in plaats van op een geraden pad.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: "Zoek met `git grep -n '#<issue>'` in docs/ naar tekst die het oude gedrag beschrijft, en werk die bij in dezelfde commit."
