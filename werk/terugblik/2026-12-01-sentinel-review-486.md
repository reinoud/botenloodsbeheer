# Terugblik: review #486 (draai.sh onder bash 3.2)

Datum: 2026-12-01
Taak: review van de gestagede regel in `tests/e2e/draai.sh` tegen issue #486. Oordeel: akkoord.

## Wat ging goed

De opdracht noemde de overlayregels, de bronnen en de grenzen. De docker-stub volgens overlay §4 (#368) liet de hele versie uit de index doorlopen tot de e2e-aanroep met `-k`. De oude regel gaf in dezelfde stub de fout uit het issue, op regel 130.

## Wat kon beter

Op de host staat alleen `/bin/bash` 3.2. Een vergelijking met de oude regel onder bash 4.4 of nieuwer kon dus niet; ik vergeleek met de verwachting. Het volledige-suitepad (lus over de testbestanden en `vangnet.sh`) heb ik niet met de stub gedraaid, alleen het pad met `-k`.

## Wat deed ik zelf goed

Naast de hele run een kleine proef op losse uitklappingen: lege en gevulde `extra`, een argument met een spatie, en lege `"${@:2}"` en `"$@"` onder `set -u`. Die laatste twee zijn onder 3.2 veilig, wat de controle van punt 2 onderbouwt. Ik controleerde ook dat de stub het tokenbestand terugzet.

## Wat heb ik onderweg zelf verbeterd

Eerst wilde ik alleen naar de array-uitklappingen kijken. Ik heb de drie scripts daarna ook gezocht op andere constructies die bash 3.2 niet kent (`mapfile`, `declare -A`, `${x,,}`, `|&`) en met `bash -n` op syntaxis gecontroleerd.

## Wat kan structureel beter

Zet in de opdracht: "Op deze host is alleen /bin/bash 3.2; vergelijk een oude shellregel met de verwachting, niet met een andere bash, tenzij de regie een andere bash noemt."
