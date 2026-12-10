# Retrospective milestone 36: restpunten Traefik en images

**Datum:** 2026-12-10
**Issues:** #567, #557, #564 (geen release)
**Bronnen:** terugblikken in `werk/terugblik/` van 2026-12-10 (#557, #564, #567)

## Wat ging goed

- Drie issues in één ochtend, elk met een eigen review en een groene unitsuite of proef. Mutanten vingen de fout in #557.
- Door een worktree kon #557 doorlopen terwijl de suite van #567 draaide, zonder dat ze elkaar stoorden.
- Aegis las de releasenotes van Traefik en vond een nieuwere patch met beveiligingsfixes die oud genoeg was.

## Wat kon beter

- De regie nam de versie van Dependabot (v3.7.19) over zonder te kijken of er een nieuwere versie buiten de cooldown was. Dat kostte een extra proefronde en een nareview.
- Een reviewer startte terwijl de unitsuite nog liep en moest erop wachten.
- De opdracht zei niet wie de releasenotes leest; de bouwer liet ze daarom aan aegis.

## Waar de lessen landen

| Les | Landt in |
|---|---|
| Nieuwste versie buiten de cooldown kiezen, ook bij Dependabot; wie leest de releasenotes | Overlay v0.6.73 |
| Reviewer pas na de unitsuite, of met een wachtcommando | Overlay v0.6.73 |
| Buildscript en platforms bij een image-review | Overlay v0.6.73 |
| Dev-stack herstarten vanuit een worktree | Overlay v0.6.73 |
| Traefik v3.7.21 na de cooldown | Issue #572 |
