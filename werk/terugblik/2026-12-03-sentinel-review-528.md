# Terugblik sentinel, review #528

Datum: 2026-12-03. Taak: review vóór de commit van het masker op de foutlog van Gunicorn (#528).

## Wat ging goed

De opdracht noemde de bron in de container (`handle_error`), het testcommando, de scratchpad en de mutant van de regie. Daardoor kon ik direct een echte Gunicorn 26.2.0 met `--logger-class app.toegangslog.Toegangslog` starten met een WSGI-app die een fout gooit, en het masker in de echte foutlog zien werken.

## Wat kon beter

Mijn eerste proef-app gooide de fout pas na het versturen van de headers. Gunicorn logt dan `Error handling request` zonder pad, zodat de proef niets bewees. Pas de tweede app (fout vóór `start_response`) raakte de regel uit het issue.

## Wat deed je zelf goed

Naast de mutant zonder `addFilter` vier extra mutanten gedraaid (geen split op `?`, geen `_zonder_code`, `record.args` laten staan, alleen eerste treffer). Drie worden gedood, de vierde (`count=1`) overleeft, maar Gunicorn zet in deze berichten één pad. Randgevallen in de echte Gunicorn getoetst: absolute vorm, dubbele slash, te lange regel, ongeldige methode en versie.

## Wat verbeterde je onderweg

Mutanten als los bestand over `/app/app/toegangslog.py` gemount in plaats van iets in de werkmap te wijzigen. Een `sed -i ''` op een scratchpadpad faalde; vervangen door python3.

## Wat kan structureel beter in opdracht of afspraken

Zet in de opdracht: "Laat de proef in de echte server de fout vóór het versturen van de headers gooien, anders logt Gunicorn het pad niet."
