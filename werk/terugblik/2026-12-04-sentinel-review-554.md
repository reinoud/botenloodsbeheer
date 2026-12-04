# Terugblik Sentinel, review #554 (routernamen volgen INSTALLATIE in draai.sh)

Datum: 2026-12-04
Taak: review vóór commit van de wijziging in `tests/e2e/draai.sh` voor #554 (stash, basis `main`). Oordeel: akkoord, met `Refs #554` en een vastgelegde afwijking van overlayregel 483.

## Wat ging goed

De opdracht noemde de stash, de basis, de overlayregel en wat de regie al had geproefd. Daardoor kon ik de statische kop direct op een kopie in mijn scratchpad draaien, met de compose-bestanden uit `main`, zonder de werkmap van #549 te raken.

## Wat kon beter

De vraag of de proef tot pytest vóór de merge nodig is, hangt af van wat er tussen de controle en pytest van `INSTALLATIE` afhangt. Dat moest ik zelf uit regel 81 tot 163 halen. Een korte zin in de opdracht ("regel X tot Y draait tegen de stack en noemt geen vaste naam") had dat sneller gemaakt, maar zelf lezen blijft nodig.

## Wat deed ik zelf goed

Ik heb niet alleen de groene route geproefd. Met twee mutanten (proxykop weg op `api`, en op `api-extern`) heb ik laten zien dat de nieuwe controle nog faalt, zowel zonder `INSTALLATIE` als met `pl554`. Een controle die na een naamswijziging altijd slaagt, was hier het echte risico.

## Wat heb ik onderweg zelf verbeterd

Mijn eerste matrix las de exitcode via `PIPESTATUS` achter een functie met `tail`; die bleef leeg. Ik heb het oordeel daarom op de uitvoerregel gebaseerd ("KOP OK" of de foutmelding) en niet op die lege code.

## Wat kan structureel beter in de opdracht of de afspraken

Overlayregel 483 vraagt een proef tot pytest, maar een eigen stack starten vraagt akkoord. Zo botst de regel met de werkwijze bij elke kleine wijziging aan de kop van het script. Zet in de overlay: "Een wijziging in de statische kop van `draai.sh` (alleen `docker compose config`) wordt geproefd met `INSTALLATIE` leeg, niet gezet en een eigen naam, plus één mutant die de controle laat falen. Raakt de wijziging regels die tegen de stack draaien, dan geldt de proef tot pytest in een eigen project vóór de merge."
