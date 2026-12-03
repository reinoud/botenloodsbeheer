# Terugblik Sentinel, review #525

**Datum:** 2026-12-03
**Taak:** review vóór de commit van #525 (logregels van een oud-lid en zijn boten mee opschonen)

## Wat ging goed

De brief noemde de vier ontwerpkeuzes, de mutanten van de regie en het testcommando. Daardoor kon ik gericht toetsen. Alle aanroepen van `log.schrijf` waren met één grep te overzien: elke regel met een bootnaam draagt `boot:<id>`.

## Wat kon beter

Een extra testbestand in `tests/unit/` mounten lukt niet: de map is in de container alleen-lezen. Ik moest een kopie van `test_opschonen.py` met mijn test erbij over het bestaande bestand mounten. Dat kostte twee pogingen.

## Wat deed je zelf goed

Keuze 4 (autoflush vóór de delete) heb ik met een eigen test aangetoond in plaats van aangenomen. Ik zocht ook naar documentatie die het oude gedrag nog beschrijft en vond ADR-015 en het statusdashboard.

## Wat verbeterde je onderweg

`sed -i ''` faalde in deze shell; ik ben overgestapt op python3 voor de scriptwijziging, zoals de afspraken voorschrijven.

## Wat kan structureel beter

Zet in de opdracht: een extra test voor een reviewer gaat als kopie van een bestaand testbestand over dat bestand heen gemount (`-v kopie:/app/tests/unit/<bestaand>.py:ro`), want nieuwe bestanden in `tests/unit/` mounten faalt.
