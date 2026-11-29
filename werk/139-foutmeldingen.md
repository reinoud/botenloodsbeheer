# Inventaris foutmeldingen en invoer (#139)

Datum 2026-11-29. Conclusie: geen wijziging in `app/` nodig. De log krijgt een traceback alleen via een ongevangen uitzondering (Flask, `app/__init__.py:28`) of `logger.exception` (`app/taken/__init__.py:59`). Elders staat geen logaanroep met een uitzondering.

## Per soort uitzondering

| Soort | Waar afgehandeld | In log | Veldwaarde | Actie |
|---|---|---|---|---|
| `Regelfout` (ruim 130 plaatsen) | `web/__init__.py:174` (`uitvoeren`), `beheer.py:104,137,156,175,248,676`, `inloggen.py` (7 blokken), `_of_404` (`beheer.py:34`) | nee, flash of 404 | ja, boot-, rek-, lid- en gebruikersnaam | geen |
| `CsvFout` | `beheer.py:135,173` | nee, naar het scherm | ja, regel en veld | geen |
| `Ongeldig`, `Veiligheidsgrens`, `ImportLoopt` | `api/__init__.py:101-113`, `leden.py:214,286` | nee, JSON 409 of 422 | nee, vaste tekst of tellingen | geen |
| `Geweigerd` | `api/__init__.py:29` | nee | nee | geen |
| `RuntimeError` bij upload (`bezetting_csv.py:138`) | niet afgevangen, wel bewust een 500 | ja | nee, alleen constraintnaam; `from None` en `_details` halen de DETAIL weg | geen |
| `ValueError` van `getal` (`web/__init__.py:55`) | Werkzeug `type=` en `beheer.py:51,66` | nee | ja in de tekst, maar nooit zichtbaar | geen |
| `ValueError` van `date.fromisoformat` | `leden.py:159`, `wachtlijst.py:56`, beide `from None` | nee | nee | geen |
| `ValueError` van `ipaddress` | `tokens.py:64,225` | nee | nee | geen |
| `ConfigFout`, `SeedFout`, `ClickException` | `cli.py`, start van de app | stderr van een CLI-run, niet de JSON-log | nee, operatorinvoer | geen |
| `DataError` of andere databasefout | niet afgevangen; `_JsonLog` haalt de DETAIL weg | ja | zie hieronder | geen |
| Worker (`opschonen.py:113`) | slaat alleen de klassenaam op, `raise` naar `logger.exception` | ja | nee, geen gebruikersinvoer | geen |

## Criterium 1: DataError

De eerste regel van een `DataError` bevat de waarde; `_JsonLog` haalt alleen de DETAIL weg. De waarde bereikt de database niet, omdat elke getypeerde kolom vooraf valideert:

- Datum (`lid_sinds`, `opzegdatum`, `aangemeld_op`): `fromisoformat` met `Ongeldig` of `Regelfout`. `uit_bron_op` komt uit de klok.
- Integer: `getal` begrenst op `INT_MAX`, de `<int:>`-converter ook (`app/__init__.py:21`). `pagina` is begrensd op 100 000.
- Smallint (`verdieping`, `vak`): `indeling._vakken` (regel 62) en `rekindeling_csv.py:96` toetsen het bereik.
- Plaatscode in CSV: `\d{1,2}` met `re.ASCII` vóór `int()` (`bezetting_csv.py:25,214`).
- Keuzes bij de bezettingsimport: alleen waarden uit de eigen lijst (`bezetting_csv.py:161-170`).
- CIDR: `ipaddress` vóór opslag.
- NUL-teken: centraal in `app/__init__.py:75` en in `leden._tekst`.
- Lengte van een tekstkolom geeft "value too long" zonder waarde.

Bestaande tests dekken dit: `test_wachtlijst.py:69`, `test_leden.py:161`, `test_web_beheer.py:474`, `test_indeling_vakken.py`. Het lopende `PendingRollbackError`-punt: elk blok dat een databasefout vangt, doet een rollback (`indeling.py:85,94,133`, `beheerders.py:106`, `bezetting_csv.py:132`, `health.py:28`).

## Criterium 2: raise-regels

Alle 162 `raise`-regels zijn nagelopen. Meldingen met een veldwaarde bestaan alleen als `Regelfout`, `CsvFout` of `ValueError` die niet in de log komen. Ik vond geen route die een `Regelfout` ongevangen laat (`beheer.py:515` roept `boten.boot` aan met een bestaand id).

## Open waarneming (niet opgelost)

Een JSON-lid met een losse surrogaat (`\ud800`) in de naam lijkt een `UnicodeEncodeError` te geven (500, niet 422). De melding noemt alleen dat ene teken. Niet gedraaid; buiten dit issue.
