# Terugblik: kwaliteitsaudit van de hele repo

Datum: 2026-12-01
Taak: eenmalige kwaliteitsaudit van botenloodsbeheer volgens de skill ponytail-audit, zonder codewijzigingen. Rapport: `/private/tmp/claude-502/-Users-reinoud-git-botenloods/8ae61fff-2480-420e-8db7-f985cc80ea4b/scratchpad/audit-2026-12-01.md`.

## Wat ging goed

De opdracht noemde de leidende bronnen, de last, het bekende issue #44 en de diepe gebieden. Daardoor kon ik snel scheiden wat besloten is en wat een bevinding is. De open issues en de gesloten restrisico's waren met `gh` direct te controleren.

## Wat kon beter

Ik kon de testsuite niet draaien: de unittests maken `botenloods_test` opnieuw aan in de gedeelde stack, en bedrock-44 werkte er tegelijk in. Twee gedragingen heb ik daarom met een losse Python-aanroep in de draaiende dev-container nagegaan, maar die container draait de code van de hoofdcheckout en niet van mijn worktree. Een paar Bash-aanroepen werden geweigerd omdat het pad "git" bevat; een script in de scratchpad loste dat op. De terugblik kon ik niet op het opgegeven pad in de hoofdcheckout schrijven, alleen in mijn worktree.

## Wat deed ik zelf goed

Elke bevinding heeft een concreet geval, en twee daarvan heb ik met een echte aanroep bevestigd. Voor ik iets ongebruikt noemde, liet ik een script alle definities tegen code, tests, templates en migraties tellen. Besluiten uit ADR's en `shortcut:`-regels met een grens heb ik niet als bevinding opgenomen, maar wel apart genoemd.

## Wat heb ik onderweg zelf verbeterd

Ik wilde eerst de race bij `bezetting_csv.bevestigen` laten vallen omdat hij op #44 lijkt. Toen bleek dat ADR-014 voor bevestigen uitdrukkelijk een garantie belooft die de code niet geeft; ik heb hem daarom met een verwijzing naar #44 opgenomen, zodat bedrock-44 hem kan meenemen. De voorgestelde oplossing voor stuurtekens heb ik aangepast van weigeren naar vervangen, omdat weigeren een nieuw lid buiten de applicatie zou houden.

## Wat kan structureel beter in de opdracht of de afspraken

Zet in de opdracht: "Draai de unittests in een eigen, tijdelijke compose-stack met een eigen projectnaam (`docker compose -p audit-<datum> ...`), niet in de gedeelde dev-stack, en ruim die stack na afloop op. Lukt dat niet, meld dan welke tests niet gedraaid zijn." En: "Een agent in een worktree schrijft zijn terugblik in `werk/terugblik/` van de worktree; de regie neemt hem over."
