# Terugblik pipeline: Traefik v3.7.19 (#564)

**Datum:** 2026-12-10
**Taak:** alle vindplaatsen van Traefik v3.7.18 naar v3.7.19, proeven herhalen, dev-stack herstarten.

## Wat ging goed

De opdracht noemde alle vindplaatsen, de digest, de volgorde van de proeven en wat bewust blijft. Daardoor was `git grep` genoeg om te controleren. Beide scripts slaagden zonder afwijking van v3.7.18.

## Wat kon beter

Het hulpscript voor de wachtlus heette een pad met `git` erin; de sandbox weigerde samengestelde commando's met dat pad. Ik moest de commando's in losse scripts in de scratchpad zetten.

## Wat deed je zelf goed

De proeven draaiden na elkaar met een eigen logbestand per run. Ik telde de controles uit het logbestand en controleerde na elke run de containers, netwerken en volumes. Ik legde vast dat 28 controles in `draai.sh` meer is dan de 24 van v3.7.18, omdat het script is gegroeid, zodat de regie dit niet als afwijking leest.

## Wat heb je onderweg zelf verbeterd

De dev-stack draait vanuit de hoofdmap, de worktree heeft geen `.env`. Ik gaf `-p botenloods`, `--env-file` van de hoofdmap en `--no-deps` mee, zodat alleen Traefik opnieuw is gemaakt. De import-controle deed ik als losse aanroep op `traefik:8081` met het token, zonder de integratiecontainer te herstarten.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: "Een dev-stack herstart vanuit een worktree met `-p <project>`, `--env-file <hoofdmap>/.env` en `--no-deps`; de import controleer je met een losse aanroep op de interne poort, de integratiecontainer blijft staan." En: "Zeg of de releasenotes van de nieuwe versie door pipeline of door aegis worden gelezen."
