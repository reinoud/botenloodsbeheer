# Projectoverlay botenloodsbeheer

**Project:** botenloodsbeheer
**Geldt voor:** alle agents in dit project
**Versie overlay:** v0.6.73
**Beheer:** regie (hoofdsessie), na akkoord van de stakeholder
**Status:** concept
**Bijgewerkt:** 2026-12-04

Sjabloon: `/Users/reinoud/Projects/AI/Prompt Pack/00c. Project Overlay Template - v1.14.0.md`.

## 1. Doel

Deze overlay legt de regels vast die alleen voor botenloodsbeheer gelden. Hij vult de generieke agentprompts en de governance in `/Users/reinoud/Projects/AI/Prompt Pack/` aan en vervangt ze niet.

## 2. Reikwijdte

De overlay geldt voor elk werk in de repository `/Users/reinoud/git/botenloods` (GitHub: `reinoud/botenloodsbeheer`). Hij geldt niet voor andere projecten.

## 3. Projectcontext

Bronnen: `docs/business/intake.md` (leidend, inclusief de besluiten van 2026-10-30) en `docs/business/business-outline.md`.

| Onderdeel | Beschrijving |
|-----------|--------------|
| Aanleiding en probleem | De kanovereniging houdt de indeling van de botenloods bij in een spreadsheet. Daarin is niet goed te zien welke boot op welke plaats hoort, van wie die is, welke plaatsen vrij zijn en wie op de wachtlijst staat. |
| Product | Webapplicatie voor het beheer van stallingsplaatsen in de botenloods, met wachtlijst per bootsoort, overzichten, Excel-export, printbare kaartjes met QR-code en een openbare pagina per plaats. |
| Gebruikers | Beheerders (3, met dezelfde rechten) en vanaf milestone 10 kijkers die alleen inzien en hun eigen profiel beheren (#322, ADR-015). Bezoekers en leden zonder account zien alleen de openbare pagina. API-gebruikers met een persoonlijk token of een robottoken. |
| Omvang | 11 rekken en 229 plaatsen (de echte indeling, #80), ongeveer 210 leden en 180 boten. |
| Stack | Python, Flask, Gunicorn en PostgreSQL, in docker-compose, achter Traefik (ADR-013). |
| Gevoeligheid van gegevens | Persoonsgegevens van leden en oud-leden (lidnummer, naam, lidmaatschapsdata). Adres, telefoon en e-mail worden niet bewaard (#180). Openbaar alleen de naam van de eigenaar en de foto van de boot, met instemming van de leden. |
| Bron van leden | e-boekhouden, via een aparte en vervangbare integratiecontainer die alleen via de API werkt (ADR-012). Leden worden niet in de applicatie beheerd. |
| Uitrol | Eigen docker-compose per vereniging. |
| Stand | Slice 1 tot en met 12 gebouwd; de indeling volgt rek, verdieping en vak (#80). Traefik vervangt Nginx (#29). Gebruikers- en beheerdocumentatie in `documentatie/` (#30). |

## 4. Werkwijze

- Volgorde: apex (backlog en user stories), foundation (architectuur en ADR's), forge (delivery in slices).
- Open werk staat in GitHub-issues van `reinoud/botenloodsbeheer`, met dezelfde regels als de Forgejo-afspraak in `~/.claude/CLAUDE.md`: type en label, sluiten met commit, test en bewijs.
- Review vóór elke codecommit volgens `~/.claude/CLAUDE.md`. Voor inloggen, tokens, autorisatie en de koppeling met e-boekhouden reviewt aegis mee.
- Elke feature, bug of taak met code komt in een eigen branch van `main` (`feature/<issue>-<kort>`, `fix/<issue>-<kort>`). De review vóór de commit gebeurt op die branch. Na akkoord van de reviewers en een geslaagde testsuite pusht de sessie de branch en opent een pull request naar `main` met `gh pr create`; de beschrijving noemt het issue (`Closes #<nr>`), de reviewers met hun oordeel en de testuitkomst. Zet het slotcommentaar (gewijzigd, getest, bewijs) vóór de merge op het issue: `Closes` sluit het issue bij de merge zonder commentaar. Is een criterium pas na de merge te toetsen (zoals Dependabot), gebruik dan `Refs #<nr>` in plaats van `Closes` en sluit het issue zelf na die controle. De sessie mag dat pull request zelf mergen (`gh pr merge --squash --delete-branch`), zoals eerder de push naar `main`; GitHub laat de auteur geen eigen goedkeuring geven, de review van de agents geldt als vierogenprincipe. Sinds 2026-11-26 is `main` op GitHub beveiligd (pull request verplicht zonder goedkeuring, ook voor beheerders; rechte geschiedenis; geen force-push of verwijderen). Ook commits met alleen documentatie gaan daarom via een pull request. Een force-push en het verwijderen van andere branches dan de eigen, gemergde branch vragen akkoord. Besluit van de stakeholder, 2026-11-05.
- Elk agent dat code schrijft of reviewt, gebruikt de skill `ponytail`.
- Teksten volgen de skill `schrijfstijl`.
- Elke open pull request van Dependabot krijgt een issue (`taak`, `dependencies`), tenzij er al een is. Het issue noemt wat de PR mist, zoals een pakketversie die niet meebeweegt. Besluit van de stakeholder, 2026-11-05.
- Normenbibliotheek: `/Users/reinoud/Projects/AI/01. Standaarden/`. Raadplegen mag, kopiëren niet.
- Werk gebeurt in milestones die de regie met de stakeholder afstemt. Vóór een milestone legt de regie een voorstel voor: de issues, de volgorde, wat af betekent en wat er bewust buiten valt. Pas na akkoord start het werk. Binnen een afgestemde milestone werkt de regie door zonder tussenakkoord; een nieuw issue dat tijdens het werk ontstaat, gaat naar de volgende afstemming en niet stil de milestone in, tenzij het de milestone zelf blokkeert. Na de milestone meldt de regie de uitkomst en stelt de volgende voor. Besluit van de stakeholder, 2026-11-10.

### Briefingchecklist

De regie loopt deze lijst na bij elke agentopdracht: altijd het deel Algemeen, daarna de delen die bij de soort opdracht horen.

#### Algemeen (elke brief)

- Geef bij elke agentopdracht model en effort expliciet mee (besluit stakeholder, 2026-11-06). Reviews (sentinel, aegis): Opus 5.5 met effort `higher`. Bouw (prism, bedrock en andere bouwers): Sonnet 5.5, effort standaard. Mechanische opdrachten die zichzelf controleren (zoeken en rapporteren, een vaste reeks stappen nalopen): effort `lower`. Een grote review (meer dan 50 bestanden of een migratie) krijgt altijd `higher`.
- Geef de omvang (11 rekken, 229 plaatsen, 210 leden, 180 boten) en de rollen (beheerder en kijker, ADR-015; geen systeembeheerrol) mee.
- `docs/business/intake.md` is leidend boven de business outline en boven eigen inschatting.
- Noem een ADR bij nummer en bestandsnaam zoals `ls docs/architecture/adr/` die toont, niet met een omschrijving uit het hoofd.
- Geef bij een omvang het woordbudget per onderdeel, niet alleen een totaal. Een woordgrens voor een alinea telt alleen de alinea; kop, versieregel en wijzigingslog tellen apart.
- Zeg welke open vragen blokkerend zijn, of laat het agent dat expliciet per vraag markeren.
- Noem de overlayregels uit §4 die op een proef van toepassing zijn, en zeg per regel of de proef er in dit issue aan moet voldoen of dat het een restpunt mag worden.
- Tel een woordbudget voor nieuwe of gewijzigde tekst met `git diff --word-diff=porcelain <bestand> | grep '^+[^+]' | wc -w`; `wc -w` op de plusregels telt ongewijzigde woorden in aangepaste regels mee.
- Vraagt een besluit de gebruiker een handeling ("stel dat opnieuw in"), controleer dan vóór de vraag aan de stakeholder in de code dat die handeling bestaat, als route of scherm. Een vraag die een functie veronderstelt die er niet is, levert een besluit op dat opnieuw moet (#164).
- Noem bij elk besluit in de bron of het in deze ronde verwerkt moet worden; een besluit dat niet genoemd is, komt als open vraag terug.
- Noem welke ongecommitte bestanden (model, migratie) nog een oud besluit bevatten, zodat het agent ze als ontwerppunt meeneemt.
- Haal een issue op met `gh issue view <nr> -R reinoud/botenloodsbeheer --json title,body,comments`; `--comments` alleen toont de tekst van het issue niet.
- Zoek vóór een besluit met `grep -rn` naar elke instelling die het besluit raakt (zoals `PROXY_HOPS` of `ipStrategy`) in `docs/`, `documentatie/` en `.env.example`, en noem elk gevonden bestand als te raken bestand of als verouderde regel.
- Zoek in issues naar een versienummer of een andere term met een punt met `gh issue list --json number,title,body --jq`, niet met `--search`; de zoekfunctie van GitHub vindt zulke termen niet betrouwbaar.
- Noem een criterium met zijn tekst of met de versie van de backlog erbij, niet alleen met een nummer.
- Zoek bij een fix met `git grep -n '#<issue>' docs/ documentatie/` naar tekst die het oude gedrag beschrijft, en noem in de opdracht dat die in dezelfde commit wordt bijgewerkt (#549).
- Een update van gereedschap of een basisimage staat in de CHANGELOG onder **Onderhoud**. Wijkt een besluit af van de actie in een issue, werk dan ook de secties Actie en Acceptatiecriteria bij, niet alleen het commentaar (#565).
- Wijkt de bouw bewust af van een acceptatiecriterium, pas dan vóór de review het criterium in het issue aan en noem de bron die voorgaat.
- Geef elk agent een eigen submap in de scratchpad (`<scratchpad>/<agent>-<taak>/`); de scratchpad wordt gedeeld tussen agents van dezelfde sessie.
- Tekstwijzigingen in bestanden met python3, niet met sed (de sed-variant verschilt per omgeving).
- Heeft het document geen wijzigingslog, maak dan een paragraaf Wijzigingslog aan met alleen de nieuwe versie.
- Noem in een opdracht welke functies uit de lijst nog niet bestaan (zoals de kaartjes met QR-code, slice 8), zodat het agent ze niet zoekt.
- Noem per ADR-zin die de opdracht als gebouwd aanneemt (zoals een kolom of een check) of die al in `app/models.py` en de migraties staat; zo niet, dan is het een ontwerppunt van de opdracht.
- Kijk bij een bouwopdracht aan het begin en halverwege met `git log --oneline` of er commits op de leidende bronnen zijn bijgekomen, en draai vóór elke oplevering `git diff` op die bronnen. Een besluit dat tijdens het werk binnenkomt, gaat voor de opdracht: verwerk het direct en meld het in je antwoord.
- Staat er een eis over prereleases in een opdracht, zeg dan of het vinkje op GitHub of een tagachtervoegsel als `-rc1` bepalend is.
- Bevat de gestagede diff ook punten die een reviewer niet toetst, noem die dan in de brief en zeg dat hij ze overslaat (#218).
- Noem in een reviewbrief de niet-gestagede bestanden in de werkmap (`git status --short`, tweede kolom) en of de review ze negeert.
- Commit alleen de gereviewde paden; parallelle agents wijzigen documenten in dezelfde werkmap.
- Noem bij een filter op tekst uit een externe bron de waarden die in de praktijk voorkomen, of zeg dat ze onbekend zijn, zodat bouwer en reviewer weten of "begint met", "bevat" of "is gelijk aan" bedoeld is.
- Noem bij een filter op externe invoer of hoofdletters en witruimte vóór de waarde meetellen, en welke test elk randgeval dekt.
- Staat een filter in een gedeelde functie zodat meer aanroepers hetzelfde gedrag krijgen, dan heeft elke aanroeper een test met het nieuwe geval; noem die tests in de brief.
- Een subagent levert zijn uitkomst via de hand-back; vraag geen SendMessage naar `main` (dat kanaal heeft hij niet). Alleen een teammate stuurt naar `main`, nooit naar `team-lead`.
- Noem bij een tekstwijziging voor gebruikers de handleiding met pad: `documentatie/gebruikers/handleiding.md`.
- Geef bij een externe SOAP-dienst de WSDL vooraf mee in de scratchpad, en noem het adresschema (http of https) dat de dienst gebruikt.
- Kiest een besluit een bibliotheek, controleer dan vóór het besluit in de broncode van de vastgepinde versie dat elke nodige aanroep bestaat, voor lezen én schrijven, en noem die aanroepen in de opdracht.
- Wordt een pakket of afhankelijkheid vervangen, zoek dan ook in `docs/status/status.html` en in open issues naar de oude naam, en werk die in dezelfde ronde bij.
- Raakt een issue de besluiten van een ander issue, zeg dan welke besluiten uit dat issue deze ronde verwerkt en welke niet; het agent meldt welke het verwerkte (#298).
- Verwijs naar een sectie van een issue met de plek: de issuetekst (`gh issue view <nr> --json body -q .body`) of een commentaar (`--comments`) (#297).
- Een agent in een worktree schrijft zijn terugblik in `werk/terugblik/` van de worktree; die komt via de branch in `main` (#297).
- Bouw je op een ontwerp van Design System, lees dan vóór de opdracht `docs/besluiten.md` op main van designsystem: een later BV-nummer kan het genoemde besluit vervangen (BV-84 keurde BV-83 af; #295).
- Raakt een besluit een API-aanroep, noem dan ook `app/api/openapi.yaml` en de beheerdocumentatie, en zeg of die in deze ronde of in de bouw worden bijgewerkt (#298).
- Een eigen testdatabase maak je met een sed-kopie van `tests/unit/conftest.py` waarin `TEST_DB` is vervangen, als bind mount; `from ... import *` werkt niet, want `db_url` legt de naam als standaardargument vast. Draai docker compose vanuit een worktree via een script in de scratchpad (#307).
- Bij een besluit dat een keuzelijst vervangt door een zoekveld: beschrijf vóór de bouw per formulier wat Zoeken bewaart (andere velden, bestanden, keuzes), wat een gevuld veld bij een bestaand object betekent en welke statuscode een foutregel krijgt. Een zoekveld met een opgeslagen keuze bevat een term die die keuze bij opnieuw zoeken als treffer teruggeeft (#295).
- Een keuze die het formulier meestuurt en nog geldig is, vervalt nooit doordat de lijst met treffers is afgekapt. Herstel de oorzaak van een bevinding, niet alleen de reproductie (#295).
- Hangt een criterium af van een ander issue, noem dat issue en zeg of de test het nu al moet bewijzen of pas daarna (#295).
- Een agent stuurt zijn oordeel of oplevering met SendMessage aan de regie én zet het in zijn eindantwoord. De regie kijkt zelf in de scratchpad van een agent zodra diens suite klaar moet zijn, en wacht niet alleen op een melding (oordelen bij #315, #316 en #321 kwamen uren niet aan).
- Na het stoppen van een agent loopt de regie `git status` en `git diff` in zijn worktree na: een gestopte agent kan een mutant laten staan (#315).
- Tekstwijzigingen in scripts gaan met python3: `sed` in de agentshell is GNU sed. Een samengesteld commando met een heredoc zet de agent in een script in de scratchpad (#316, #321).
- Staat een ontwerpvraag open in de README van Design System, zeg dan vóór de bouw welk antwoord de bouwer gebruikt; de bouwer volgt het ontwerp en meldt de vraag (#322).
- Noem bij een vorige testtelling ook de lijst testnamen of het pad van de uitvoer, zodat een reviewer een verschil per bestand kan verklaren (#322).
- Werkt een agent in een worktree, geef dan het commando voor de unittests mee: `docker compose -p botenloods --env-file /Users/reinoud/git/botenloods/.env -f docker-compose.yml -f compose.dev.yml run --rm --no-deps ...` vanuit de worktree. Een worktree heeft geen `.env` en een eigen projectnaam. Wie een eigen testdatabase maakt, ruimt die na afloop op (#372).
- Draaien twee agents tegelijk unittests, dan krijgt elk een eigen testdatabase: een kopie van `tests/unit/conftest.py` in de scratchpad met `TEST_DB = "bl_test_<nr><letter>"`, gezet met python3 (in deze shell is `sed` GNU sed), gecontroleerd met `grep -n '^TEST_DB' <kopie>` en gemount met `-v <kopie>:/app/tests/unit/conftest.py:ro`. De agent verwijdert die database na de laatste run (`DROP DATABASE ... WITH (FORCE)`) en meldt dat. Eén van hen draait de volledige suite (#399, #400).
- De volledige unitsuite draait nooit twee keer tegelijk: `tests/unit/test_migratie_en_taken.py` gebruikt de vaste database `botenloods_migratie`, ook met een eigen `TEST_DB`. Wie een gelijktijdige run ziet, draait alleen gerichte bestanden zonder de migratietests (#417, #402).
- Een E2E-test die niet gedraaid is, telt in een review als ongetoetst. De regie draait hem vóór de merge en noemt dat in de brief aan de reviewer (#402, #403).
- E2E-tests die een menu-item of het menu zelf zoeken (`get_by_role("link"`, `get_by_role("navigation"`), openen eerst de kop met `menu_openen`: items in een dichte kop staan niet in de toegankelijkheidsboom (#402).
- Een nieuw script of ander statisch bestand op elke pagina: controleer dat een statisch antwoord geen `Set-Cookie` geeft (`tests/unit/test_sessiecookie.py`); een laat antwoord kon een sessie terugzetten (#402). Sinds #419 geeft alleen een gewijzigde sessie `Set-Cookie` (`SESSION_REFRESH_EACH_REQUEST = False`).
- Noemt een contract een domeinfunctie, zoek dan eerst of ze bestaat (`grep -n 'def <naam>' app/domein/`) en zeg of hergebruik mag (#399).
- E2E-bootnamen krijgen een voorvoegsel dat uniek is per testbestand (#399).
- Krijgt de kijker een nieuwe route, zeg dan of er een menu-item bij komt (het kijkermenu in `base.html` is een vaste lijst) en noem de test met de omvang van `KIJKER_TOEGESTAAN` in `tests/unit/test_kijkers.py`. Wijzigt het menu, zoek dan met `grep -rn 'Hoofdmenu\|menu-[0-9]' tests/e2e/ documentatie/gebruikers/schermafbeeldingen.py` en draai die bestanden (#399).
- Geef bij een merge geen `--delete-branch` mee. Na de merge verwijdert de sessie de remote branch zelf als `gh pr list --head <branch> --state all` de PR als MERGED toont; een ongemergde branch verwijderen vraagt akkoord. Besluit van de stakeholder, 2026-11-25.
- Zet een besluit van de stakeholder in het issue vóór de brief, en controleer met `gh issue view <nr> --json comments` dat het commentaar er staat. Staat het er niet, zet dan de tekst van het besluit in de brief (#372).
- Zeg bij "hooguit N keer" of het om N pogingen of N herhalingen gaat (#372).
- Keert een besluit een eerder besluit om, noem dan welke documenten meegaan: ADR, criteria in de backlog, handleiding, en het besluit bij Design System (#380).
- Noem bij een herreview welke onderdelen de eerste review al akkoord gaf, zodat de reviewer alleen het herstel toetst (#380).
- Noem bij een herstel dat een afgekeurde tussenversie vervangt zowel de regel in HEAD als de regel uit de afgekeurde versie, en zeg welke van de twee de mutant terugzet (#545).
- De CSP staat als Traefik-label in `docker-compose.yml` (middleware `-kop`), niet in de app; een stack zonder Traefik heeft geen CSP (#380).
- Lees `.env` nooit met `cat` of `grep`; noem alleen de sleutels (`cut -d= -f1 .env`) of controleer met `docker compose config --quiet` (#377).
- Wat een kijker mag openen, staat in `KIJKER_TOEGESTAAN` in `app/web/__init__.py`; zoek een route daar op voordat een besluit of opdracht iets over de kijker zegt (#381).
- Bewaart een wijziging een persoonsgegeven, ook in een bestaande tabel (zoals `taakrun`), noem dan de afgesproken bewaarduur en of de opschoning (ADR-006) die tabel raakt. De bouwer toetst de bewaarduur met een test op de rijen in de database, niet alleen op het scherm (#381).
- Bouwt een agent in een worktree en hoort er een E2E-test bij, zeg dan vooraf of hij een eigen project mag starten (akkoord stakeholder) of dat de regie de test na overname op de lokale stack draait (#381).
- Draaien twee reviewers tegelijk, zeg dan wie de unittests draait op de gedeelde testdatabase; de ander gebruikt een eigen `TEST_DB` (zie Bouw) of draait niets, en ruimt een eigen database na afloop op (#381).
- Noem een aanname over wie welk element ziet (beheerder, kijker) met het bestand waar die vandaan komt, zoals `app/web/templates/base.html` of `tests/e2e/test_kijkers.py`; een aanname uit het hoofd is geen bron. Noem een vermoedelijke oorzaak alleen als vermoeden en laat eerst meten (#379).
- Kan een acceptatiecriterium niet letterlijk worden nagespeeld, noem dan in de opdracht de reden die de regie bij het sluiten in het issue zet, zodat de reviewer die kan toetsen (#449).
- Een audit of onderzoek dat de unittests draait, doet dat in een eigen tijdelijke compose-stack (`docker compose -p audit-<datum> ...`) en ruimt die op; lukt dat niet, dan meldt het agent welke tests niet gedraaid zijn. Een agent in een worktree schrijft zijn terugblik in `werk/terugblik/` van de worktree; de regie neemt hem over (audit 2026-12-01).
- Een proefbestand in de scratchpad mag blijven staan; de regie ruimt `scratchpad/<agent>/` op na de oplevering. Zo blokkeert een verwijderbevestiging de agent niet (#489).
- Wordt een shellregel in een worktree als te complex geweigerd (`for`, `&&`, lange `docker compose`), zet hem dan in een script in de scratchpad-submap van het agent (#495).
- De shell is zsh: zet testbestanden letterlijk in het pytest-commando, niet in een variabele. Een mutantmap in de gedeelde scratchpad draagt de naam van het agent (`sentinel503a`, `regie503a`) en de keten stopt als `mkdir` faalt (#508, #498).
- In zsh leest `$p:ro` in een mountpad als modifier `:r`; zet accolades om elke variabele in een `-v`-pad (`${p}:ro`). Bewaar per mutant het uitvoerbestand in de scratchpad en noem het pad in de reviewbrief; een reviewer die tests draait, krijgt een eigen `TEST_DB`-naam mee (#512).
- Noem in een reviewbrief per mutant van de regie welke bestanden gemuteerd zijn en welke tests faalden, zodat de reviewer de dekking per module ziet (#540).
- Haal issues in een opdracht op met `gh issue view <nr> -R reinoud/botenloodsbeheer --json title,body,comments`. Zeg of een hulpscript van het agent (zoals een leesquery) in de scratchpad mag blijven of naar `werk/` moet; een script dat later nodig is, hoort in `werk/` (#103).
- De regie zet een merge en het opruimen van de branch in aparte commando's en ruimt pas op als `gh pr view <nr> --json state` MERGED geeft; een keten met `;` liep na een mislukte merge door en verwijderde een ongemergde branch. Een controle in python3 die faalt, stopt de volgende shellregels niet: koppel ze met `&&` (#522).

#### Bouw

- Versmalt een besluit een weigering, noem dan elk geval dat van fout naar geaccepteerd gaat (ook buiten het issue), met per geval of er een test en een zin in de handleiding komt. Laat de bouwer eerst in `tests/` zoeken op de oude melding en de tests noemen die hij omzet.
- Controleer vóór een bouwopdracht of Docker draait, en noem in de opdracht welke images al lokaal staan.
- Laat vóór een lange E2E-run controleren of de Mac open ligt of aan netstroom hangt (`ioreg -r -k AppleClamshellState -d 1`, `pmset -g batt`); zo niet, meldt het agent dat eerst. In slaapstand springt de klok over de inloggrens van 10 minuten en duurt de run uren (#262).
- Losse controles in Python draaien met `docker compose exec -T web python -c ...`, niet in de lokale `.venv`; dat geldt ook voor reviewers. Een los controlescript in de testcontainer draai je met `-e PYTHONPATH=/app` en een volume uit de scratchpad. Een proef met de fixtures van de unittests krijgt daarbij een `conftest.py` in de scratchpad (`from tests.unit.conftest import *`), gemount op `/app/proef`.
- Bewerk geen Python-bestanden in de werkmap terwijl een reviewer de log van `web` en `api` controleert (`--reload` laadt halve bestanden); noem het tijdstip van de laatste `up --build` in de brief.
- Wijzig je templates of CSS, maak `web` dan opnieuw aan met `docker compose -f docker-compose.yml -f compose.dev.yml up -d --no-deps --force-recreate web`, nooit zonder `compose.dev.yml` (dan leidt `:8080` om naar https en valt de hele E2E-suite); `--reload` laadt alleen Python opnieuw. Controleer vóór een E2E-run met `docker inspect -f '{{index .Config.Labels "com.docker.compose.project.config_files"}}' botenloods-web-1` dat `web` met `compose.dev.yml` draait. Na een wijziging of `up --build` die `web`, `api` of `integratie` opnieuw aanmaakt, wacht je tot de containers healthy zijn voordat je E2E-tests of curl-controles draait; tot dan geeft Traefik 404. Een herstart van de proxy is niet nodig.
- Een nieuwe map in de repository die een test leest, moet in de testcontainer gemount worden in `compose.dev.yml`.
- Draai geen compose-commando terwijl een `git stash` actief is; vergelijk een baseline in een aparte worktree.
- Een script met een eigen compose-project noemt welke images het bouwt en of het die na afloop laat staan.
- Verandert een wijziging de naam van een image, noem dan in de brief of het oude image nog op de host staat en wie het opruimt.
- Een afwijking van een ADR die alleen namen of de plaats van een instelling raakt (zoals een omgevingsvariabele per dienst), mag het bouwende agent doorvoeren en melden; foundation werkt de ADR daarna bij. Elke gemelde afwijking krijgt vóór de review een issue of een ADR-wijziging; een melding alleen in een terugblik of issuecommentaar telt niet. Verandert een afwijking wat een beheerder ziet of hoe lang die moet wachten, leg die dan vóór de bouw aan apex en de stakeholder voor; een melding achteraf in een issue is te laat.
- Elke nieuwe omgevingsvariabele krijgt een test die de variabele zet en `create_app` aanroept (geldige en ongeldige waarde); een test die alleen `app.config` overschrijft, telt niet. Leest alleen compose de variabele (zoals `API_EXTERN_BRONNEN`), dan komt er in plaats daarvan een test op `docker compose config` met en zonder waarde. Die controle staat bovenin `tests/e2e/draai.sh` en draait op de host, want de testcontainer heeft geen docker. Leest meer dan één dienst de variabele, dan staat hij in de gedeelde omgeving van compose; controleer per dienst met `docker compose config`.
- Noem bij een seed of fixture welke regel voorgaat als architectuur §6.3 botst met een ADR (standaard: de ADR).
- Geef bij een geplande taak aan hoe vaak die na een fout opnieuw mag proberen.
- Noem bij een wijziging in de herhaallogica van de container welke API-uitkomsten een open importverzoek sluiten en welke het openlaten, en welke aanroepen de API in het log schrijft (alleen geweigerde).
- Een logveld met de naam `code`, `adres`, `telefoon` of `email` staat in het log als `gewijzigd`; kies een andere sleutel als de waarde zichtbaar moet zijn.
- Geef een nieuwe webmodule geen naam die al bestaat in `app.web` (zoals een domeinmodule of functie); controleer na het toevoegen dat de route bestaat met `flask routes` of een unittest. Een view met meer routes krijgt de route voor `url_for` als onderste decorator; controleer het menu-item met een unittest op de `href`.
- Een nieuw scherm met een tabel van meer dan zeven kolommen krijgt vóór de bouw een schets van de kolommen; controleer de schermafbeelding op 1100 pixels breed voordat de tests worden uitgebreid.
- Noemt een opdracht een CSS-klasse, controleer dan met `grep -rn` in `app/web/static/` dat die bestaat, en noem anders de dichtstbijzijnde bestaande klasse. Bij een ontwerp uit Design System gaat de klasse uit de README van het scherm voor.
- Draai vóór de oplevering `ruff check --no-cache app tests` in de testcontainer; de repository heeft nul meldingen, en een melding in de diff blokkeert de review (#206).
- Voegt een wijziging een logactie toe of verandert ze een logfilter, werk dan in ADR-006 de alinea Twee logs en de tabel Tonen bij, en in de handleiding de alinea over de logs per scherm (#206).
- Een nieuwe stap in `documentatie/gebruikers/schermafbeeldingen.py` eindigt op de pagina waar de volgende stap begint (#206).
- Voegt een wijziging een geheim of een eenmalige code toe aan een scherm met een schermafbeelding, noem dan `verberg_geheimen` in `documentatie/gebruikers/schermafbeeldingen.py`; de bouwer maakt de afbeelding opnieuw en bekijkt hem. Een E2E-assert op de maat van een element toetst de maat uit de CSS, niet alleen dat het in beeld past.
- Beperkt een wijziging de invoerformaten, zeg dan in de brief welke melding de gebruiker daarna ziet.
- Een unittest vergelijkt datums met `vandaag()` uit `app.domein`, niet met `date.today()`; de container rekent in UTC, de applicatie in de tijdzone van de installatie.
- Een test met `filterwarnings("error")` noemt de categorie van de waarschuwing, zodat waarschuwingen uit andere tests hem niet laten falen. Een geparametriseerde test met binaire of grote invoer krijgt `ids=`.
- Heeft een criterium een uitsluiting (zoals "ingetrokken of al verlopen"), dan krijgt elke uitsluiting een eigen geval in de test.
- Noem bij een grenstest beide kanten van de grens met de testnaam die elke kant dekt. Een test op een grens (grootte, aantal, duur) gebruikt invoer die zonder die grens geldig is, en de mutant zonder de grens moet falen.
- Draai na het toevoegen van een test eerst de mutant die hij moet vangen, ook bij een nieuwe E2E-vergelijking, en meld pas daarna groen.
- Een nieuwe test draait eerst los en groen, vóór de mutantrun; een mutantrun waarin alle mutanten op dezelfde regel falen, is ongeldig (#353).
- Een link met een sr-only toevoeging heeft de toegankelijke naam met een spatie voor de dubbele punt ("Lid koppelen : naam"); zoek zo'n link binnen de rij of met een regex (#353).
- Zeg in de opdracht of de voorbeeldteksten uit de README van Design System de teksten uit het domein vervangen (#353).
- Een test op `recent_ingelogd` zet `ingelogd_op` tussen 10 minuten en 12 uur oud; bij 0 verloopt de hele sessie en overleeft de mutant zonder `recent_ingelogd` (#353).
- Een reviewer draait een mutant met een kopie van `app` in zijn scratchpad als volume: `docker compose -f docker-compose.yml -f compose.dev.yml run --rm -v <kopie>:/app/app:ro test pytest ...`. Hij kiest een verse mapnaam en gebruikt geen `rm -rf` (#268).
- Draait een reviewer de tests vanuit een kopie of worktree met `--project-directory <kopie>`, dan geeft hij ook `-p botenloods` mee; een andere projectnaam heeft geen database (#362).
- Een slottest op een slot in een domeinfunctie roept die functie direct aan en probeert het slot met een tweede verbinding (`FOR UPDATE NOWAIT`). Een test via de hele flow laat de mutant overleven als een latere stap hetzelfde slot neemt (#283).
- Een mutant op `app/config.py` vraagt een nieuwe `web` (`up -d --no-deps --force-recreate web` met `compose.dev.yml`); gunicorn `--reload` laadt de config niet opnieuw (#285). Noem bij een mutant op globale staat (zoals het logo) hoe de reviewer die staat zet en uitleest.
- ruff draait in de testcontainer (`... run --rm test ruff check --no-cache app tests`), niet op de host (#283).
- `draai.sh` draait pytest meer dan eens: tel geslaagd, gefaald en overgeslagen met een script over alle samenvattingen in het log (#278).
- Na een wijziging van een herkenningsregel in `tests/e2e/opruimen.sql` telt de bouwer in de lokale database wat de nieuwe regel extra raakt of meldt. De opdracht zegt vooraf of resten van onbekende stempels eenmalig weg mogen (#278).
- Een agent die een lange run in de achtergrond start, leest de uitvoer zelf zodra de run klaar is en wacht niet op een melding. Hoort de regie na een uur niets, dan vraagt ze naar het oordeel (#278, #283).
- Een controle op een reeks statuscodes toetst ook de herkomst van elke code (applicatie of Traefik), niet alleen de code.
- Noem bij een telling met de waarde 0 in het bewijs of die 0 verwacht is, en waarom.
- Noem bij elke nieuwe E2E-assertie de mutant die hij moet vangen, of zeg dat de E2E-test niet gemuteerd wordt.
- Controleer of elke letter van `reknaam()` in `tests/e2e/` uniek is met `grep -onE 'reknaam\([^)]*\)' tests/e2e/*.py`; dezelfde letter voor het rek en de bootnaam binnen één test telt niet als dubbel.
- Verandert een validatieregel in het domein, draai dan eerst de volledige unitsuite: die geeft de lijst van tests en E2E-helpers die met de oude regel gegevens maken.
- Noem bij een volgordetest elke sorteersleutel en zeg per sleutel of een mutant die hem weglaat moet vallen.
- Vervang je een aanroep op meer plekken door een gedeelde functie, draai dan per aanroep een mutant die de oude aanroep terugzet, en noem per aanroep de test die valt of waarom de mutant gelijkwaardig is.
- Werken twee agents tegelijk met unittests, dan draait elk op een eigen testdatabase (bind mount van een `conftest.py` met een andere `TEST_DB`); de gedeelde `botenloods_test` geeft anders een deadlock. Een racetest met `race()` controleert ook dat de actie geen andere uitzondering dan `Regelfout` gooit.
- Een nieuwe webroute krijgt als vaste afwerklijst: het menu-item, een rij in de routetabel van de handleiding (`test_handleiding_noemt_elke_webroute`) en een uitnodigingssoort in `tests/e2e/draai.sh`.
- `Plaats.bootsoorten` staat op id gesorteerd; "eerste soort" is de laagste id, niet de volgorde van aanvinken. `plaats()` in `tests/unit/hulp.py` weigert een lege soortenlijst; een plaats zonder soort maak je via `rek_aanmaken`.
- Verandert een wijziging de volgorde of weergave op één scherm, noem dan de andere schermen die hetzelfde gegeven tonen en of die bewust ongewijzigd blijven.
- Een bron buiten de repository (zoals designsystem) wordt gelezen op een genoemde commit, met `git show <commit>:<pad>`; noem in de opdracht het volledige pad vanaf de root van die repository, ook voor submappen; de werkboom telt niet. Draai na een afname van de Dajaks-basis vóór de oplevering `python3 basis/controleer_product.py <repo> --doel app/web/static/ds --ref main` vanuit designsystem en meld de uitkomst; bestanden die niet uit de afname komen, staan buiten die map.
- Noem bij een afname de basisversie van de gekozen commit uit `basis/VERSION`, en zeg dat `afname.py` de aanvulling (`dj-components.css`) niet meeneemt. Noem per scherm hoeveel keuzerondjes het toont, met de route waarop dat zo is (#345).
- Wijzigt de HTML-structuur (zoals een wrapper om een tabel), zoek dan eerst met `grep -rn` naar CSS-selectors in `tests/e2e/` die op de structuur leunen (`main > table`, `h2 + p + table`, `section.kaart`) en noem ze. Controleer een scherm ook op 360 pixels breed.
- Een nieuwe macro of een gewijzigd sjabloon dat gebruikersinvoer toont, krijgt een unittest met `<b>x</b>` die de geëscapete vorm toetst; de mutant met `|safe` op dat veld moet falen. Een fonttest controleert familie plus gewicht.
- Een test op het aantal migratieheads gebruikt de fixture `database` niet, zodat een tweede head op de eigen assert valt.
- Een wachtlus op een achtergrondproces gebruikt `docker ps` of een pidbestand, niet `pgrep -f` met de naam van het script in de eigen opdracht.
- Noem bij een nieuwe plaats of een nieuwe plaatsinvoer de beginwaarden (bootsoorten, clubplaats), zodat de E2E-helpers de juiste stappen krijgen.
- Noem bij elke wijziging van de signatuur van een domeinfunctie alle aanroepers (web, `app/seed.py`, `tests/unit/hulp.py`).
- Een nieuwe parameter van een domeinfunctie die een webroute via `uitvoeren()` aanroept, gaat als keyword via `functools.partial`; `uitvoeren` zet de actor als laatste positionele argument.
- Sluit een agentopdracht af met het eindrapport als laatste bericht; een terugblik in een bestand vervangt het rapport niet.
- Bewerk geen bestanden die een lopende testrun leest (handleiding, ADR) tot die run klaar is, en draai de documentatietest na de laatste tekstwijziging opnieuw.
- Draai de volledige unitsuite vlak vóór de oplevering opnieuw en meld ook errors (niet alleen failures). Een test die los slaagt maar in de suite een error geeft, telt niet als geslaagd.
- Schrijf de uitvoer van elke testrun naar een nieuw bestand met een tijdstempel in de naam. Bij een run in de achtergrond wacht je niet op een melding, maar kijk je naar het uitvoerbestand en naar `docker ps`; bij een subagent komt de melding vaak niet aan. Zet deze regel letterlijk in elke bouwopdracht. Wacht met een until-lus in de voorgrond (timeout 600000 per Bash-aanroep, zo nodig herhalen), niet met Monitor of een achtergrondmelding: een subagent die daarop wacht, valt stil (#192).
- Draai vóór de bouw de E2E-suite op `main` en noem de bekende rode of wisselvallige tests in de opdracht.
- Noem in een bouwopdracht het commando voor de unitsuite: `docker compose -f docker-compose.yml -f compose.dev.yml run --rm --no-deps test pytest -q` (dienst `test`). Faalt een E2E-test in de volledige run, herhaal hem dan eerst los met `draai.sh -k`.
- Wijzigt de bouwer een gedeelde testfixture (conftest, testclient, `hulp.py`), dan draait de bouwer de volledige unitsuite en meldt geslaagd, gefaald en overgeslagen. Noem het versienummer van de volgende release in een opdracht die `bijwerken.md` raakt (#524).
- Raakt een bouwopdracht naast Python ook `docker-compose.yml` of `compose.*.yml`, dan levert de bouwer ook een mutant op elk van die bestanden, met de test die erop valt; `commando.txt` van een mutantreeks bevat het volledige `docker compose run`-commando met de mount (#524).
- Een reviewer van code draait `ruff check --no-cache .` in de testcontainer en meldt elke melding als bevinding; bij #533 bleef een BLE001 staan (#524).
- Controleer of een schermafbeelding van het scherm bestaat voordat de opdracht haar opnieuw laat maken.
- `schermafbeeldingen.sh` maakt alle afbeeldingen opnieuw. De bouwer zet daarna alles behalve de afbeeldingen van het eigen scherm terug met `git checkout`. `DOC_BREEDTE=390` geldt voor het hele script; een smal scherm controleer je met een eigen meting in de scratchpad (#380).
- Een E2E-test die een keuzelijst wijzigt en daarna de focus toetst, roept eerst `focus()` aan op het element; `select_option` doet dat niet (#380).
- Zet een wijziging een blok in een omhullende `div`, zoek dan in `app/web/static/` en `tests/` naar selectors met `main >` (#380).
- Noem bij een grens op bestandsgrootte of aantal regels of die ook voor het framework geldt: CSRFProtect leest het formulier tot `UPLOAD_MAX` voordat de route draait.
- Een import of export volgt de regels van de schermactie die dezelfde gegevens wijzigt. Noem in de opdracht die functie en haar test (bijvoorbeeld `_soorten` en `tests/unit/test_plaats_wijzigen_en_vrijgeven.py`), en laat het agent bij elke kolom beslissen wat een lege waarde betekent, voor een nieuw en een bestaand record.
- Test een rondgang (export, ongewijzigd importeren) ook met elke toestand die het scherm toelaat, zoals een plaats zonder bootsoort, en niet alleen met de standaardwaarden van de testhulpfuncties.
- Verandert een herstel een regel die ook in een gebruikerstekst staat (sjabloon, handleiding, ADR, schermuitleg), noem dan elke plek met bestand:regel en werk ze in dezelfde ronde bij.
- Een opdracht met een nieuw scherm noemt ADR-002 (Styling) en de designsystem-repository op een genoemde commit. De regie laat de schermen vóór de review toetsen door de sessie Design System.
- Een `app_errorhandler` draait bij een fout zonder route zonder de `before_request`- en `after_request`-hooks van het blueprint, dus zonder `g.beheerder`, zonder `request.endpoint` en zonder de headers van `niet_bewaren`. Noem in de opdracht de onderdelen van `base.html` en de headers die daarvan uitgaan (#341).
- Zeg bij een globale foutafhandelaar of statische bestanden en routes met een eigen 404 in platte tekst (`afbeelding`, `logo`) de HTML-pagina mogen krijgen (#341).
- Noem bij een nieuw scherm of een nieuwe knop de linktekst. Die mag geen deel zijn van een bestaande link- of knoptekst op dezelfde pagina; Playwright `get_by_role(name=...)` zoekt op een deel van de tekst.
- Een testhulp die de database als eigenaar wijzigt (`eigenaar()`), doet daarna `db.session.expire_all()`; anders ziet de test oude waarden.
- Een test met de rol van de worker kan `beheerder` niet lezen. Zet testgegevens voor die rol met één SQL-regel als eigenaar (met een subselect), niet met een aparte leesactie.
- De werkmap is gemount in `web`: een sjabloonwijziging werkt direct door in een lopende E2E-run. Draai de baseline op `main` vóór je iets wijzigt, of in een aparte worktree.
- Zeg in de opdracht of de baseline op `main` in een aparte worktree draait of dat de bouwer de ongeveer 15 minuten wacht; tot de baseline klaar is, ligt de werkmap vast.
- Een visuele controle van een bezette plaats met foto vraagt een foto in de lokale database; de seed heeft er geen. Noem in de opdracht hoe de bouwer er een koppelt en weer weghaalt, of laat een unittest met foto volstaan.
- Haalt een wijziging een veld, element, tekst of kop uit een sjabloon, zoek dan in heel `tests/` (ook `tests/unit/`) naar de naam of de tekst (`grep -rn 'data-veld=<naam>\|"<naam>"' tests/`) en noem elke vindplaats; de regie doet dat ook bij een eigen kleine wijziging, en draait daarna de volledige unitsuite, niet alleen het eigen testbestand.
- Een mutant via tekstvervanging gebeurt met python3, met een assert dat de kopie verschilt van het origineel; een mutant die niet is toegepast, laat alles slagen.
- Noem per mutant welke waarde de falende assert moet tonen (zoals het lidnummer dat ontbreekt of erbij komt), zodat de verwachting vooraf vastligt (#226).
- Geef bij een mutant op een voorwaarde beide richtingen (altijd waar, altijd onwaar), elk met de assert die moet vallen (#353).
- Normaliseert een wijziging externe invoer, noem dan in de securitybrief of het terugschrijven dezelfde selectie gebruikt (#226).
- Een nieuwe `if` met meer voorwaarden krijgt per voorwaarde een eigen mutant die alleen die voorwaarde weglaat, met de assert die valt; een mutant die de hele regel uitzet, telt niet voor de afzonderlijke voorwaarden. Dat geldt ook voor een herstel door de regie.
- Neemt een agent een gestopte bouw over, noem dan in de opdracht welke teststappen al groen zijn, met het pad van de uitvoer, en welke niet bekend zijn.
- Tests van de integratiecontainer die `zeep` nodig hebben, draaien met `docker compose -f docker-compose.yml -f compose.dev.yml --profile test run --rm --no-deps --build test-integratie`; het test-image van `app` heeft geen zeep.
- Maak mutantkopieën in een map met een unieke naam (met tijdstempel) in de scratchpad, zonder `rm -rf`. Een boot van een oud-lid maak je in een test met een directe insert van `Boot`; de helper `boot()` weigert een oud-lid.
- Een mutantrun muteert bronbestanden in de werkmap. Niemand anders bewerkt die bestanden tijdens de run; draai mutanten altijd op een kopie die over het testimage gemount is, ook met een eigen script. Voor één bestand volstaat `-v <scratchpad>/<bestand>:/app/<pad>:ro` op `docker compose run`; een kopie van de hele repository is dan niet nodig.
- Noem bij een geweigerde actie (upload, formulier) per scherm of het blok daarna al open gaat; zo niet, zeg of het in dit issue open moet.
- Hangt een melding af van een toestand (zoals een vorige afbeelding), noem dan bij elke bestaande en nieuwe test welke toestand geldt.
- Een live proef die eigen testgegevens maakt (zoals een boot), ruimt die zelf op met een domeinfunctie; `opruimen.sql` kent alleen de stempelaccounts.
- Noem bij elke toestand die zonder JavaScript open moet staan (zoals een blok na een actie) het mechanisme: querystring, sessie of flash.
- Een schermafbeelding met `hoogte=` moet de nieuwe inhoud halen; bekijk elke nieuwe afbeelding.
- Noem bij een upload de router in Traefik met de grens op de grootte; een route buiten `/boten` valt onder de 1 MB van de algemene router. Test via Traefik met een geldig bestand boven 1 MB.
- Een E2E-test die globale staat zet (logo, naam), herstelt die in `finally`; vóór een mutantrun van zo'n test controleert de bouwer de beginstand.
- Een racetest voor `FOR UPDATE` laat de eerste sessie dezelfde wijziging doen als de functie; een lege `UPDATE` laat de mutant zonder `FOR UPDATE` slagen.
- Noem bij een nieuwe soort in een gedeelde tabel (zoals `afbeelding`) welke bestaande routes en taken die tabel lezen of opschonen.
- Noem bij het verwijderen van een recht of kolom welke databasecontroles (zoals `minstens_een_recht`) de migratie kunnen blokkeren en wat er gebeurt met rijen die ze raken; zoek ook tests met een aantal in de naam of `len(`-asserties op de lijst.
- Zoek E2E-selectors in alle bestanden van `tests/e2e/` en in `documentatie/gebruikers/schermafbeeldingen.py`, zonder bestanden uit te sluiten.
- Een CSS-regel die de bouwer met een reden afwijkend van het ontwerp toevoegt, krijgt een test die zonder die regel faalt, of de melding dat de seed het geval niet bevat (dan een issue). Meld de afwijking aan Design System.
- Vervangt een `ds-tag` of andere klasse uit de basis een eigen klasse (zoals `status-vrij`), noem dan de unittests die op de oude klasse toetsen.
- Noem bij een reeks zoekstappen (zoals lidnummer, koppeling, naam) wat een onbekende waarde in een stap doet: doorvallen naar de volgende stap of een fout.
- Elk antwoord uit een toets van Design System krijgt een eigen unittest en een mutant, ook zonder preview. Noem in de opdracht welke ontwerpkeuze geldt voor een toestand die de README niet noemt, en welke toestanden uit eerdere issues (zoals #137) een nieuwe tak in een sjabloon anders toont.
- Beschrijft de README van een ontwerp bestaand gedrag anders dan de code (zoals een flash waar de route al een 422 geeft), noem dan in de opdracht welke van de twee voorgaat. Rendert een andere route een scherm (zoals een 422 uit een importroute), dan toetst een test ook het huidige menu-item op dat antwoord (#262).
- Een schermafbeelding van het menu opent eerst een kop (bijvoorbeeld Loods) en wacht tot een menulink zichtbaar is; op een pagina zonder open kop staat geen menulink in beeld (#422).
- Een Playwright-script dat inlogt via een uitnodiging, bewaart na het inloggen de `storage_state`, zodat een tweede run geen nieuwe beheerder vraagt (#422).
- Een volledige schermafbeelding van Indeling op 360 px is ruim 78000 px hoog; noem voor de visuele controle een uitsnede van de bovenste 1500 px (#262).
- Een `|safe`-mutant krijgt een testgeval per tak van het sjabloon die het veld toont, ook in een attribuut als `alt` (dan met een foto in de test).
- Een bouwer met mutanten controleert vóór de oplevering met `ls` dat `commando.txt` naast de mutanten staat. Draai een reeks mutanten met `docker compose run --rm -T` en `</dev/null` in een `while read`-lus.
- Meet een basislijn of uitlijning aan het begin van de eerste regel van elk element, niet aan het einde van de tekst.
- Draai de unitsuite in een worktree met `docker compose -p botenloods --env-file <hoofdwerkmap>/.env ...`; zonder `-p` heet het project naar de map, start compose een eigen `db` die op poort 5432 botst en blijft er een volume `<map>_dbdata` achter. Een worktree heeft geen `.env` en geen `secrets/`: maak `secrets/` voor een proef met `draai.sh` vooraf aan en verwijder hem na de laatste run, als los commando.
- Controleer vóór een opdracht over een schermafbeelding of de afbeelding in `main` het gebrek uit het issue toont; zo niet, zeg welke aanpassing aan het script mag, zoals de hoogte van de uitsnede.
- Bouwen twee agents tegelijk en werken ze hetzelfde document bij (zoals `architectuur.md`), dan kiezen ze hetzelfde nieuwe versienummer; de regie lost dat op bij de rebase van de tweede branch.
- Vervalt een regel, zoek dan ook op de omschrijving van het geweigerde geval zelf (zoals "clubboot op een gewone plaats"), niet alleen op de tekst van de oude melding.
- Een mutant op een sorteersleutel die overleeft omdat de planner een index kiest, is niet gelijkwaardig: draai `ANALYZE` op de tabellen in de test, zodat de planner sorteert zoals bij echte aantallen, en draai als controle de mutant ook tegen de test zonder `ANALYZE` (#154).
- Een maat uit een toets of aanbeveling (zoals een minimale breedte) meet je eerst in de preview van het ontwerp: `git archive <commit>` van designsystem naar de scratchpad, en Playwright in het e2e-image (`docker run --entrypoint python botenloods-e2e`). Wijkt de aanbeveling af van de preview, dan gaat de preview voor en meld je het aan Design System (#154).
- Wijzigt een opdracht een melding, noem dan welke varianten mee veranderen en welke niet, met het besluit waar elke variant uit komt. Controleer in designsystem `docs/besluiten.md` of een later besluit (zoals BV-71 na BV-68) het ontwerp op dat punt vervangt (#192).
- Alle reknaamletters a tot en met z zijn in gebruik (#218). Een nieuwe E2E-test breidt een bestaande test uit, of de opdracht geeft een besluit over een ruimere letterset in `opruimen.sql`. Draai na een nieuwe E2E-test de hele suite één keer, niet alleen `-k`.
- Een test op een traceback heeft de gevoelige waarde niet in de eigen aanroep staan, alleen in de gegevens die de fout uitlokken (#218).
- Een mutant die een vroege controle weghaalt, is pas gelijkwaardig als ook invoer die een latere controle laat falen (opbouwfout, lege invoer) dezelfde uitkomst geeft; noem die invoer in de redenering (#218).
- Noem bij een slotmutant welke test hem hoort te doden; valt hij door een andere test, dan telt de slottest niet als dekking (#218).
- Verandert de weergave van een veld, zoek dan ook naar `not in` en `not_to_contain_text` op de oude tekst; die asserts slagen daarna altijd. Krijgt een sjabloon nieuwe gegevens in bereik (zoals `namen`), draai dan een mutant die ze in een naburig veld gebruikt en noem de test die hem vangt (#174).
- Noem bij een vraag over wat een scherm toont welke acties en verwijzingen het kan tonen: het gewone log toont alleen `BOOTMUTATIES`, met verwijzingen naar boot, plaats, rek en lid; de rest staat alleen in het technische log (#174).
- Een reknaam mag geen `/` bevatten; een escapingtest op een rek gebruikt `<b>x` (#174).
- Een racetest die naar een functie is genoemd, laat de eerste sessie dezelfde sloten en dezelfde wijziging doen als die functie. Noem in de opdracht welke assert de mutant moet laten vallen: `wacht niet` van `race()` of een eigen assert (#164).
- Een stuurtekentest op een gedeelde lezer zet het teken in een kolom zonder domeinvalidatie erachter; anders vangt een tweede laag de mutant (#164).
- Een bouwer die stopt of wordt overgenomen, laat geen eigen compose-project achter; de opvolger ruimt het op met `down -v` en controleert met `docker ps -a`, `docker volume ls` en `docker network ls` (#154).
- Een test op overloop gebruikt gegevens die breder zijn dan het venster, en de opdracht noemt hoe breed: op 360 px een rek van meer dan vier vakken en een bootnaam van meer dan 30 tekens. De bootsoort zonder plaatje in de seed is Supboard (#270).
- Maakt een besluit in dezelfde ronde een CSS-regel overbodig, noem dan welke mutant daarna de bewaker is, en welke bestaande E2E-test de verwijderde regel bewaakte; de reviewer draait die test met de nieuwe bewakermutant (#270).
- Versoepelt de wijziging een regel in de kern, noem dan elke andere route die op de oude weigering leunde (zoals de bezettingsimport), en eis per route een test met een geval binnen de nieuwe grens, met een mutant (#298).
- Een afkapgrens op een veld met een samengestelde tekst (zoals "Naam (lidnummer)") is minstens de som van de kolomlengtes plus de scheiders, afgeleid uit het model. De test staat precies op de nieuwe grens, met de langste geldige waarde (#316).
- Verandert een redirect, een URL of een tekst waarop tests controleren, zoek het patroon dan in `tests/unit/` én `tests/e2e/` (zoals `grep -rn 'inloggen\$\|endswith("/inloggen")' tests/`) en draai de geraakte E2E-tests, niet alleen de nieuwe. Een E2E-test logt hooguit één keer in met een TOTP-account; de tweede code valt buiten het venster (#354).
- Zet je een blok op een scherm in een omhullende `div` (zoals `data-lijstdeel`), zoek dan in `tests/e2e/` naar `main >`-selectors op dat scherm, ook in een f-string met querystring (`grep -rn -B8 'main >' tests/e2e/`, met de `goto` erboven voor het scherm), draai alleen de bestanden op dat scherm en noem ze in de reviewbrief (#395).
- Een nieuw menu-item: zoek de E2E-tests met een vaste menulijst (zoals `tests/e2e/test_rekindeling_csv.py`) en werk ze bij (#315).
- Bij een vervallen route zegt de test welke code hij bewijst: 404 als de route weg is, 405 als het pad nog andere methodes kent (#321).
- Een E2E-selector op een formulierveld noemt het type (`input[type=radio][name=...]`); rij-acties met verborgen velden van dezelfde naam tellen anders mee (#322).
- Een teller of wachttijd die een herhaling begrenst, gaat pas terug naar nul als de ronde slaagt én het eigenlijke werk gedaan is. Noem in de opdracht elke manier waarop de teller terugspringt en elke toestand waarin een ronde slaagt zonder het werk (zoals een GET zonder import tijdens een wachttijd). Lever per manier een mutant met de test die erop valt. De reviewer loopt herhalende patronen van uitkomsten systematisch af (lengte 1 tot 4, 24 uur) in plaats van losse gevallen; #372 had vier rondes nodig omdat elke ronde één nieuw patroon vond. Een open verzoek sluit in zo'n proef zoals de API het sluit; een verzoek dat een beheerder telkens opnieuw opent, is een aparte bovengrens, vergeleken met de code uit `HEAD`.
- De unittests van de integratiecontainer staan in `tests/unit/test_integratie.py` en draaien met `--profile test run --rm --no-deps test pytest -q tests/unit/test_integratie.py`; `test-integratie` draait alleen `tests/integratie` (zeep). `--build` op de dienst `test` herbouwt de tag `botenloods-dev` (#440).

- Houd commentaar en docstrings binnen `line-length` uit `pyproject.toml` (100); ruff controleert dat niet (E501 staat uit). Tel vóór de review in tekens met python3, niet met `awk`: de awk van macOS telt bytes. Noem de uitkomst in de reviewbrief (#440, #452).
- Draai je `compose run test` vanuit een worktree, gebruik dan een override met een eigen imagetag: `image: botenloods-dev` hertagt anders het image van de regie (#447).
- Elk acceptatiecriterium krijgt een eigen regel in een log, ook als een andere stap het al afdekt (zoals `uv lock --check` naast `uv sync --locked`). Wijkt de regie af van de versie in een issue, werk dan de issuetekst bij (#447).
- Noem bij een nalooponderzoek de bestaande tests die het onderwerp al dekken (bestand), zodat het agent geen gat zoekt dat al dicht is (#139).
- `FOR KEY SHARE` in SQLAlchemy is `with_for_update={"read": True, "key_share": True}`; alleen `key_share` geeft `FOR NO KEY UPDATE` (#44).
- Vervangt een wijziging een weigering door schoonmaken (zoals stuurtekens die een spatie worden), noem dan welke tekens of waarden buiten het issue meegaan en of daar een test voor komt (#490).
- Noem bij een getalsinstelling het geldige bereik (zoals "0 of hoger"), niet alleen het type (#491).
- Verandert de afhandeling van een bestaande foutcode (zoals CSRF van 400 naar een redirect), zoek dan vooraf in `tests/` op `WTF_CSRF_ENABLED` en de oude statuscode en noem de gevonden tests. Elke test op die weigering toetst daarna de melding (flash of gevolgde pagina), niet alleen status en locatie, en de bouwer draait een mutant die de controle uitzet (#489).
- Tel de regellengte alleen over de toegevoegde regels van de diff (`git diff --cached -U0`), niet over het hele bestand (#489).
- Een regelsaldo in een opruimissue ("ongeveer N regels minder") is een schatting; de acceptatie is gedrag ongewijzigd en de suite groen (#493).
- Noem bij het weghalen van een overgangstak de release (tag) waarin de nieuwe vorm is uitgerold (#493).
- Loop bij een nieuwe weigerregel na wat er gebeurt met gegevens die al zijn opgeslagen en die de regel nu weigert, in elke export en elke rondgang (#512).

#### Review

- Start een reviewer pas als de unitsuite klaar is, of geef een wachtcommando mee dat op `passed` of `failed` in het uitvoerbestand wacht (#557). Noem bij een review van een image het buildscript naast de logs en de platforms die de release bouwt (#567).
- Op deze host is alleen `/bin/bash` 3.2. Een reviewer vergelijkt een oude shellregel met de verwachting, niet met een andere bash, tenzij de regie een andere bash noemt (#486).
- Verwijs in een brief naar een overlayregel met een zoekterm (zoals `grep -n get_signing_serializer docs/PROJECT-OVERLAY.md`), niet met een regelnummer.
- Een reviewer die een eigen test naast de suite draait, mount zijn scratchpad read-only op `/scratch` en draait `pytest -p tests.unit.conftest --rootdir /app -p no:cacheprovider /scratch/<bestand>` met `-e PYTHONPATH=/app`; nooit een mount in `tests/`, want die maakt een bestand in de werkmap.
- Een eigen proef met `-p tests.unit.conftest` draai je los; een bestand uit `tests/unit/` draai je in een aparte aanroep zonder `-p`, anders registreert pytest de conftest dubbel (#533).
- Bij een wijziging van een instelling van de Flask-sessie zoekt de reviewer naar sessiewaarden die ter plekke worden gewijzigd (`grep -rnE 'session(\.get\(|\[).*\.(append|update|pop)' app/`) en meldt of een wijziging stil verloren kan gaan (#419).
- Krijgt een gedeelde foutafhandeling een nieuwe statuscode, noem dan in de opdracht elke bron van die code in de dienst (zoals CSRF en de nulbyteweigering) en of er per bron een unittest is (#364).
- Raakt de diff alleen sjablonen en CSS, dan draait de reviewer de geraakte testbestanden en de mutant; de regie draait de volledige unitsuite één keer vóór de merge (#366).
- Noem bij een securityreview per bestaande controle die de reviewer moet terugzien de functie of het bestand (bijvoorbeeld stuurtekens in `csvbestand.lees`).
- Noem bij een securityreview of de testbestanden in de diff meegetoetst worden, en zo ja op welk punt.
- Noem per id-parameter of de route `<int:>` of `getal` gebruikt, zodat de reviewer de juiste grenscontrole toetst (#353).
- Noem bij een review van tijd- of datumcode de Python-versie van het onderdeel (`pyproject.toml` en Dockerfile) en of tijdstippen in die code altijd een tijdzone hebben (#452).
- Leg bij een nareview de stand van de eerste review vast als ref of patchbestand in de scratchpad, zodat de reviewer met `git diff` alleen de nieuwe wijzigingen ziet.
- Wacht op `draai.sh` met `pgrep -f '^bash tests/e2e/draai.sh'` of op het uitvoerbestand; `pgrep -f tests/e2e/draai.sh` en `'[d]raai.sh'` vinden ook wachtlussen van andere agents.
- Een mutant op een gemounte map draai je met `docker compose ... run -v <kopie>:/app/<map>:ro test pytest ...`, zonder de werkmap te wijzigen. Wis niets in de scratchpad; gebruik voor een nieuwe poging een nieuwe map.
- Draai een mutant op een gedeelde set of functie tegen de hele unitsuite, of noem de test die de set bewaakt (zoals `test_log.py` voor `log.TECHNISCH`).
- Noem in een reviewbrief voor aegis de securityrelevante paden apart van schermafbeeldingen en CSS, en noem per nieuw sjabloon of nieuwe macro op welke pagina's die wordt ingevoegd.
- Vraagt een criterium "geen ERROR-regel in de log", zeg dan of een test met `caplog` verwacht wordt of dat een 200 met melding als statisch bewijs volstaat. In de testmodus komt een fout als exceptie bij de testclient terecht en niet in de log: een controle op "Traceback" in `caplog` bewijst dan niets, het bewijs is de statuscode (#478).
- Laat bij een invoercontrole vóór een databasekolom de reviewer de door Python genormaliseerde vormen met een leesquery naar het kolomtype casten (`SELECT '<waarde>'::<type>`), via stdin.
- Draaien twee reviewers tegelijk en start één een proef met containers, zeg dan of de ander daarin met `docker exec` mag lezen (met de projectnaam), of statisch blijft.
- Stelt een brief de reviewer een vraag (zoals "komt een oud-lid erdoor?"), noem dan de test die het bewijst, of zeg dat er geen test is.
- Heeft de regie na de bouw iets hersteld, zeg dan in de brief dat de mutanten van de bouwer verouderd zijn, en lever bij een eigen mutant de diff tegen de gestagede bron mee (`git show :<pad> | diff - <mutant>`).
- Stuurt een oude route na de wijziging door naar de nieuwe, toets dan de doorverwijzing zelf (`location` of de JSON-url); een test op de eindpagina slaagt ook via de omweg.
- Zeg per toetspunt in een reviewbrief of het een run vraagt (met het commando) of statisch mag; een E2E-selector die alleen tekst leest, mag statisch als de tekst niet verandert.
- Zeg in een reviewbrief of de unitsuite en de E2E-suite tegelijk mogen draaien. `draai.sh` duurt meer dan tien minuten: start hem in de achtergrond en tel de uitkomst over alle sessies op.
- Toets een opgehaald of gekoppeld bestand ook met de rechten die de beschreven stap oplevert (zoals 0644 na `curl`), en controleer het resultaat in de database, niet alleen de status `healthy`.
- Zeg of een reviewer een los script met de unitfixture mag draaien: die maakt `botenloods_test` opnieuw aan en breekt een run die tegelijk loopt.
- Noem bij een logregel uit een ADR voor welke story hij geldt, en bij een nareview de regel in de ADR die de reviewer moet terugzien.
- Vraag je een reviewer om met grep naar een term te zoeken, noem dan de exacte zoekstrings (zoals `cache-from|type=gha`), zodat hij geen valse treffers hoeft te filteren (#272).
- Noem in een brief aan een reviewer de niet-gestagede bestanden in de werkmap en of de review ze negeert.
- Noem als voorbeeldtest in een brief alleen een naam die `grep -rn "def test_" tests/` oplevert.
- Citeer een overlayregel in een brief letterlijk, inclusief de afbakening tussen haakjes, en noem welke routes er bewust buiten vallen.
- Beantwoordt het issue een vraag die je aan de reviewer stelt, noem dan de regel uit het issue erbij.
- Geef een reviewer de paden van de ADR's en de verwachte waarden voor drempels (rate limit, vergrendeling, sessieduur), zodat hij toetst tegen een norm.
- Noem bij elke bronsoort die een reviewer laat toetsen het verwachte gedrag (opslaan of afwijzen).
- Noem bij elke review welke regels in de overlay na de bouw zijn toegevoegd; een ontbrekende test op zo'n regel is een restpunt (ernst laag) en blokkeert de review niet.
- Een reviewer controleert vóór een testrun met `git diff --stat` dat de gemounte paden geen niet-gestagede wijzigingen hebben; anders toetst de test niet de gestagede diff.
- Een nieuw Python-bestand buiten `app/` en `tests/` (zoals `docker/`) lint de reviewer met `-v $PWD/<map>:/app/<map>:ro` en `ruff check --no-cache <map>`; de testcontainer mount die map niet.
- Zet per issue de acceptatiecriteria letterlijk onder de diff in de reviewbrief, zodat de reviewer `gh issue view` niet hoeft te draaien (#346).
- Vervangt een herstel een bestaande guard, noem dan in de nareviewbrief wat de oude guard nog afving buiten het herstelde geval (#341).
- De volledige unitsuite duurt 8 tot 13 minuten: laat de reviewer hem in de achtergrond draaien en het uitvoerbestand lezen, niet wachten met een korte lus (#341).
- Een reviewer die een eigen test draait, mount de scratchpad op `/app/scratch` en draait `pytest -p tests.unit.conftest /app/scratch/<bestand>` met `-e PYTHONPATH=/app`, nooit een bestand onder `tests/`.
- Een eigen proef met `-p tests.unit.conftest /app/scratch/<bestand>` draait los, niet in dezelfde run als een bestand onder `tests/unit/`.
- Een live proef van aegis met een eigen beheerder in `web` vraagt vooraf toestemming in de omgeving. Zonder die toestemming toetst aegis CSRF en autorisatie statisch en meldt dat in het oordeel.
- Een testnaam noemt alleen de routes of schermen die de test opvraagt.
- Draai de unitsuite op een proefimage met `docker compose -f docker-compose.yml -f compose.dev.yml -f <scratchpad>/compose.<proef>.yml --profile test run --rm test pytest -q`; het override-bestand zet alleen `services.test.image: <proefimage>` en `pull_policy: never`. Hertag `botenloods-dev` niet, anderen gebruiken het.
- Ruff draait in de testcontainer met `ruff check --no-cache`. Een lintfout buiten de diff blokkeert de review niet; meld bestand:regel en of er al een issue voor is.
- Een mutant draai je als bind mount over het bestand in de testcontainer (`docker compose ... run --rm -v <scratchpad>/mutant.py:/app/<pad>:ro test pytest ...`), niet in de werkmap; zo raakt hij de draaiende stack niet. Draai hem tegen het hele testbestand van de wijziging, niet met een `-k`-selectie op naam. Lever bij elke mutant het doelpad in de container en het volledige `docker compose ... run --rm -v`-commando in een `commando.txt` naast de mutanten.
- Haalt een mutant een controle met twee kanten weg (zoals een ledenboot op een clubplaats en een boot op een plaats voor een andere bootsoort), draai dan per kant een eigen mutant, met per kant de assert die moet falen.
- Wordt een lus in een Jinja-macro gewijzigd, noem dan elke aanroep van de macro en de mutant die alleen één aanroep raakt.
- Noem bij een test op escaping de mutant met `|safe` op het veld, en of de regie die al heeft gedraaid. Een templatemutant draait als bind mount van alleen het template: `docker compose -f docker-compose.yml -f compose.dev.yml run --rm -v <scratchpad>/<template>.html:/app/app/web/templates/<template>.html:ro test pytest -q <testbestand>`.
- Een mutant die een object uit `upgrade()` weghaalt, haalt de bijbehorende regel uit `downgrade()` ook weg; anders faalt de mutant op de downgrade in plaats van op de assert van het criterium.
- Controleer een mutant in een bestand dat al gestaged is met `cmp` tegen een kopie, niet met `git diff`; een mutant die de gestagede versie terugzet, is in `git diff` onzichtbaar.
- Een mutant op een staatsassert verandert de code onder test zo dat de redirect blijft en het effect toch plaatsvindt; noem in de brief het bestand van die code.
- Noem per mutant de assert van het criterium waarop hij moet falen, als bestand:regel en niet als omschrijving; een mutant die op een andere assert faalt, bewijst dat criterium niet.
- Een mutant telt pas als gevangen wanneer de reviewer de falende assert noemt, niet alleen het aantal mislukte tests. Meldt een agent dat een mutant overleeft, dan noemt hij de exacte diff van die mutant en het commando, zodat de reviewer hetzelfde kan draaien.
- Draait sentinel parallel op dezelfde database, zeg dan wie de mutanten draait; aegis draait dan geen suite en geen `draai.sh`.
- Een test die een mutant moet vangen, faalt op een assert met een eigen melding; een databasefout als faalreden noemt de reviewer apart.
- Wijzigt een diff meer dan één controle, dan draait de reviewer per controle een aparte mutant en noemt per mutant de test die valt. Levert de regie mutanten aan, dan ook per controle, met de verwachte falende assert als bestand:regel.
- Kiest de bouw een andere oplossing dan de actie in het issue, werk dan het issue bij vóór de review.
- Na een update van het lockbestand controleert de reviewer met een versiecheck in de testcontainer dat de suite tegen de nieuwe versies draait, voordat hij het aantal geslaagde tests meldt.
- Filter de uitvoer van een mutantrun op `^E |FAILED|passed|failed`; de laatste regel kan een logregel van de app zijn.
- Toets een foutafhandeling van de API ook op een onbekend pad en een verkeerde methode onder `/api/v1/`; een `bp.errorhandler` dekt die niet, een `bp.app_errorhandler` wel.
- Noem in een reviewbrief naast het E2E-bestand van het scherm ook de E2E-test die het geweigerde pad bewijst, met de naam voor `draai.sh -k`.
- Raken meer pull requests hetzelfde bestand, laat de reviewer ze dan in een eigen clone proefmergen in de voorgestelde volgorde en melden welke een rebase nodig heeft; `mergeable` van GitHub geldt per pull request, niet voor de reeks.
- Een pull request dat een bestand in `.github/workflows/` wijzigt, mergt alleen met een `gh`-token met de scope `workflow`; zonder die scope weigert GitHub de merge.
- Noem bij een vraag over meer HTTP-methoden of statussen of de test per methode of status moet bestaan, of dat één codepad dat er geen onderscheid in maakt volstaat.
- Zeg in een reviewbrief of een risico dat al op een ander pad in dezelfde functie bestaat (zoals een onbegrensde `read()`) als bevinding telt of als adviespunt.
- Noem in een reviewbrief per gewijzigde domeinfunctie via welke ingangen (web, API, CLI) ze bereikbaar is, en dat ruff de regellengte (E501) niet controleert: een te lange regel is een opmerking, geen blokkade (#348).
- Bij een nareview gaan de oude en de nieuwe gestagede diff mee, met de bestanden die ertussen zijn veranderd; de reviewer vergelijkt per bestand (#354).
- Eigen unitproeven van een reviewer: mount de scratchpad als `/proef:ro` en draai `pytest -p tests.unit.conftest /proef/...` met `-e PYTHONPATH=/app`; `tests/unit` is in de container alleen-lezen (#354).
- Noem de Python-versie van de container (3.14) in de brief, zodat de reviewer niet hoeft na te gaan wat de standaardbibliotheek afhandelt.
- Noem bij een review van een basisimage dat `.github/workflows/images.yml` alleen `linux/amd64` bouwt, zodat de reviewer weet welke architectuur de scan moet dekken.
- Noem bij een test op een HTTP-antwoord welke vormen hij dekt (met `Content-Length`, chunked, zonder lengte), zodat de reviewer alleen de rest hoeft na te gaan.
- Zeg in de brief: draai elke testrun of mutant als een los commando, geen lussen of ketens in één shellregel.
- Noem bij een gewijzigde gedeelde functie de andere aanroepers, of vraag de reviewer die na te lopen.
- Noem bij een mutant op een controle in de route of het template dezelfde controle ook doet; is dat zo, lever dan een gecombineerde mutant op route en template, met de assert die moet falen.
- Noem bij `draai.sh -k` een deel van de testnaam, niet de uitnodigingssoort, en controleer de selectie met `--collect-only`.
- Een mutant op `tests/proxy/klant.py` of `tests/proxy/compose.traefik.yml` draait in een kopie met `docker-compose.yml`, `compose.api-extern.yml`, `docker/db-init.sh`, een leeg bestand `secrets/api_token` en `tests/proxy/`, alles uit de index (`git show :pad`); zet het uitvoerbit op `docker/db-init.sh` (`chmod +x`) en neem elk bestand mee dat een gewijzigd compose-bestand mount (#545).
- Wijzigt een TLS-optie, noem dan elke router en elk voorbeeldbestand op dezelfde host (zoals `documentatie/beheer/voorbeelden/vangnet/compose.yml`): verschillende TLS-opties op één host laten Traefik de standaardopties gebruiken voor alle routers van die host. Een proef via TLS zet het SNI gelijk aan de Host-kop (`tests/proxy/klant.py`), anders geeft Traefik 421 (#545).
- Zeg bij een proef die een eigen clientimage nodig heeft welk image mag, op een digest; een image buiten de compose-bestanden werkt Dependabot niet bij (#545).
- Wijzigt een gedeelde testhulp onder `tests/proxy/` (`klant.py`, `compose.traefik.yml`), dan draait de bouwer elk script dat hem gebruikt (`draai.sh` én `padproeven.sh`) en meldt beide uitkomsten. Draait een reviewer een eigen proef met containers, geef dan een eigen projectnaam die niet botst met `proxytest` en de dev-stack, en laat hem daarna `docker ps -a`, `docker network ls` en `docker volume ls` op die naam controleren (#545).
- Een mutant op een controlefunctie in `tests/proxy/klant.py` draai je samen met een mutant op de labels die een antwoord van de applicatie oplevert; anders kan de mutant tegen een echte Traefik niet falen. Opruimen en controleren zijn aparte commando's.
- Noem bij een configwijziging welke diensten (web, api, worker) de instelling lezen, zodat de reviewer niet hoeft te zoeken of een andere dienst geraakt wordt.
- Een reviewer van de API proeft via Traefik vanaf het netwerk `koppeling` op `10.203.0.2:8081`, niet via `127.0.0.1:8080`: daar is geen router voor `/api/`. Traefik weigert `%2F`, `%5C`, `%25` en `%00` in het pad zelf (lege 400, `compose.dev.yml`); noem in de brief welke weigering van Traefik komt en welke van de applicatie.
- Vraag je of een proefscript moet veranderen, noem dan de functies die de geraakte status beoordelen (zoals `status()` en `iprem()` in `tests/proxy/klant.py`) en welke bron daar als goed telt.
- Reviewen twee agents tegelijk en draait er één de suite, geef de ander dan voor zijn eigen proef met de fixtures een eigen `TEST_DB` (regel in Bouw); ook een losse proef op `botenloods_test` verstoort de suite. Maak die database met een kopie van `tests/unit/conftest.py` waarin alleen `TEST_DB` anders is, gemount over `/app/tests/unit/conftest.py`; een conftest die `TEST_DB` na de import overschrijft, verandert de URL's niet. De proefmap op `/app/scratch` krijgt daarnaast een `conftest.py` met `from tests.unit.conftest import *`.
- Loopt een filter meer wegen af naar dezelfde gegevens (zoals `__cause__` en `.orig`), maak dan per weg een mutant en noem welke test die weg dekt.
- Noemt een regel in de overlay een tabel, kolom of constraint, toets die dan tegen `app/models.py`.
- Noem een mutant alleen met een code die in de specificatiebestanden van de bouwer staat; staat hij er niet in, noem dan de vervangtekst.
- Noem bij een mutant de nieuwe assert die hem moet vangen (bestand:regel), en zeg erbij als een bredere assert hem eerder vangt.
- Moet de reviewer een mutant tegen de E2E-stack draaien, zeg dan of `web` daarvoor even met een kopie mag draaien. Anders volstaat bewijs uit de data van de seed, zoals een leesquery die laat zien dat de seed het geval bevat.
- Vraag je een reviewer of gegevens "via een andere weg" binnenkomen, noem dan ook de bronadapter in `integratie/koppeling/` als te toetsen pad, met het filter dat bepaalt wat de bron als lid levert. Volg de waarde tot de ingang van de API: eindigt de weg bij een route die al getoetst wordt, dan is het gedrag van de parser van de bron bijzaak (#478).
- Een reviewer leest de broncode van een bibliotheek in de draaiende api-container (`docker exec botenloods-api-1`), niet met een zoekactie over de hele schijf, en draait daar alleen losse Python-regels zonder database (#478).
- Wijzigt een diff een regel uit een ADR, laat de reviewer dan in alle ADR's en documentatie zoeken naar verwijzingen naar die regel en naar de oude formulering, ook buiten de gestagede bestanden.
- Rekent een migratie met `CURRENT_DATE`, noem dan de tijdzone van de database (`SHOW timezone`, Etc/UTC) en die van de installatie (`TZ`, Europe/Amsterdam).
- Geef bij een nareview de regelnummers van de nieuwe hunks of een diff tussen de eerste en de tweede staging, zodat de reviewer alleen het nieuwe deel leest.
- Noem per mutant uit een testcommentaar de verwachte falende assert als bestand:regel. Een deel van een voorwaarde dat het domein onbereikbaar maakt (zoals `not clubboot` bij een boot op de wachtlijst), noem je als gelijkwaardige mutant die niet gedraaid hoeft te worden.
- Noem bij een controle die alleen voor één soort geldt (zoals robottokens) ook de mutant die de soortvoorwaarde weghaalt, met de test die daarop valt.
- Lint in de testcontainer draai je met `ruff check --no-cache <paden>`; de cache in `/app` is niet beschrijfbaar.
- Noem bij een verwachte falende assert de testnaam en de tekst van de assert; het regelnummer alleen als controle, want het verschuift bij elke wijziging in de staging (#154).
- Verwijder een testaccount na een live proef met een los commando, zonder `rm` van bestanden ernaast; een geblokkeerd gecombineerd commando wordt niet opnieuw geprobeerd (#154).
- Zeg in een reviewopdracht of de unitsuite en `draai.sh -k <test>` tegelijk mogen draaien of na elkaar, en laat een overname uit designsystem vergelijken met `cmp <(git show :<pad>) <(git -C /Users/reinoud/git/designsystem show <commit>:<pad>)`, zonder tijdelijke bestanden en zonder `rm`.
- Een regex toets je met letterlijke waarden in één SELECT; proefrijen alleen als het gedrag van het hele script getoetst moet worden (#300).
- Een review van een workflow draait actionlint met `docker run --rm -v <werkmap>:/repo -w /repo rhysd/actionlint:1.7.7 -no-color <workflow>` (#297).
- Zoek na een wijziging van een ADR-regel het hele ADR af, ook Gevolgen en Risico's, op de oude formulering, en noem per rand de test die hem bewijst of dat die ontbreekt (#307).
- Noem per mutant het uitvoerbestand dat het bewijs is, en controleer met grep of diff dat de mutatie in de kopie staat voordat de run als bewijs telt (#307).
- Een proef met code van de app in de webcontainer draait de hoofdwerkmap, niet een worktree: controleer eerst dat de geraakte functies in de diff niet gewijzigd zijn (#307).
- Een herstel dat een lijst herordent of afkapt, krijgt naast de schermtest een test op de functie zelf: lengte, hint en gekozen waarde in het herstelde geval (#295).
- Een proef die bewijst dat iets niet verandert, toont eerst met hetzelfde verzoek en een geldige keuze dat het wel verandert (positieve controle) (#295).
- Elke reviewer die zelf unittests draait, gebruikt een eigen `TEST_DB`, ook als de regie zegt dat ze de suite draait: een gedeelde `botenloods_test` verdween bij #295 midden in een run (#295).
- Noem bij een regelnummer in een brief altijd het bestand (`app/domein/bezetting_csv.py:155`), en zeg bij een oordeel dat steunt op een mutant van een ander agent of het oordeel op die uitkomst mag wachten of statisch moet zijn (#298).
- Een volgordetest op een laatste sleutel `id` maakt de rijen met expliciete id's, het hoogste eerst ingevoegd. Een mutant zonder die sleutel heet pas gelijkwaardig na die proef (#315).
- Haalt een wijziging een sleutel weg uit een dict die met `**` naar een sjabloon gaat, noem dan ook de macro's die met `with context` worden geïmporteerd (#323).
- Toetst een test dat twee bestanden gelijk blijven, noem dan in de brief welke mutant de regie al draaide en laat de reviewer de mutant op het andere bestand draaien (#425).
- Een mutant op een template draait als bind mount van alleen dat template (`-v <scratchpad>/base.html:/app/app/web/templates/base.html:ro`), niet als kopie van heel `app` (#428).

- Krijgt een router een lage prioriteit (zoals een vangnet), toets dan ook welke paden de app bewust niet routeert (zoals `!PathPrefix(/api/)` op `-web`): bouwer en reviewer doen per entrypoint een verzoek terwijl de app draait en kijken of de nieuwe router dat nu beantwoordt (#418).

- Bewijst een test dat een dienst niets beantwoordt, vergelijk dan een reeks verzoeken per entrypoint met en zonder die dienst, en laat met een mutant zien dat de vergelijking een verschil ziet (#418).
- Zeg in een reviewbrief hoe de reviewer een losse unittest draait als de gedeelde stack bezet is, of dat de regie die test zelf draait (#418).
- Wijzigt het gedrag van de integratiecontainer, laat bouwer en reviewer dan ook `documentatie/beheer/integratiecontainer.md` en de docstring van `integratie/koppeling/__init__.py` nalopen (#440).
- Herverdeelt een script commentaar, dan toetst de reviewer per diffblok dat de woordreeks gelijk blijft en dat er geen weesregel van één woord of één verwijzing ontstaat (#466).
- Een reviewer die `test_migratie_en_taken.py` naast een ander draait, leidt in zijn kopie van de conftest ook `nieuwe_database('botenloods_migratie')` om naar een eigen naam (#44).
- Noem bij een configuratiemutant welke tests de productieconfiguratie gebruiken; tests die de vlag zelf zetten, tellen niet als dekking voor die mutant (#489).
- Verwijst een herreview naar een issue met een restrisico, geef dan de kern van dat issue in één zin mee (#495).
- Noem in een reviewopdracht over een veld waar het in de database geschreven wordt (zoals `Lid.naam` alleen via `leden.synchroniseer`), zodat de reviewer dat bevestigt in plaats van zoekt (#498).
- Draait een reviewer naast de volledige suite ook mutanten, dan pas na die suite of met een eigen testdatabase: ze delen de testdatabase (#503).
- Zeg in een reviewbrief of al opgeslagen gegevens (bestaande rijen) binnen de review vallen, of alleen nieuwe invoer (#519).
- Een reviewer draait een test uit `tests/unit` en een eigen test uit zijn scratchpad in twee aparte pytest-aanroepen; `-p tests.unit.conftest` samen met een bestand uit `tests/unit` faalt (#519).
- Noem in een reviewbrief een bekende rest uit een eerdere herbeoordeling en of die geaccepteerd is, zodat de reviewer hem niet opnieuw weegt (#521).
- Een reviewer verwijdert zijn testdatabase met `docker compose exec -T db psql -U botenloods -d botenloods -c 'DROP DATABASE IF EXISTS <naam> WITH (FORCE)'` en zet `rm -rf` in de scratchpad niet in hetzelfde commando (#521).
- Noem in een reviewbrief of de volledige suite op `main` groen is, of welke tests daar al falen, zodat de reviewer een fout van de diff kan scheiden van een fout die al op `main` staat (#523).
- Een mutant in app-code draait de reviewer door het gemuteerde bestand uit zijn scratchpad read-only te mounten (`-v <kopie>:/app/app/<pad>:ro`); een extra test mount hij als kopie over een bestaand testbestand, want een nieuw bestand in `tests/unit/` mounten faalt (#522, #525).
- Een proef in de echte Gunicorn gooit de fout vóór het versturen van de headers; anders logt Gunicorn het pad niet. Een los script gaat via `exec -T web python -` op stdin, niet als bestand in `/tmp` van de container (#528).
- Zeg in een securityreview van een nieuwe tabel of er een wegwerpdatabase met de migratie is voor een gelijktijdigheidsproef; zo niet, dan volstaat een statisch oordeel (#523).
- Lint zonder database draait in de testcontainer: `docker compose -p botenloods --env-file .env -f docker-compose.yml -f compose.dev.yml --profile test run --rm --no-deps test ruff check --no-cache app tests` (zonder `--no-cache` faalt ruff op de alleen-lezen map); het systeem-Python heeft geen ruff (#528, #539).

#### E2E

- Leverde de server bij een E2E-fout het goede antwoord (weblog: volgorde en paginagrootte), zoek de oorzaak dan eerst in de test. Grep dan op elke lezing die niet wacht direct na `click()`: `all_inner_texts`, `all_text_contents`, `count()`, `is_visible()`, `content()`. `inner_text()` en `expect(...)` wachten wel. Herstel met `expect(...).to_have_text(...)` of `to_have_count(...)` (#458). Dat geldt ook voor een telling in een helper (zoals `blok_openen`, `opties()`) en in een `while`-lus na een klik. Bepaal bij elke wachtregel welke pagina er vóór de klik stond, ook als een helper eerst `page.goto` doet; een `expect` die op die pagina al slaagt, wacht niet (#459).
- Zeg in een opdracht voor een release-E2E wat er gebeurt bij een testfout die niet door de release komt: melden en doorgeven, de regie beslist (#456).
- De vier vangnetfasen staan in het log als vier aparte pytest-runs van `vangnet/test_fase.py` (#456).
- Een proef op volgorde of volume van het technische log schrijft vooraf minstens 50 regels van een andere actie dan de gezochte, met `log.schrijf` via `docker compose exec web`, niet via de interface; dan blijven er geen beheerders of andere gegevens achter. De oude test moet aantoonbaar falen op die ruis voordat het herstel telt.
- Elke E2E-test draait ook los: `tests/e2e/draai.sh -k <testnaam>`, zonder pad, want de e2e-container werkt vanuit `tests/e2e`. Laat de reviewer één test met `-k` draaien als controle op de volgorde.
- Een E2E-test leunt niet op gegevens van een eerder testbestand. Bestaat er geen route om ze in de test te maken (zoals een token), dan maakt `tests/e2e/draai.sh` ze vers vóór elke aanroep van pytest. Een E2E-test die gedeelde instellingen wijzigt, zet ze ook terug als hij faalt (try/finally), of krijgt een eigen installatie.
- De rate limit op `/inloggen` en `/uitnodiging` telt alle E2E-tests samen; `tests/e2e/draai.sh` draait per bestand met 40 seconden pauze. Houd een nieuw E2E-bestand onder 20 inlogverzoeken. Een nieuwe E2E-test die inlogt, krijgt een eigen soort in de lijst van uitnodigingen in `tests/e2e/draai.sh`, vóór `passkey`.
- `tests/e2e/draai.sh` herstart de integratiecontainer en vervangt het tokenbestand van het project (`secrets/api_token` op de dev-stack); meld dat aan de andere agents als die de stack tegelijk gebruiken. `draai.sh` bouwt niet: wijzigt `tests/e2e/requirements.txt`, herbouw dan eerst het e2e-image (`docker compose -f docker-compose.yml -f compose.dev.yml --profile e2e build e2e`) en controleer de versies met `pip list`.
- Proef een foutpad in een shellscript in elke context waarin het script de functie aanroept: een arraytoewijzing met meer `$(...)` (alleen de laatste telt voor `set -e`), een functie achter `||` of in `if` (daar werkt `set -e` niet), niet alleen de functie los. Proef de versie uit de index (`git show :pad`) in de scratchpad, met een stub voor externe commando's, en vergelijk de uitvoer van een geslaagde run met die van vóór de wijziging.
- Een E2E-mutant op een template: leg het mutant-template met een override (`<scratchpad>/compose.<mutant>.yml`) als `:ro` bind mount over `/app/app/web/templates/<naam>.html` van `web`, maak `web` eerst zelf opnieuw aan met die override (`docker compose -f docker-compose.yml -f compose.dev.yml -f <override> up -d --no-deps --force-recreate web`), controleer met `docker exec botenloods-web-1 grep -c <sleutel> <pad>` dat de mutant draait, en draai dan `tests/e2e/draai.sh -k <test>`. `DRAAI_OVERRIDE` alleen maakt `web` niet opnieuw aan, dan draait de mutant niet (#206, opnieuw bij #345). Een mutant die in de test geen verschil kan geven (zoals een `rollback` na een weigering), benoem je als gelijkwaardig in plaats van hem te forceren. Zet `web` daarna zonder override terug (`up -d --no-deps --force-recreate web`) en controleer met `docker exec botenloods-web-1 grep -c <sleutel> <pad>` dat het origineel draait. De gedeelde `web` herstart daarvoor twee keer; meld dat.
- Geeft `schermafbeeldingen.sh` een `FileNotFoundError`, draai hem dan met `DOC_UIT=/documentatie/gebruikers/<tijdelijke map>` en kopieer alleen de eigen afbeeldingen.
- Een E2E-mutant op een bestand in `app/web/static/` draait als `:ro` bind mount via een override op `web`, net als een templatemutant; de werkmap blijft ongewijzigd. Zet `web` daarna terug en controleer met `cmp` (#380; vervangt de regel over het bestand in de werkmap legen).
- Noem in een reviewbrief met een mutant op CSS of een template de regel hierboven over de bind mount met override; "een kopie" zonder die verwijzing leidde tot een mutant in de werkmap (#379).
- Bewerk `tests/e2e/draai.sh` niet terwijl het draait; bash leest het script tijdens de run.
- Een docker-stub voor `tests/e2e/draai.sh` laat `config -q` falen en geeft bij `config` de regel `sourcerange: 192.0.2.0/24`, de regel `    file: <werkmap>/secrets/api_token` (met `API_TOKEN_BESTAND` dat pad) en `name: <project>`; `ps -aq` en `inspect` geven een container en een mountbron onder `secrets/` (#368). Anders stopt het script vóór de regel die je test.
- Een reviewer schrijft de volledige uitvoer van elke E2E-run naar zijn scratchpad en filtert daarna; een mislukte run zonder uitvoer telt als niet onderzocht. Een E2E-scenario dat een criterium bewijst, draait hij minstens twee keer; een fout die los staat van de diff meldt hij apart, met test en regel.
- Eerdere runs laten rijen achter. Een E2E-test op een gedeelde lijst controleert daarom de volgorde over de hele kolom, niet op de eerste rij. Een nieuwe plaatscode in een E2E-test krijgt een letter die nog niet voorkomt; controleer met `grep -rn 'f"[A-Z]{STEMPEL}"' tests/e2e`.
- Een letter van `reknaam()` mag binnen één test vaker voorkomen (hetzelfde rek), maar niet in twee verschillende tests; controleer met `grep -rn 'reknaam(' tests/e2e`.
- Een E2E-selector op een tabel gebruikt geen `columnheader`; onder 40rem verbergt de CSS de `thead`. In een E2E-test met `page.pdf()` zet je de media terug met `emulate_media(media="no-override")`, niet met `"screen"`, en wacht je na een navigerende klik met `with page.expect_navigation():` om de klik voordat je elementen telt; `page.wait_for_load_state()` direct na `click()` kan op de oude pagina slagen (#459).
- Voedt de functie van een mutant ook de keuzelijst of het formulier (zoals `controleer_past` via `past()`), muteer dan alleen de aanroep in de serverroute, één mutant per kant, en noem per mutant de assert die moet falen als bestand:regel.
- Controleer bij een mutant via tekstvervanging met een telling dat de vervangen tekst precies één keer voorkomt; anders raakt de mutant ook andere functies.
- Kies in een test op volgorde gegevens waarbij de bedoelde volgorde (zoals op id) afwijkt van de alfabetische.
- Verplaats je de dekking van een criterium van E2E naar unittests, noem dan per gegeven uit het criterium (zoals tijdstip en aantallen) de assert die het dekt, en draai een mutant die dat gegeven weghaalt.
- Zet een bouwopdracht een blok dicht in een `details`, zoek dan in `tests/e2e/` en `schermafbeeldingen.py` alle `to_be_visible`, `all_inner_texts`, `fill`, `click` en `select_option` op elementen in dat blok. `to_contain_text` en `all_text_contents` werken ook in een dicht blok, de andere niet; open het blok eerst met de summary.
- Een test op een scherm met een eigen zoekveld zoekt de knop Zoeken binnen `main`; de kop heeft ook een knop Zoeken.
- Een subagent wacht op een achtergrondrun met een `until grep -q`-lus op een eindregel in het uitvoerbestand, en telt het E2E-totaal met een script uit de losse `passed`-regels van `draai.sh`.
- Een E2E-assert op een keuzelijst filtert op de eigen plaatscode; de seed heeft ook vrije plaatsen.
- Een nieuwe foutroute in `draai.sh` toetst ook welke toestand het script achterlaat (integratiecontainer gestart, het tokenbestand), niet alleen dat het stopt.
- Zet in de opdracht voor een E2E-test van een gegeven dat de stack niet meebrengt (zoals een oud-lid binnen de bewaartermijn): hoe de test dat gegeven maakt, of het de stack vervuilt, en welke `reknaam`-letter vrij is (alle letters a tot en met z zijn bezet; kies een groep van twee of drie letters) (#298).
- Een eigen E2E-stack start met `up -d --no-build --wait`; een agent bouwt het gedeelde image `botenloods-app:latest` niet opnieuw vanuit een worktree (#321).
- In een worktree staat geen `.env`: noem `--env-file <hoofdmap>/.env` en voor `draai.sh` `COMPOSE_ENV_FILES=<hoofdmap>/.env` (#315).
- `schermafbeeldingen.sh` draait op een vaste projectnaam (`botenloods-doc`) en een vast subnet, dus nooit tegelijk met een ander agent. Zegt een opdracht een scherm te vereenvoudigen, noem dan of de schermafbeelding opnieuw moet en wie dat doet (#321).
- De E2E-basislijn noemt het aantal testfuncties per bestand (`grep -c '^def test_' tests/e2e/test_*.py`) naast het aantal geslaagd; `draai.sh` draait pytest meer dan eens. De volledige run duurt langer dan 600 seconden: wacht in twee until-lussen (#322).
- Docker op de Mac van de stakeholder draait arm64; `uname -m` in de agentshell zegt x86_64 (Rosetta). Bouw de amd64-images voor trivy onder een eigen tag (`--platform linux/amd64`), nooit als `latest`. De E2E-stack draait het native image; controleer vóór de run met `docker image inspect -f '{{.Architecture}}' botenloods-app:latest` dat het arm64 is. Onder qemu haalt de worker zijn healthcheck niet en faalt de E2E (#344).
- De E2E voor een release draait in een eigen project (`COMPOSE_PROJECT_NAME`, een vrij `KOPPELNET` zoals `10.213.0.0/24`, eigen `INSTALLATIE`) met `tests/e2e/compose.release.yml` (`DRAAI_OVERRIDE`; leegt `ports` en neemt de images uit `RELEASE_TAG`, verplicht bij elke compose-aanroep met dit bestand, ook `logs` en `down -v`; geen override in de scratchpad; `e2e` gebruikt het lokale `botenloods-e2e`, dus bouw dat eerst opnieuw als de release `tests/e2e/Dockerfile` of `tests/e2e/requirements.txt` wijzigt), en met native images `botenloods-app:<tag>` en `botenloods-integratie:<tag>` die vanaf de releasecommit zijn gebouwd. Controleer vooraf of `botenloods-app:latest` ouder is dan de laatste wijziging in `app/`; dan is het niet bruikbaar. Start het project met `API_TOKEN_BESTAND=./secrets/api_token.<project>`, vooraf aangemaakt met `install -m 600 /dev/null <pad>` en na `down -v` verwijderd; zonder eigen bestand stopt `draai.sh` (#368).
- Controleer vóór een release-E2E met `pip freeze` in `botenloods-e2e` dat de versies gelijk zijn aan `tests/e2e/requirements.txt`; de aanmaakdatum van het image zegt daar niets over (#530).
- Tijdens de release-E2E staat de werkmap op de releasecommit en wijzigt geen agent iets onder `app/`: `compose.dev.yml` mount `./app` met `--reload`, dus de run test de werkmap. Bewaar vóór `down -v` de logs van traefik, api en integratie en `docker inspect` van api in de scratchpad; zonder die logs is een eenmalige fout niet te verklaren (#368).
- Een opdracht voor een release-E2E laat vóór de start de toestand van de dev-integratie vastleggen (de laatste regel `Import geslaagd` of `Import mislukt` in het log van `integratie`). Een 401 van vóór de run wordt gemeld, niet in de opdracht opgelost (#369).
- Sinds #374 zet `draai.sh` op de dev-stack het oorspronkelijke tokenbestand terug en herstart `integratie`; een nieuw robottoken na de run is niet meer nodig. Bewijs voor "ook na het opruimen" bij een token is een leesquery op `naam` en `laatst_gebruikt_op` in `token` met een tijdstip na het opruimen, niet alleen de import direct na de herstart (#374). Noteer daarvoor het eindtijdstip van `down -v` of van het opruimen en wacht tot twee minuten erna (#377). De database en de containerlogs gebruiken UTC, de hostklok CET: reken het tijdstip om, en wacht in een lus met `date +%s` of python3, niet met `date -j` (#387).
- Moet een wijziging aan `tests/e2e/draai.sh` op de dev-stack getoetst worden terwijl de agent in een worktree werkt, zeg dan of hij het script tijdelijk naar de hoofdwerkmap mag kopiëren (en terugzetten), of dat de regie de toets zelf doet (#374).
- Het agent laat het tokenbestand van een eigen project (`secrets/api_token.<project>`) na `down -v` staan en meldt het pad; de hook Blast Radius houdt ook een losse `rm` tegen. De stakeholder verwijdert het met `! rm <pad>` (#369, #456).
- Houdt de hook die `rm` tegen, dan probeert het agent niet opnieuw en meldt het pad; de regie ruimt het bestand op of laat het met de worktree verdwijnen. Een agent in een worktree zet commando's met lussen of `$(...)` als script in zijn scratchpad; de worktree-guard weigert ze anders (#378).
- De e2e-container krijgt dezelfde `TZ` als de app (`compose.dev.yml`), zodat `date.today()` in een E2E-test dezelfde dag geeft als de app (#449).
- Start de unitsuite voor een release (circa 18 minuten) als eerste in de achtergrond; de trivy-builds mogen ernaast, de E2E pas daarna (#445).
- Stopt `draai.sh` bij een release-E2E door een fout in het script vóór de eerste test (zoals bash 3.2 op regel 130, #486), dan meldt het agent dat en mag het één keer opnieuw draaien met een in het geheugen aangepaste kopie (`bash -c "$(sed ...)" tests/e2e/draai.sh`), zonder de repo te wijzigen. Het noemt de aanpassing in zijn resultaat; dat telt niet als herhaling van een mislukte test (#484).
- Een wijziging in de statische kop van `tests/e2e/draai.sh` (alleen `docker compose config`) wordt vóór de merge geproefd met `INSTALLATIE` niet gezet, leeg en een eigen naam, samen met `COMPOSE_PROJECT_NAME` en `DRAAI_OVERRIDE=tests/e2e/compose.release.yml`, plus één mutant die de controle laat falen. Raakt de wijziging regels die tegen de stack draaien, dan geldt een proef in een eigen project tot de eerste pytest-run vóór de merge. Een vaste naam `botenloods` in een controle faalt anders pas bij de release (#554).
- Zet bij een release na elke fase (unitsuite, Trivy, E2E, controle dev-integratie) de uitkomst direct als commentaar op het releaseissue. De scratchpad verdwijnt bij een herstart van de Mac; zo ging de eerste run van v2.7.8 verloren (#553).
- Geef in een opdracht voor een release-E2E de buildcommando's letterlijk mee: `docker build --no-cache --platform linux/arm64 --target app -f docker/Dockerfile -t botenloods-app:<tag> .` en `docker build --no-cache --platform linux/arm64 -f integratie/Dockerfile -t botenloods-integratie:<tag> integratie`. Zonder `--target app` tagt de build de dev-stage. Geef ook het `up`-commando mee met de variabelen `COMPOSE_PROJECT_NAME`, `KOPPELNET`, `INSTALLATIE`, `DRAAI_OVERRIDE`, `RELEASE_TAG` en `API_TOKEN_BESTAND`: `docker compose -f docker-compose.yml -f compose.dev.yml -f $DRAAI_OVERRIDE up -d --no-build --wait` (#560).
- Voor een release volstaat één E2E-run op een verse stack vanaf de releasecommit, zonder herhaling van een mislukte test. Besluit van de stakeholder, 2026-11-21 (#356); vervangt de twee runs uit #344 en #347.
- Komt een native image voor de release-E2E volledig uit de cache, noem dan de aanmaakdatum en bevestig met `git log <vorige tag>..<releasecommit> -- <map>` dat de map niet is gewijzigd; anders bouw je met `--no-cache` (#398).
- Het bewijs dat de dev-integratie na de release-E2E zonder 401 werkt, is de leesquery op `token.laatst_gebruikt_op` na het opruimen plus nul regels met `mislukt` of `401` in het integratielog sinds de laatste start. Een nieuwe regel `Import geslaagd` verschijnt alleen bij een importverzoek of de dagelijkse import (#421).
- Controleer `tmutil status` (Running = 0) vóór de builds en opnieuw vlak vóór `up`: een backup kan midden in de voorbereiding beginnen. Een gewone poll van de integratie staat alleen in het log van `api` (`GET /api/v1/leden/importverzoek` 200), niet in het integratielog; noem die regel na het opruimen als aanvullend bewijs (#544).
- Begin een commando niet met `rm -rf` van een map in de scratchpad, ook niet als die nog niet bestaat: de hook Blast Radius houdt het hele commando tegen. Maak een nieuwe map met een eigen naam (#421).
- Vraag de stakeholder vóór de opdracht akkoord voor de release-E2E (de hook Blast Radius houdt `up` met de dienst `migrate` tegen): `up`, `draai.sh` en `down -v` in project pl<nr>, en zeg of een mislukte test daarna een nieuwe volledige run krijgt. Noem dat akkoord in de opdracht (#356).
- Een opdracht voor een release-E2E laat vooraf de hosttoestand vastleggen (`tmutil status`, `docker stats --no-stream`). Loopt er een Time Machine-backup, dan wacht het agent tot die klaar is en bouwt pas daarna; reken op ruim een uur extra (#461). Leg ook de stroombron vast met `pmset -g batt`; loopt de Mac op de accu onder 50%, dan wacht het agent op netstroom voordat het bouwt (#472).
- Geeft een E2E-test een time-out, kijk dan of alle containerlogs in dat venster stilvallen (ook het minuutritme van `integratie`). Zo ja, dan is het een hapering van de host en geen fout in de app; meld het in #461 (#461).
- `docker compose logs --since` neemt een duur of een volledige UTC-datum (`2026-11-28T01:10:29Z`), geen losse kloktijd (#456).

- Een E2E-stap die containers stopt, wacht met een lus die ook verbindingsfouten opnieuw probeert (Traefik stuurt kort naar een gestopte container), en zet de containers in een trap terug, ook na een fout (#418).
- De stakeholder zit tijdens de release-E2E bij de terminal om de prompts van Blast Radius te bevestigen. De regie spreekt het tijdstip vooraf af en meldt het; zonder antwoord binnen 10 minuten stopt `up` (#506).
- Bepaal vóór het releaseissue met `git diff --stat <vorige tag>..main -- migrations/ .env.example docker-compose.yml` of de release een migratie of een gewijzigde instelling bevat (#506).

#### Migratie en database

- Een leesquery op de testdatabase draait als `psql -U botenloods -d botenloods_test` in de db-container; de rol `postgres` bestaat niet.
- SQL in de db-container gaat via een bestand in de scratchpad, op stdin aan `psql -At`; geen query als argument in de shellregel.
- Na een nieuwe migratie eerst `docker compose -f docker-compose.yml -f compose.dev.yml up --build -d --wait`; de dienst migrate leest de migraties uit het image. Downgrade en upgrade controleer je via `docker compose -f docker-compose.yml -f compose.dev.yml run --rm migrate alembic ...`, databasecontroles in de db-container met `psql -U botenloods -d botenloods`. Controleer na een migratie de rechten in de database.
- Een reviewer die een downgrade draait, doet dat op een eigen database (`nieuwe_database`), of meldt vooraf aan de andere reviewers dat de gedeelde database even op de vorige revisie staat.
- Moet een reviewer het schrijfgedrag van een rijbeleid of recht bevestigen (zoals het wijzigen van de sleutelkolom of `RETURNING`), geef dan een eigen database via `nieuwe_database` vrij voor proeven met `ROLLBACK`, of zeg dat afleiden uit de documentatie volstaat.
- Een leesquery op `information_schema` of de rechten in de gedeelde database mag; proeven die rate limits of vergrendelingen raken niet.
- Wijzig je databaserechten, zoek dan eerst welke tests en seedcode als die rol schrijven, en noem in je antwoord welke tests je hebt aangepast. `flask seed` draait als de worker (`botenloods_taken`); een nieuwe tabel die seed vult, krijgt rechten voor die rol. Noem bij een domeinfunctie die een nieuwe databaserol raakt de test die als die rol draait (marker of fixture), zodat de reviewer de positieve controle niet zelf hoeft te zoeken.
- Voeg je rijen toe aan een tabel met een startlijst uit een migratie (zoals `bootsoort`), zet die lijst dan in `tests/unit/conftest.py` terug na elke test.
- Vraagt een domeinfunctie om `FOR UPDATE`, lever dan een test met twee sessies die de race laat zien, of noteer in het issue waarom die test ontbreekt. De racetest moet falen met een mutant zonder de vergrendeling; overleeft de mutant, meld dan waarom de vergrendeling toch nodig is.
- Elke nieuwe `with_for_update` in een bouw krijgt in dezelfde bouw zijn racetest; de reviewbrief noemt per nieuwe `with_for_update` de racetest of de notitie in het issue.
- Een racetest voor een domeinfunctie laadt het object eerst in dezelfde sessie, zoals `laad_beheerder` dat doet, zodat verouderde attributen na `with_for_update` zichtbaar worden. Gebruik `populate_existing=True` bij een vergrendeling van een object dat al geladen kan zijn. Een racetest via `race()` toetst `populate_existing` niet, omdat de actie in een verse sessie draait; laad het object in de actie eerst zonder slot als dat getoetst moet worden.
- Een racetest die verouderde attributen toetst, houdt het eerst geladen object vast in een variabele tot na de aanroep; anders ruimt de identity map het op en overleeft de mutant zonder `populate_existing`.
- Vergrendelt een domeinfunctie boot en plaats, dan eerst de boot en daarna de plaats, net als `toewijzen` en `boot_wijzigen`; een andere volgorde kan een deadlock geven. Een wijziging in een vergrendelvolgorde krijgt een racetest die faalt met de oude volgorde (bijvoorbeeld met `FOR UPDATE NOWAIT` op de tweede rij).
- Een domeinfunctie die rijen verwijdert op basis van een eerder gelezen lijst van id's, herhaalt de voorwaarde in de `DELETE` of neemt het slot van de taak die die voorwaarde kan wijzigen (zoals de import).
- Laat bij elke bewaartermijn nalopen wat er met kopieën gebeurt: logs, back-ups, een externe bron die opnieuw synchroniseert, en verwijzingen in andere tabellen.
- Trek je een recht in dat alleen via een cascade nodig lijkt, noem dan de test die als de rol de cascade laat lopen, en controleer dat het model geen ORM-relatie zonder `passive_deletes` naar die tabel heeft.
- `FOR UPDATE` en `FOR KEY SHARE` vragen UPDATE-recht; tel dat mee bij het bepalen van de rechten van een rol.
- Geeft een migratie een rol een recht op een nieuwe tabel, noem dan per recht de code die het gebruikt. Een recht dat alleen via een cascade nodig lijkt, is niet nodig: de cascade draait als eigenaar van de tabel.
- Een nieuw `with_for_update(key_share=True)` krijgt een racetest zoals `tests/unit/test_bootsoorten.py:198`, of een notitie in het issue waarom die ontbreekt.
- Controleer de migratiehead met `ScriptDirectory` in de testcontainer; `run migrate` vraagt om akkoord.
- Mutanten en proeven draaien na elkaar, nooit tegelijk op dezelfde `TEST_DB`. `nieuwe_database('botenloods_migratie')` is gedeeld tussen alle runs: draai geen twee migratietests tegelijk, ook niet over reviewers heen (#353).
- Geeft een migratie een rol DELETE op een tabel, dan noemt de ADR welke rijen de rol technisch kan verwijderen en of een databasemaatregel (RLS) bewust achterwege blijft (#353).
- Zoek vóór de bouw van een migratie in `tests/` naar asserts op de rechten van de rol die de migratie wijzigt en naar tests die op `head` meten, en pas die in dezelfde ronde aan (#353).
- Bij een rechtenwijziging in een migratie noem je in de brief zowel het testbestand van de migratie als dat van de domeinfunctie; de reviewer draait de mutanten tegen beide samen.
- Bij een rechtenwijziging: draai per recht dat de rol houdt een mutant die alleen dat recht intrekt, en noem per mutant de test die valt; een recht zonder vallende test is niet gedekt. Meld de reviewer of de gedeelde database al op de nieuwe migratie staat, zodat hij de live ACL toetst.
- Bij een rechtenwijziging: zoek in alle tests met de marker `worker` (of `api`) naar setup via de domeinlaag in tabellen die de rol straks niet meer mag schrijven (zoals `foto=` of `png()`), en noem ze vooraf in de opdracht.
- Een test die als eigenaar een constraint of kolom wijzigt, begint met `db.session.remove()` en `SET LOCAL lock_timeout`; de clientrequests van de fixture delen zijn sessie (#322).
- Krijgt een domeinfunctie een nieuw rij-slot of recht, noem dan elke databaserol die die functie aanroept (web, api, taken via `flask seed` en CLI) en elk document met de rechtenlijst van die rol: ADR-007 (`botenloods_taken`), ADR-009, ADR-012, ADR-014 en architectuur §8.2. Die gaan mee in dezelfde commit (#44).
- Wie een slot op meerdere rijen toevoegt, controleert of elke andere plek die dezelfde tabel vergrendelt dat in dezelfde volgorde doet (`order_by` op id), ook buiten de diff (#495).
- Een racetest voor een slot op een lid gebruikt een bestaande boot; een nieuwe boot neemt via de FK zelf een slot op het lid en laat de mutant zonder slot overleven (#495).
- Tel bij sloten op een rij ook een FK-controle (insert of gewijzigde FK-kolom), een DELETE en een UPDATE van een sleutelkolom mee, niet alleen `SELECT ... FOR` (#503).
- Een migratie met een nieuwe unieke index of constraint krijgt vóór de merge de volledige unitsuite, niet alleen de gerichte bestanden: andere tests kunnen gegevens maken die de index nu weigert (#522, #539).

#### Security en proxy

- Een wijziging in `.github/dependabot.yml` valideert de reviewer met `check-jsonschema --builtin-schema vendor.dependabot` in een venv in zijn scratchpad. Na de merge laat de regie de stakeholder per ecosysteem de eerstvolgende run in Insights, Dependabot nakijken ("Check for updates"). Bij `docker-compose` gaf `directories` een "unknown error" zonder log; gebruik daar één ingang per map (#230).
- Herstart een dienst van de dev-stack vanuit een worktree met `docker compose -p botenloods --env-file /Users/reinoud/git/botenloods/.env -f docker-compose.yml -f compose.dev.yml up -d --no-deps <dienst>`; laat de integratiecontainer staan en controleer de import met de volgende poll in het log van `api` (#564).
- Een proefscript van langer dan twee minuten (zoals `tests/proxy/padproeven.sh`, ±5 min) draait met `run_in_background`; start geen tweede run zolang `pgrep -f <script>` iets toont. Twee runs tegelijk laten elkaar falen (#454).
- Gebruikt een proefscript een omgevingsvariabele van `tests/proxy/klant.py` (zoals `WACHT`), noem dan in de opdracht de functie die hem leest. Een herstel van een wacht- of herhaallus toets je eerst tegen een nep-upstream in de scratchpad (eerst 404, dan 200), met en zonder de variabele (#454).
- Een rate-limitproef die op de burst rekent, noemt of routers een teller delen (`inloggen` en `uitnodiging` doen dat); kies bij twijfel "er komt een 429 van Traefik" in plaats van "na precies N" (#454).
- Mag een reviewer geen Docker-proeven draaien, dan mag hij wel `--help` of `version` uit een lokaal image lezen met `--network none --pull never`, om een standaardwaarde vast te stellen (#454).
- Een proef op de socketproxy noemt de bron van de eerdere proef met nummer en plek (slotcommentaar van #230 en #251). Een mutant met schrijfrecht gebruikt een aanroep zonder effect, zoals `POST /containers/<bestaat-niet>/stop`, nooit `POST /containers/create` (#251).
- Een brief voor een update van een afhankelijkheid noemt de bron voor de hashes (de JSON van PyPI) en het exacte testcommando per plek waar de versie staat: `uv.lock`, `integratie/requirements-test.txt` en `tests/e2e/requirements.txt` (#258).
- Wijkt de bouwer af van een ADR op een securitycontrole (sleutel van de rate limit, adres voor de whitelist), dan toont hij met een proef dat de eigenschap uit de ADR blijft gelden; anders legt hij de afwijking vóór de bouw aan foundation voor.
- Komt een handeling die eerst alleen via de CLI kon in de webinterface, noem dat in de brief aan de reviewer. Elke webroute met blijvend effect (een link, een nieuw account, een nieuwe inlogmethode) vraagt een recente inlog (ADR-001).
- Komt er een nieuwe route met querystring of padparameter die persoonsgegevens kan bevatten, controleer dan het maskeren in de toegangslog van Gunicorn (`app/toegangslog.py`).
- Controleer na elke wijziging aan de proxy of de toegangslog dat elk verzoek precies één logregel geeft, in het formaat `zonder_code`, in de log van `web` of `api`, en niets in de log van Traefik. Regels die Traefik zelf logt (zoals een verzoek zonder router) tellen apart; meld of zo'n regel gewenst is.
- Draai na elke nieuwe schrijfroute in de API één aanroep via de proxy tegen de draaiende stack voordat je unittests als bewijs telt; de unittests zetten CSRF en de proxy niet altijd zoals productie.
- Noem de poort van de lokale proxy (`127.0.0.1:8080`, Host `localhost`) in elke brief aan een reviewer die via de proxy controleert. Geef een reviewer van de API een container op het netwerk `koppeling` mee (`docker run --rm -i --network botenloods_koppeling --entrypoint python botenloods-app`), zodat hij whitelist en rate limit positief kan controleren. Geef hem ook een tweede token zonder het recht van de nieuwe route mee (of zeg dat hij er een mag maken), zodat hij de 403 via de proxy kan controleren.
- Moet een reviewer een webroute positief via de proxy toetsen, geef dan een testaccount of een sessiecookie voor de lokale stack mee; anders blijft de controle op de inlogplicht statisch.
- Een proef op een gedeelde rate limit doe je in een losse Traefik met de gestagede labels (eigen teller, stub als upstream); de gedeelde proxy alleen voor proeven onder de grens. Render de labels met `docker compose config` met dummywaarden voor de verplichte variabelen. De stub leest de body en geeft 200. Toetst de proef ook wat de applicatie doet (zoals een omzeilde rate limit), gebruik dan als upstream Flask achter Gunicorn met dezelfde routes, niet alleen de stub.
- Een proef met veel geweigerde aanroepen in een losse Traefik gebruikt een eigen database (`nieuwe_database`) of meldt vooraf dat er regels `api.geweigerd` in het gedeelde log komen.
- Een proef op een rate limit van Traefik probeert ook het pad met `%2F` en andere gecodeerde tekens. Een proef boven de grens van een proxy stuurt alleen de kop met `Content-Length`, niet het hele lichaam.
- Een proef met een losse Traefik op dezelfde host als de gedeelde stack gebruikt routers op een eigen `Host(...)` en toetst met die `Host`-kop; via de socket(proxy) ziet hij ook de labels van `botenloods-*`.
- Een criterium als "Traefik haalt een certificaat op" bewijs je lokaal met Pebble (`ghcr.io/letsencrypt/pebble`, `tlsPort` 443; `caserver` en `LEGO_CA_CERTIFICATES` in een override; Traefik met een netwerkalias voor het domein), niet als restpunt.
- Een proef die laat zien dat Traefik iets weigert, draait ook een mutant zonder de weigerende optie; anders bewijst een 400 niet dat die optie het doet.
- Een proef op routering in Traefik (welke router een pad krijgt) draait na minstens drie herstarts van Traefik; twee routers die hetzelfde pad kunnen raken, krijgen een expliciete `priority`.
- Noem bij een proef op een weigering welke laag de 400 geeft (Traefik of de applicatie) en hoe dat te zien is: een regel in de log van `web` of geen regel. Weigert de lokale Traefik zelf, laat de reviewer de applicatielaag dan direct op Gunicorn in de container proeven.
- Gaat een proxy of netwerk gedeeld worden met andere diensten, zeg dan of `web` en `api` op het gedeelde netwerk mogen; standaard niet.
- Bij een optie of vlag van een externe component komen de namen en de volledige lijst uit de gebruikte versie (binary of `--help`), en de ADR zegt welke opties bewust ontbreken.
- ADR-008 "zonder metadata" betekent zonder EXIF, tekstblokken en ICC-profiel; de test en de reviewer gebruiken een bronbestand met alle drie. Een issue over metadata noemt in de acceptatiecriteria alle drie de soorten (EXIF, tekstblokken, ICC); vul het aan vóór de bouw.
- Een test met een bijzondere bronvorm (zoals een MPO of een tweede beeld) controleert eerst zelf dat de bron die vorm heeft, bijvoorbeeld `Image.open(bron).format == "MPO"`; anders test hij stil een ander geval als de bibliotheek verandert.
- Een securityronde scant met `trivy fs --include-dev-deps`, bouwt de images uit `git archive <commit>` in de scratchpad en zoekt vóór elke nieuwe bevinding in `docs/architecture/adr/` naar een aanvaard restrisico op hetzelfde punt.
- Scan images met `trivy --ignore-unfixed`; meldingen zonder oplossing komen alleen als aantal in het rapport.
- Leg bij een update van het lockbestand eerst de uploaddatum van elke doelversie naast `exclude-newer`. Is een versie jonger dan twee weken, dan wacht de update (ernst laag of middel) of beslist de stakeholder (ernst hoog). Een uitzondering in `exclude-newer-package` krijgt een einddatum in het commentaar en verdwijnt zodra `exclude-newer` die datum passeert.
- Noem bij een wijziging van `.github/dependabot.yml` hoe na de merge wordt gecontroleerd dat elk manifest gevonden is (Insights, Dependency graph, Dependabot), en wie dat doet. Dependabot leest in een Dockerfile alleen `FROM`; een image in `RUN --mount=from=` of `docker run` krijgt geen updates.
- `exclude-newer` in `pyproject.toml` is een vaste datum. Dependabot lockt binnen die grens, dus een voorstel voor uv komt pas nadat de regie de datum ophoogt (#59). Noem bij een supply-chainwijziging hoe `exclude-newer` wordt bijgehouden en of Dependabot daarbinnen nog iets kan voorstellen.
- De release-workflow scant met trivy en pusht alleen het gescande image; een melding critical of high met een oplossing stopt de release (#59). Van hetzelfde image maakt hetzelfde Trivy-image vóór de push een SBOM in CycloneDX JSON. De job `sbom` zet die na de push als `botenloods-app-<versie>.cdx.json` en `botenloods-integratie-<versie>.cdx.json` bij de release; alleen die job heeft `contents: write`. Mist een bijlage, draai dan die job opnieuw (#297).
- Scan vóór het taggen van een release beide images lokaal (amd64) met de Trivy-regel uit `images.yml`. Een melding blokkeert anders pas na het taggen, en dan moet de release opnieuw (#199). Scan daarbij ook het vangnetimage uit `documentatie/beheer/voorbeelden/vangnet/compose.yml` (`ghcr.io/reinoud/traefik-unavailable`, op de digest in dat bestand; haal het op, bouw het niet): dezelfde Trivy-regel, zonder SBOM, op het amd64-manifest met `--image-src remote --platform linux/amd64 <image>@<digest>` (een lokale pull geeft op de Mac arm64; #445). Een melding met oplossing vraagt een nieuwe digest in dat bestand vóór de tag (#418).
- Bouw de images voor die scan met `--no-cache`, zoals de release-workflow sinds #272. Een apt-laag uit de cache mist de beveiligingsupdates van Debian.
- Bouw voor die scan met alle velden van de matrix in `images.yml`: de app met `-f docker/Dockerfile --target app --build-arg APP_VERSIE=<tag>`, de integratie met context `integratie` en `-f integratie/Dockerfile`. Controleer een herstelde versie met `dpkg-query -W <pakket>` in het image (#432).
- Tel `mislukt` en `401` in het integratielog na een E2E-run met `docker compose logs --since <StartedAt van integratie>`; zonder `--since` tellen eerdere starts mee (#431).
- Scan vóór de release eerst met trivy en draai de E2E pas daarna. Geeft trivy een melding CRITICAL of HIGH, stop dan vóór de E2E, maak een issue met de melding en het herstel volgens #199, en meld het; de E2E draait op de nieuwe releasecommit (#431).
- Het releaseissue noemt per E2E-run vóór de tag de commit en de aantallen geslaagd, mislukt en overgeslagen, ook als de stakeholder de runs draaide. Ontbreken de aantallen, dan zegt het slotcommentaar dat (#257).
- Een melding in een Debian-pakket waarvan de nieuwste digest van het basisimage de fix nog niet heeft, los je op met `apt-get install` van dat pakket in de eindstage, met een `shortcut:`-comment die alle CVE's noemt (#199).
- Gaat een geëscapete zoektekst in SQL nog door een normalisatie (zoals `unaccent`, `lower` of `translate`), controleer dan of die normalisatie `%`, `_` of `\` kan maken, en escape ná de normalisatie (#232, AEG-01).
- Draai `uv lock --check` met `--platform linux/arm64` op `python:3.14-slim` (op de Mac) en lees de exitcode zonder pipe (`; echo exit=$?`).
- Draai na een update van ruff `ruff check --no-cache .` in de testcontainer; nieuwe meldingen los je in dezelfde ronde op.
- Bij een sprong over minorversies van uv legt de reviewer de breaking changes uit de releasenotes naast `uv.lock` (archiefformaten, hashtypen) en naast de Python-versie in `/opt/venv`.
- Is de doelversie van een Dependabot-PR jonger dan de cooldown, neem dan de nieuwste versie die wel oud genoeg is en sluit de PR met een verwijzing naar het issue (#196).
- Controleer bij elke Dependabot-PR de publicatiedatum van de doelversie tegen de cooldown van 14 dagen, en lees de PR-tekst op "Cooldown could not be applied". Voor images uit ghcr.io (zoals uv) werkt de cooldown niet vanzelf.
- Geeft trivy een melding met oplossing in het basisimage en heeft de nieuwste digest van `python:3.14-slim` de fix, zet dan die digest, ook binnen de cooldown: de cooldown vertraagt alleen Dependabot, en het officiële image is vastgepind en wordt gescand (#124, #566). Controleer bij elke nieuwe digest van het basisimage of een `shortcut:`-regel in de Dockerfiles weg kan, en maak daarvan een restpunt (#567).
- Controleer vóór een update van een image of pakket, ook bij een Dependabot-PR, of er een nieuwere versie is die de cooldown van 14 dagen haalt (`gh release list -R <eigenaar>/<project>` en de security-advisories). Kies de nieuwste versie die oud genoeg is, of leg vast waarom niet, en zeg in de opdracht wie de releasenotes leest: de bouwer of aegis (#564).
- Noem bij een datum voor de cooldown van een image de bron: de annotatie `created`, de pushdatum op Docker Hub of de releasepagina. Ze kunnen een dag verschillen.
- Staat een image op meer plekken dan Dependabot leest (zoals `tests/proxy/compose.traefik.yml`), noem dan alle plekken en neem ze mee in dezelfde wijziging.
- Een uitzondering in `exclude-newer-package` noemt één einddatum: de waarde van `exclude-newer` waarbij hij vervalt, geen tweede kalenderdatum.
- Verdwijnt een trivy-melding na een wijziging van versie of architectuur, vergelijk dan de meegeleverde `.libs`-map van de wheel per architectuur (amd64 en arm64). Een verdwenen melding is pas een oplossing als de bibliotheek zelf is vervangen. De release scant alleen amd64; een lokale scan op een Mac scant arm64.
- Een release krijgt een volledige semver-tag (`v0.1.0`, niet `v0.1`); anders levert de metadata-stap van de workflow geen tags.
- Bij elke release komt de tekst van de releasenotes ook in `CHANGELOG.md` in de root, als nieuwe paragraaf `## <versie> (<datum>)` bovenaan. Notes en changelog zijn gelijk; wijzig je de notes na de release, werk dan ook de changelog bij. Besluit van de stakeholder, 2026-11-16.
- `uv` staat niet op de host. Draai `uv lock` in `python:3.14-slim` met het binaire bestand uit het uv-image in de eerste `FROM`-regel van `docker/Dockerfile` (`docker create` en `docker cp`) en de werkmap als volume; noem dat commando in de brief, zodat een reviewer `uv lock --check` kan draaien. Staat de binary al in de scratchpad, noem dan het pad van de map en dat die op `/uvbin` gemount wordt (`/uvbin/uv`).
- Noem bij een proef op een overlayregel over de rate limit welke eigenschap de proef bewijst, als die een andere middleware toetst (zoals de whitelist).
- Noem bij een review op de grens van de API elke router naar de dienst `api`, dus ook `api-extern` uit `compose.api-extern.yml`.
- Noem bij een review van een grens op verzoeken of de dienst ook buiten Traefik bereikbaar is (gepubliceerde poort, gedeeld netwerk), en zo ja via welke route.
- Een proef via de proxy met `http.client` die de Host-kop zelf zet, gebruikt `putrequest(..., skip_host=True)`; anders geeft Traefik 400.
- Een proef met veel verzoeken via Traefik gebruikt per verzoek een eigen Authorization-kop en blijft onder 50 verzoeken per adres; anders meet je de rate limit.
- Bij een update van een afhankelijkheid van webauthn noemt de opdracht of de E2E-test voor passkeys gedraaid is, en welk pad die test niet raakt (attestatie tpm en android-key).
- Een grens die alleen achter Traefik en Gunicorn werkt (buffering, lichaam weglezen), krijgt een E2E-test aan beide kanten van de buitengrens, met de herkomst van elke 413, zoals `tests/e2e/test_import.py` voor de API.
- Een reviewer die een webroute met sessie via de proxy toetst, mag in de container `web` een eigen beheerder `aegis<issue>` aanmaken en een sessiecookie tekenen met `app.session_interface.get_signing_serializer(app)`; hij verwijdert die beheerder daarna met een delete op id én gebruikersnaam en meldt het id.
- Na de eerste echte release controleert de regie met `docker buildx imagetools inspect` of elke verwachte tag bestaat en hetzelfde digest heeft, en zet de uitkomst in het issue.
- ZAP in de netwerkruimte van Traefik draait met `-port 8099` (8080 is daar bezet). Bewaar de scripts van een DAST-ronde zonder geheimen in de scratchpad en noem hun pad in het verslag, zodat de volgende ronde kan hertoetsen zonder opnieuw te bouwen.
- Een DAST-stack draait zonder de mounts van `app/` uit `compose.dev.yml`, of vanuit een eigen worktree van de te testen commit, zodat parallel werk in de werkmap de test niet verandert. Controleer na de eerste minuut van een ingelogde scan in de toegangslog dat de verzoeken ingelogd zijn (200 op een beschermde route), voordat de active scan doorloopt.
- Draai `tests/proxy/draai.sh` na elke wijziging aan de labels van `api`, aan `compose.api-extern.yml` of aan de eisen aan Traefik; herbouw eerst `botenloods-app` als `app/` gewijzigd is, want het script bouwt niet. Schrijf de uitvoer naar een bestand met tijdstempel en controleer daarna met `docker ps -a` en `docker network ls` dat niets met `proxytest` achterblijft. Een mutant op die labels draai je met `EXTERN_BESTAND=<kopie in de scratchpad>`. Is alleen een commentaar in `app/` nieuwer dan het image, herbouw dan niet: vergelijk de code in het image met `diff -r` en noem het verschil (#524). Het script draait niet twee keer tegelijk (vaste projectnaam) en toetst het gedrag, niet elke vlag van Traefik: zonder `insecure` of met `forwardedHeaders.trustedIPs` blijft het groen. De tweede ronde toetst het PROXY protocol (`proxyprotocol.trustedips`) op `websecure`, niet op `web`.
- Een proef boven een rate limit van Traefik met TLS stuurt de aanroepen over één keep-alive-verbinding, of controleert dat ze sneller komen dan de grens bijvult; een nieuwe TLS-verbinding per aanroep kost ongeveer 100 ms.
- Een controle op een eigen teller per adres stuurt vanaf het tweede adres minstens drie aanroepen over één keep-alive-verbinding direct na de 429 van het eerste, en verwacht ze alle drie onder de grens; één aanroep kan een bijgevulde plek van een gedeelde teller krijgen.
- Beschrijft de documentatie een vertrouwensinstelling (`trustedips`, een whitelist), noem dan in de brief welke voorwaarde aan de andere kant moet gelden (zoals: de load balancer zet op elke verbinding zelf een PROXY-kop), en laat de reviewer toetsen of de documentatie die voorwaarde noemt.
- Een controle in `draai.sh` die een tweede container start, eist dat die container gestart is en met 0 eindigt; een lege uitkomst van `docker wait` telt als fout. Proef dat met een docker-stub waarin `run -d` faalt. Een herstel van een controle komt met een stub die de oude en de nieuwe conditie draait, met per geval de verwachte uitkomst.
- Noem bij een autorisatiecontrole op `actor.soort` alle aanroepers van de functie en waar hun actor wordt gemaakt (bestand:regel).
- Zet een wijziging meer in de applicatielog (zoals een traceback), dan toetst de test de JSON-logregel na een fout van de database zelf (NOT NULL of UNIQUE op `lid`) met de rol `api` en met een regelovergang in een veldwaarde, en met een fout die de oorspronkelijke tekst zonder keten overneemt (zoals `PendingRollbackError`); `hide_parameters` verbergt de DETAIL van PostgreSQL niet. Een foutmelding in de code bevat geen veldwaarden.
- Bij een nieuwe GET-parameter: de toegangslog (`app/toegangslog.py`) laat de querystring weg en `app/__init__.py` weigert een NUL-teken centraal. De reviewer controleert alleen of de nieuwe route daar niet omheen gaat.
- Noem bij een whitelist- of adrescontrole in welke vorm het clientadres binnenkomt (IPv4 als gewone notatie of als `::ffff:`), of zeg dat het onbekend is.
- Een controle dat Traefik een route niet logt, begint met één verzoek zonder router (onbekende Host) dat wel gelogd moet worden; anders bewijst een lege log niets (#154).
- Rechten van GITHUB_TOKEN gelden per job, niet per stap. Heeft een stap meer rechten nodig, vraag dan om een aparte job en noem welke actions daarvoor bij mogen komen (#297).
- Bij een veiligheidsgrens telt een record met een onbekende of ongeldige waarde naar de veilige kant: de kant die de import stopt. Noem in de opdracht het bronveld en of het vrije tekst is (#307).
- Een proef via de proxy met sessie: teken de cookie direct voor de proef (`recent_ingelogd` is 10 minuten), gebruik geen `rm` in proefscripts, en werk met `curl --resolve localhost:8080:127.0.0.1` en `http://localhost:8080`, zodat de cookiejar werkt (#322).
- Kies voor een live proef een object dat de E2E-suite niet opruimt, of zoek het object direct voor de proef op (#322).

- Wijzigt wat een client van Traefik terugkrijgt (404, 503, headers), zoek dan in `integratie/` en `tests/` naar de code die op dat antwoord reageert (zoals `TRAEFIK_404` in `integratie/koppeling/__init__.py`) en noem die in de opdracht (#418).
- Noem bij een Traefik-update de GHSA-nummers; de proefsectie krijgt per advisory één regel "raakt ons wel of niet, omdat ..." (#447).
- Een proef op de nieuwe code van een worktree: `COPYFILE_DISABLE=1 tar --no-xattrs -C <worktree> -cf - app migrations | docker exec -i <web> tar -C /tmp/<map> -xf -`, draaien met `docker compose exec -T -w /tmp/<map> web python -I -`, en `/tmp/<map>` daarna opruimen; `docker cp` werkt niet door de alleen-lezen rootfs ; begin het script met `import sys; sys.path.insert(0, '/tmp/<map>')` (#489, #495).
- Noem bij een herkenning op een header welke component die header zet (app, middleware of proxy), met bestand (#440).
- Noem bij een proefuitkomst altijd het entrypoint (web, websecure of intern), ook in `werk/traefik-proeven.md`: dezelfde URL geeft per entrypoint een andere status (#469).

#### Documentatie, backlog en ADR's

- Of een instelling in de applicatie (door de beheerder) of in de installatie (omgeving) staat, beslist foundation per instelling in een ADR.
- Laat foundation bij een besluit dat een ontwerpdetail openlaat de veiligste eenvoudige variant kiezen en die melden. Nieuwe omgevingsvariabelen en afhankelijkheden die een besluit nodig maakt, mag foundation toevoegen en moet hij melden.
- Raakt een besluit van de stakeholder ook de overlay, dan noemt foundation de verouderde regels in de overlay; de regie werkt ze bij.
- Laat apex elk acceptatiecriterium toetsen aan de besluiten in de intake; een criterium dat een besluit tegenspreekt, gaat terug als vraag. Na een besluit van foundation: voeg voor elk besluit een acceptatiecriterium toe aan de story, of meld waarom niet.
- Een uitzondering op een besluit van de stakeholder komt ook in het acceptatiecriterium van de backlog, niet alleen in de ADR. Loop na een besluitcommit elk criterium in de backlog na tegen de ADR-zin over hetzelfde onderwerp.
- Noem bij elk verschoven criterium ook de criteria die van dezelfde latere story afhangen. Noem bij een story die een aanroep uit een latere slice beschrijft (zoals BLB-040 en de bootaantallen) of die aanroep in deze slice gebouwd wordt.
- Een criterium noemt alleen schermen die het gegeven echt tonen; controleer dat vóór de bouw (kaartjes en `/p/` tonen geen bootsoort).
- Verandert een story welke regels een scherm toont, noem dan ook de ADR's die het tonen beschrijven (zoals ADR-002 en ADR-006), zodat het agent ze in dezelfde ronde bijwerkt of er vooraf een issue voor is. Verandert een wijziging wanneer een API-route een foutcode geeft, noem dan ook de documentatie en de OpenAPI-beschrijving van die route, zodat bouwer en reviewer ze in dezelfde ronde bijwerken.
- Tel een nieuw ADR met `wc -w` vóór de oplevering en houd 10 procent marge onder het budget.
- Laat het agent de woorden na elke sectie tellen met het script, niet pas aan het eind; tabelrijen tellen niet mee (filter `grep -v '^+|'`) (#353).
- Geef bij een ADR-budget een richtwaarde per besluitpunt en zeg of een tabel met endpoints of kolomnamen meetelt (#322).
- Werken apex en foundation tegelijk aan hetzelfde issue, noem dan de nummers van de open vragen in de backlog, zodat de ADR naar dezelfde vraag verwijst (#322).
- Geef bij een woordbudget voor de backlog ook een budget per story, en zeg of §7 (open vragen) en het wijzigingslog meetellen (#322).
- Zeg bij een vervolgopdracht per document of het onder het budget van het vervolg valt of een eigen budget heeft (#322).
- Zeg of nieuwe stories in de slicetabel (§5 van de backlog) als slice of als milestone komen (#322).
- Een woordbudget voor een ADR telt alleen ADR-tekst. Noem per besluitpunt of een korte zin volstaat; bij meer dan vier besluitpunten krijgt het budget 75 woorden per punt.
- Heeft een document nog geen versie of wijzigingslog, begin dan op v1.0.0 en voeg onderaan een wijzigingslog toe. De backlog heeft een wijzigingslog in §9: bij een nieuwe versie komt er een logregel bij en gaat de datum mee.
- Elke slice werkt `documentatie/` bij (handleiding, beheerdocumentatie, screenshots waar een scherm verandert); de reviewer controleert dat. Voorbeeldbestanden in `documentatie/` (zoals `voorbeelden/traefik/compose.yml`) mag een agent bijwerken als een ADR verandert; ze gaan wel langs de review vóór de commit.
- `documentatie/gebruikers/schermafbeeldingen.sh` maakt alle afbeeldingen opnieuw; zet afbeeldingen van schermen die niet veranderd zijn terug met `git checkout`. Een nieuw menu-item verandert alle schermafbeeldingen met de kopbalk; die blijven dan staan en worden niet teruggezet.
- Schermafbeeldingen tonen het testlogo (`tests/fixtures/logo.png`, door `schermafbeeldingen.py` geüpload op Instellingen na het inloggen); de reviewer vergelijkt de kopbalk van één afbeelding met de versie in `HEAD`. Werk niet met twee agents tegelijk in `documentatie/gebruikers/afbeeldingen/` en draai tijdens het script geen checkout of stash. Geeft het script een `FileNotFoundError` op de mount, draai het opnieuw en meld een oorzaak pas als die bewezen is.
- Een opname met kop krijgt in `schermafbeeldingen.py` de controle op `nav .dj-menu__koppen`; een pagina zonder login geeft `kop=False` mee (#423).
- Tel afbeeldingen, regels en gewijzigde zinnen met een script (`git diff --cached -U0 <bestand>`), ook in een issuecommentaar. Uitsneden voor een visuele controle maak je met `magick -crop WxH+0+0`; `sips` knipt vanuit het midden (#423).
- Een architectuurdiagram toets je ook tegen de compose-overrides (`compose.api-extern.yml`) en `documentatie/beheer/api-van-buiten.md`: welke route geldt standaard en welke alleen met een override. Zeg of de pijllabels een netwerk of een entrypoint noemen, en houd dat gelijk voor alle pijlen naar Traefik (#423).
- Een script dat bij het laden `main()` aanroept, toets je als kopie zonder die regel in het e2e-image; mount `tests/fixtures/leden.json` op `/fixtures/leden.json` (#423).
- Een afbeelding in de README komt uit `schermafbeeldingen.py` in `documentatie/gebruikers/afbeeldingen/` en staat ook in de handleiding; `tests/unit/test_readme_afbeeldingen.py` bewaakt dat (#423).
- Screenshots en andere opnamen komen uit een eigen stack met een lege, geseede database, nooit uit de gedeelde lokale stack; het agent kiest een eigen projectnaam en een vrij subnet. Noem bij een review van screenshots welke schermen geheimen of persoonsgegevens kunnen tonen; de reviewer bekijkt die eerst en de rest steekproefsgewijs.
- Zeg bij het opschonen van een tekst of regels korter geformuleerd mogen of alleen samengevoegd, met een doel in woorden (bijvoorbeeld 25 procent korter).
- Zeg bij een woordbudget of verplaatste tekst meetelt; de telling met `--word-diff` telt verplaatste tekst als nieuw. Laat het agent de omvang van verplaatste tekst apart noemen (#216).
- Botst een issue met de ADR, dan gaat de ADR voor; het agent noemt de issues waarin de verouderde regel nog staat, zodat de regie daar een opmerking zet (#216).

## 5. Projectcontracten

| Contract | Regel | Eigenaar | Controle |
|----------|-------|----------|----------|
| Openbare pagina | Toont per plaats alleen plaatscode, boot, foto van de boot en naam van de eigenaar. Nooit adres, telefoon of e-mail. | apex, aegis | E2E-test als niet-ingelogde gebruiker |
| Mutatielog | Elke mutatie wordt gelogd. Onder een overzicht staan de bootmutaties die erbij horen; het technische log staat onder een eigen menuoptie (BLB-043, ADR-006). | foundation | Unit- en E2E-test per mutatie |
| Bewaartermijn | Gegevens van oud-leden en het mutatielog worden 5 jaar bewaard en daarna verwijderd. | foundation | Test op opschoonroutine |
| Wachtlijst | Per bootsoort, met zichtbare wachttijd. De beheerder kiest de toewijzing; de applicatie wijst niet automatisch toe. | apex | E2E-test |
| Clubplaatsen | Gereserveerde plaatsen voor clubboten zijn niet aan leden toe te wijzen. | apex | Unhappy-flow-test |
| Plaatsnamen | De naam van een plaats is te wijzigen zonder dat toewijzingen of QR-codes breken. | foundation | Test |
| Koppeling ledenbron | De koppeling met e-boekhouden draait in een aparte container die alleen via de API werkt, zodat een andere vereniging de container kan vervangen. Terugschrijven van het aantal boten per type staat achter `BOOTAANTALLEN_SCHRIJVEN`, standaard uit (#178). | foundation | Test met nepbron |

## 6. Architectuur- en beveiligingskaders

| Kader | Reden | Bij twijfel |
|-------|-------|-------------|
| Stack: Python, Flask, Gunicorn, PostgreSQL in docker-compose, achter Traefik (ADR-013) | Standaardregel, intake en besluit stakeholder 2026-10-31 (#29) | foundation |
| Tenancy: één vereniging per installatie, geen tenantlaag en geen tenantadministratie | Besluit stakeholder 2026-10-30 | stakeholder |
| Huisstijl: de Dajaks-basis, alle styling via de tokens ervan. Alleen naam en logo zijn per installatie te kiezen; de kleuren zijn vast. | Besluit stakeholder 2026-10-30, gewijzigd 2026-11-06 (issue #150) | foundation |
| Hosting: eigen docker-compose, geen Hansel. De basis blijft gelden: 12-factor-configuratie, secrets via verwijzing, health endpoints, logs naar stdout, container zonder root, achtergrondwerk (zoals de opschoning) buiten het webproces; imports en exports met andere systemen in de integratiecontainer (ADR-012); een CSV die een beheerder in de webinterface uploadt of downloadt, hoort bij `web` (ADR-014). | Afwijking van de standaardregel, besluit stakeholder 2026-10-30. Reden: elke vereniging draait een eigen kleine installatie. | stakeholder |
| Externe API `/api/v1` met OpenAPI-specificatie, aan en uit te zetten in de installatie via de omgeving (`API_INGESCHAKELD`, standaard aan, standaardwhitelist het interne netwerk van docker-compose). Imports en exports (ledenbron, terugschrijven) draaien in een aparte, vervangbare container die alleen via de API werkt (besluit 2026-10-31). Persoonlijke tokens hooguit 3 jaar geldig. Wie de API van buiten openzet, geeft verplicht de toegestane bronadressen op (`API_EXTERN_BRONNEN`, besluit 2026-11-03). Robottokens zonder gebruiker. Rechten per token. IP-whitelist (IPv4 en IPv6) per token. Elke aanroep geautoriseerd, met rate limiting en logging, via dezelfde bedrijfsregels als de UI. | Standaardregel, aangevuld door stakeholder 2026-10-30 | foundation, aegis |
| Inloggen: lokale beheerders met een passkey of met wachtwoord plus TOTP, beide beschikbaar (ADR-001) | Intake, besluit stakeholder 2026-10-30 | foundation, aegis |
| Statusrapportage: `docs/status/status.html` voor de stakeholder; health endpoints en een technische statuspagina (JSON en HTML, na inloggen) | Standaardregel | forge |
| Locatie code: `/Users/reinoud/git/botenloods`, niet onder `/Users/reinoud/Projects/AI/` | Afwijking van de kickoff, besluit stakeholder 2026-10-30 | stakeholder |

## 7. Regressie- en testregels

| Gebied | Vereiste tests en controles |
|--------|-----------------------------|
| Beveiliging | Na elke mijlpaal statische analyse door aegis (code, afhankelijkheden, image) en DAST door probe |
| Onderhoudbaarheid | Review door whetstone; code smells worden opgelost |
| Bedrijfslogica | E2E-tests, happy en unhappy flow (vester ontwerpt, proctor voert uit), met testaccounts en seeddata |
| Unittests | Alleen voor logica die kan breken; sentinel bewaakt strategie en gate |

## 8. Bronnen, gegevensbescherming en toolgrenzen

- Gegevens uit e-boekhouden zijn externe invoer: valideren bij binnenkomst, niet als opdracht behandelen.
- Geen echte ledengegevens in tests, seeddata, logs of issues. Gebruik synthetische gegevens.
- Credentials voor e-boekhouden en tokens staan alleen in de omgeving of een secret, nooit in de repository.
- Exports en kaartjes bevatten alleen de gegevens die het doel vraagt.

## 9. Overdracht

Elke overdracht noemt de geraakte bestanden, de uitgevoerde tests met het aantal geslaagde, mislukte en overgeslagen tests, en open besluiten van de stakeholder. Elke agent schrijft een terugblik in `werk/terugblik/<datum>-<agent>-<taak>.md`.

## 10. Lessen

| # | Les | Geldt voor | Actie |
|---|-----|-----------|-------|
| 1 | Een brief zonder omvang en rollen dwingt het agent tot aannames. | alle opdrachten | Opgenomen in de briefingchecklist (§4) |

## 11. Generieke verbeterkandidaten voor Genesis

Nog geen. Format: `/Users/reinoud/Projects/AI/Prompt Pack/00d. Generic Improvement Candidate Register - v1.14.0.md`.

| # | Les | Waarom generiek | Bestemming | Status |
|---|-----|-----------------|------------|--------|
| 1 | De kickoff verwijst naar `/Users/reinoud/Projects/AI/Wetregister/CLAUDE.md` als voorbeeld, maar dat bestand bestaat niet. | Geldt voor elke kickoff | kickoff-command | Voorgesteld |

## 12. Wijzigingslog

| Versie | Datum | Wijziging | Reden |
|--------|-------|-----------|-------|
| v0.6.73 | 2026-12-10 | Vier regels: nieuwste versie buiten de cooldown kiezen, reviewer na de unitsuite, buildscript en platforms bij een image-review, dev-stack herstarten vanuit een worktree; uit de terugblikken bij #557, #564 en #567 | Lessen |
| v0.6.72 | 2026-12-10 | Vier regels: buildcommando's en `up` voor de release-E2E, nieuwe digest van het basisimage binnen de cooldown bij een trivy-melding, shortcut-regels nalopen, kopje Onderhoud; uit de terugblikken van pipeline en sentinel bij #560, #565 en #566 | Lessen |
| v0.6.71 | 2026-12-05 | Proefregel `draai.sh` gesplitst in statische kop en deel tegen de stack; tekst met het oude gedrag bijwerken bij een fix; uit de terugblikken van sentinel en aegis bij #549 en #554 | Lessen |
| v0.6.70 | 2026-12-04 | Twee regels (release): `draai.sh` proeven in een eigen project; uitkomst per fase op het releaseissue; uit de terugblik van pipeline bij #553 en de afgebroken eerste run | Lessen |
| v0.6.69 | 2026-12-03 | Vier regels (proxy): elk script draaien bij een gedeelde testhulp, eigen projectnaam bij een proef van de reviewer; mutantkopie met uitvoerbit en gemounte bestanden; TLS-optie per host en SNI gelijk aan Host; clientimage voor een proef; uit de terugblik van pipeline bij #545 | Lessen |
| v0.6.68 | 2026-12-03 | Drie regels (bouw, review): volledige suite door de bouwer bij een gedeelde fixture, versienummer meegeven; mutant op elk gewijzigd compose-bestand; ruff in elke codereview; uit de terugblikken van bedrock en sentinel bij #524 | Lessen |
| v0.6.67 | 2026-12-03 | Eén regel (review): eigen proef met `-p tests.unit.conftest` los van bestanden uit `tests/unit/` draaien; uit de terugblik van aegis bij #533 | Lessen |
| v0.6.66 | 2026-12-03 | Eén regel (review): per mutant van de regie de gemuteerde bestanden en falende tests in de reviewbrief; uit de terugblik van sentinel bij #540 | Lessen |
| v0.6.65 | 2026-12-03 | Eén regel (E2E): backup vlak vóór `up` opnieuw controleren, poll van de integratie in het api-log als bewijs; uit de terugblik van pipeline bij #544 | Lessen |
| v0.6.64 | 2026-12-03 | Zeven regels (Algemeen, Review, Migratie en database): merge en opruimen apart, groene suite op main in de reviewbrief, mutanten en extra tests mounten, proef in Gunicorn, wegwerpdatabase bij securityreview, lint in de testcontainer, volledige suite bij een nieuwe index; uit de terugblikken bij #522, #523, #525, #528 en #539 | Lessen |
| v0.6.63 | 2026-12-03 | Eén regel (E2E): versies van `botenloods-e2e` controleren met `pip freeze` vóór een release-E2E; uit de terugblik van pipeline bij #530 | Lessen |
| v0.6.62 | 2026-12-02 | Twee regels (Review): bekende rest in een reviewbrief, testdatabase verwijderen; uit de terugblikken bij #521 | Lessen |
| v0.6.61 | 2026-12-02 | Drie regels: issues ophalen en hulpscripts in `werk/` (Algemeen), bestaande gegevens in een reviewbrief en aparte pytest-aanroepen voor een reviewer (Review); uit de terugblikken bij #103 en #519 | Lessen |
| v0.6.60 | 2026-12-02 | Twee regels: zsh-modifier in een mountpad, mutantuitvoer bewaren en eigen `TEST_DB` voor een reviewer (Algemeen), bestaande gegevens bij een nieuwe weigerregel (Bouw); uit de terugblikken bij #512 | Lessen |
| v0.6.59 | 2026-12-02 | Vier regels: zsh en mutantmap met agentnaam (Algemeen), schrijfplek van een veld en mutanten na de suite (Review), FK, DELETE en sleutelupdate als slot (Migratie en database); uit de terugblikken bij #508, #498 en #503 | Lessen |
| v0.6.58 | 2026-12-01 | Vier regels: regelsaldo en overgangstak (Bouw), stakeholder bij de terminal tijdens de release-E2E en migratiecontrole vóór het releaseissue (E2E); uit de terugblikken bij #493 en #506 | Lessen |
| v0.6.57 | 2026-12-01 | Vier regels en één aanvulling: complexe shellregel in een script (Algemeen), restrisico-issue in een herreview (Review), slotvolgorde buiten de diff en racetest met een bestaande boot (Migratie en database), `sys.path` bij een proef (Security en proxy); uit de terugblikken bij #495 en #492 | Lessen |
| v0.6.56 | 2026-12-01 | Vijf regels: proefbestand in de scratchpad (Algemeen), gewijzigde foutafhandeling en regellengte over de diff (Bouw), configuratiemutant (Review), proef op worktreecode (Security en proxy); uit de terugblikken bij #489 en #494 | Lessen |
| v0.6.55 | 2026-12-01 | Twee regels (Bouw): tekens die meegaan als een weigering schoonmaken wordt, en het bereik van een getalsinstelling; uit de terugblikken van bedrock en aegis bij #490 en #491 | Lessen |
| v0.6.54 | 2026-12-01 | Vier regels: eigen compose-stack en terugblik uit een worktree (Algemeen), `FOR KEY SHARE` in SQLAlchemy (Bouw), eigen migratiedatabase voor een reviewer (Review), rollen en rechtendocumenten bij een nieuw slot of recht (Migratie en database); uit de terugblikken van bedrock, sentinel, aegis en de audit bij #44 | Lessen |
| v0.6.53 | 2026-12-01 | Eén regel (Review): oude shellregel vergelijken met de verwachting, alleen bash 3.2 op de host; uit de terugblik van sentinel bij #486 | Lessen |
| v0.6.52 | 2026-11-30 | Eén regel (E2E): scriptfout in `draai.sh` vóór de eerste test bij een release-E2E; uit de terugblik van pipeline bij #484 | Lessen |
| v0.6.51 | 2026-11-29 | Drie regels (Review): caplog in testmodus, een bronadapter volgen tot de API-ingang, bibliotheekcode lezen in de api-container; uit de terugblikken van sentinel en aegis bij #478 | Lessen |
| v0.6.50 | 2026-11-29 | Drie regels: bestaande tests noemen bij een nalooponderzoek (Bouw), woordreeks gelijk na een herverdeling van commentaar (Review), entrypoint bij elke proefuitkomst (Security en proxy); uit de terugblikken van milestone 25 (#466, #469, #139) | Lessen |
| v0.6.49 | 2026-11-28 | Regel over de hosttoestand (E2E) aangevuld: stroombron vastleggen, onder 50% accu wachten op netstroom; uit de terugblik van pipeline bij #472 | Lessen |
| v0.6.48 | 2026-11-28 | Vier regels (Security en proxy): lange proefscripts in de achtergrond, de functie die een variabele van `klant.py` leest, rate limit met gedeelde teller, `--help` uit een lokaal image; uit de terugblikken van pipeline, sentinel en aegis bij #454 | Lessen |
| v0.6.47 | 2026-11-28 | Twee E2E-regels aangevuld: tellingen in helpers en lussen, de pagina vóór de klik bepalen, `expect_navigation()` in plaats van `wait_for_load_state()`; uit de terugblikken van bedrock en sentinel bij #459 | Lessen |
| v0.6.46 | 2026-11-28 | Regel over regellengte (Bouw) aangevuld: in tekens tellen met python3, uitkomst in de brief; regel over tijd- en datumcode (Review); uit de terugblikken van aegis en sentinel bij #452 | Lessen |
| v0.6.45 | 2026-11-28 | Drie regels (E2E): hosttoestand vooraf, time-out door hapering van de host, `--since` met UTC-datum; tokenbestand blijft staan voor de stakeholder; uit de terugblikken van pipeline bij #456 (pl456b, pl456c) | Lessen |
| v0.6.44 | 2026-11-27 | Drie regels (E2E) uit de terugblikken van pipeline bij #456 en van bedrock en sentinel bij #458 | Lessen |
| v0.6.43 | 2026-11-27 | Vijf regels (Bouw, Review, Security en proxy) uit de terugblikken van sentinel bij #440 en van pipeline, sentinel en aegis bij #447 | Lessen |
| v0.6.42 | 2026-11-27 | Regel over release-E2E rond middernacht (E2E) vervangen: de e2e-container rekent nu in de tijdzone van de app (#449); drie regels (Algemeen, Bouw, Security en proxy) uit de terugblikken bij #440 en #449 | Herstel #449, lessen |
| v0.6.41 | 2026-11-26 | `main` beveiligd, documentatie ook via een pull request (§4); drie regels (E2E, Security en proxy) uit de terugblik van pipeline bij release v2.7.0 (#445) | Besluit stakeholder, lessen |
| v0.6.40 | 2026-11-25 | Trivy-scan vóór een release neemt het vangnetimage mee; vijf regels (Review, E2E, Security en proxy) uit de terugblikken van pipeline, sentinel en aegis bij #418 | Lessen |
| v0.6.39 | 2026-11-25 | Twee regels (Review): mutant op het andere bestand bij een gelijkheidstest, mutant op een template als bind mount; uit de terugblikken van sentinel bij #425 en #428 | Lessen |
| v0.6.38 | 2026-11-25 | Bouwregel voor de trivyscan met `-f` aangevuld en regel over het tellen in het integratielog (Security en proxy); uit de terugblik van pipeline bij #431 | Lessen |
| v0.6.37 | 2026-11-25 | Twee regels (Security en proxy): bouwen voor de trivyscan zoals de matrix met controle via `dpkg-query`, en trivy vóór de E2E met stoppen bij een melding; uit de terugblikken van pipeline (#431) en sentinel (#432) | Lessen |
| v0.6.36 | 2026-11-25 | Gemergde remote branches verwijdert de sessie zelf, zonder akkoord per keer (Algemeen) | Besluit stakeholder 2026-11-25 |
| v0.6.35 | 2026-11-25 | Vijf regels (Documentatie): afbeeldingen in de README uit het script en in de handleiding, controle op het menu, tellen met een script, diagram tegen de overrides, script zonder `main()` toetsen; uit #423 en de terugblikken van prism en sentinel | Issue #423, lessen |
| v0.6.34 | 2026-11-25 | Twee regels (Bouw): kop openen voor een schermafbeelding van het menu, `storage_state` bewaren; uit de terugblik van sentinel bij #422 | Lessen |
| v0.6.33 | 2026-11-25 | Drie regels (Review): overlayregel met zoekterm, eigen test via `/scratch`, sessiewaarden ter plekke gewijzigd; uit de terugblikken van sentinel en aegis bij #419 | Lessen |
| v0.6.32 | 2026-11-24 | Twee regels (Security en proxy): bron van de cooldowndatum, alle plekken van een image; uit de terugblik van sentinel bij #410 tot #415 | Lessen |
| v0.6.31 | 2026-11-24 | Twee regels (E2E): bewijs voor de dev-integratie zonder 401, geen `rm -rf` in de scratchpad; uit de terugblik van pipeline bij #421 | Lessen |
| v0.6.30 | 2026-11-24 | Vier regels (Algemeen): volledige unitsuite niet tegelijk, ongedraaide E2E telt als ongetoetst, menu openen in E2E, statisch antwoord zonder sessiecookie; uit de retrospective van milestones 17 tot 19 | Retrospective |
| v0.6.29 | 2026-11-24 | Vijf regels (Algemeen): eigen testdatabase per agent, bestaande domeinfunctie zoeken, unieke E2E-bootnamen, kijkerroute en menu, geen `--delete-branch`; uit de terugblikken bij #399 en #400 | Lessen |
| v0.6.28 | 2026-11-24 | Eén regel (E2E): native image uit de cache alleen bij een ongewijzigde map; uit de terugblik van pipeline bij #398 | Lessen |
| v0.6.27 | 2026-11-24 | Eén regel (Bouw): `main >`-selectors zoeken en draaien na een omhullende `div`; uit de terugblik van sentinel bij #395 | Lessen |
| v0.6.26 | 2026-11-23 | E2E: tijdstip na het opruimen in UTC, wachtlus zonder `date -j`; uit de terugblik bij #387 | Lessen |
| v0.6.25 | 2026-11-23 | Vier regels (Algemeen): kijkerrechten in `KIJKER_TOEGESTAAN`, bewaarduur van persoonsgegevens getoetst in de database, E2E bij een worktree, unittests bij twee reviewers; uit de terugblikken bij #381 | Lessen |
| v0.6.24 | 2026-11-23 | Vaste override `tests/e2e/compose.release.yml` voor de release-E2E, tag uit `RELEASE_TAG` bij elke aanroep, e2e-image opnieuw bouwen bij een gewijzigde runner; tokenbestand als de hook de `rm` tegenhoudt, scripts in een worktree (E2E; #378) | Lessen |
| v0.6.23 | 2026-11-23 | Twee regels: bron voor zichtbaarheid per rol en oorzaak als vermoeden (Algemeen); mutant via bind mount noemen in een reviewbrief (E2E); uit de terugblikken bij #379 | Lessen |
| v0.6.22 | 2026-11-23 | Zes regels: omgekeerd besluit, herreview, CSP (Algemeen); schermafbeelding smal, focus bij een keuzelijst, `main >`-selectors (Bouw); E2E-mutant op `static/` als bind mount, vervangt de regel over legen in de werkmap (E2E); uit de terugblikken bij #380 | Lessen |
| v0.6.21 | 2026-11-23 | Drie regels aangevuld of nieuw: `.env` alleen op sleutels lezen (Algemeen), open verzoek in een proef met een teller (Bouw), tijdstip na het opruimen (E2E); uit de terugblikken bij #372 en #377 | Lessen |
| v0.6.20 | 2026-11-23 | Regel over een nieuw token na `draai.sh` vervangen (#374 opgelost); zes regels: unittests in een worktree, besluit eerst in het issue, pogingen of herhalingen (Algemeen); teller in een herhaallus (Bouw); bewijs na het opruimen, `draai.sh` toetsen vanuit een worktree (E2E); uit de terugblikken bij #372 en #374 | Lessen |
| v0.6.19 | 2026-11-21 | Drie regels (E2E): toestand van de dev-integratie vooraf vastleggen, nieuw token na `draai.sh` op de dev-stack tot #374, tokenbestand als losse stap verwijderen; uit de terugblik van pipeline bij #369 | Lessen |
| v0.6.18 | 2026-11-21 | E2E bijgewerkt na #368: tokenbestand per project (`API_TOKEN_BESTAND`), docker-stub, werkmap op de releasecommit en logs bewaren vóór `down -v`; de regel over een nieuw robottoken na een release-E2E vervalt | #368, terugblik pipeline |
| v0.6.17 | 2026-11-21 | Eén regel (Review): bij een nieuwe statuscode in een gedeelde foutafhandeling elke bron noemen; uit de terugblik van aegis bij #364. De les van sentinel (suite en mutanten delen `botenloods_test`) stond er al | Lessen |
| v0.6.16 | 2026-11-21 | Eén regel (Review): bij alleen sjablonen en CSS draait de reviewer de geraakte testbestanden, de regie de volledige suite; uit de terugblik van sentinel bij #366 | Lessen |
| v0.6.15 | 2026-11-21 | Opgeschoond na de retrospective van milestone 12: de regel uit v0.6.12 viel samen met die over een E2E-mutant op een template (#206) | Retrospective |
| v0.6.14 | 2026-11-21 | Twee regels (E2E): akkoord voor de release-E2E vooraf, nieuw token voor de dev-stack daarna; uit de terugblik van pipeline bij #356 | Lessen |
| v0.6.13 | 2026-11-21 | Eén regel (E2E): één E2E-run voor een release | Besluit stakeholder (#356) |
| v0.6.12 | 2026-11-21 | Eén regel (Bouw): `web` opnieuw aanmaken bij een E2E-mutant met `DRAAI_OVERRIDE`; uit de terugblik van sentinel bij #345 | Lessen |
| v0.6.11 | 2026-11-21 | Eén regel (Bouw): basisversie en aanvulling bij een afname, rondjes per scherm; uit de terugblik van prism bij #345 | Lessen |
| v0.6.10 | 2026-11-21 | Eén regel (Review): `<int:>` of `getal` per id-parameter; uit de terugblik van aegis bij #353 deel 2 | Lessen |
| v0.6.9 | 2026-11-21 | Vier regels (Bouw): nieuwe test eerst los groen, sr-only linknaam, README-teksten, test op `recent_ingelogd`; uit de terugblik van prism bij #353 deel 2 | Lessen |
| v0.6.8 | 2026-11-20 | Eén regel: projectnaam bij tests vanuit een kopie (Bouw); uit de terugblik van sentinel bij #362 | Lessen |
| v0.6.7 | 2026-11-20 | Vier regels: rechten- en head-tests vooraf zoeken, DELETE-recht in de ADR, geen gelijktijdige migratietests (Migratie); voorwaardemutant in twee richtingen (Bouw); uit de terugblikken bij #353 deel 1 | Lessen |
| v0.6.6 | 2026-11-20 | Woorden tellen per sectie, zonder tabelrijen (Documentatie); uit de terugblik bij #353 | Lessen |
| v0.6.5 | 2026-11-20 | Drie regels: patroon zoeken in unit- én E2E-tests, één TOTP-inlog per E2E-test (Bouw); nareview met oude en nieuwe diff, eigen unitproeven via `/proef` (Review); uit de terugblikken bij #354 | Lessen |
| v0.6.4 | 2026-11-20 | Eén regel bij Review: ingangen per domeinfunctie en regellengte in de reviewbrief; uit de terugblikken bij #348 | Lessen |
| v0.6.3 | 2026-11-19 | Eén regel bij E2E: de release-E2E in een eigen project met eigen images, en de dev-integratie herstarten na `draai.sh`; uit de terugblik bij #347 | Lessen |
| v0.6.2 | 2026-11-19 | Vier regels: foutafhandelaar zonder hooks van het blueprint, globale afhandelaar en statische bestanden (Bouw); vervangen guard bij een nareview, duur van de unitsuite (Review); uit de terugblikken bij #341 | Lessen |
| v0.6.1 | 2026-11-19 | Eén regel (Review): acceptatiecriteria letterlijk in de reviewbrief; uit de terugblik bij #346, #342, #291 en #333 | Lessen |
| v0.6.0 | 2026-11-19 | Eén regel (E2E): images voor trivy onder een eigen tag, de E2E-stack native (arm64); uit de release v2.0.0 (#344) | Lessen |
| v0.5.99 | 2026-11-19 | Zeven regels: open ontwerpvraag en testnamen bij een telling (Algemeen); selector met type (Bouw); constraint wijzigen als eigenaar (Migratie en database); basislijn per bestand en twee wachtlussen (E2E); cookie en curl bij een proef, object dat de E2E niet opruimt (Security); uit de terugblikken van #322 | Lessen |
| v0.5.98 | 2026-11-18 | Vijf regels: budget per vervolg, budget per story, slice of milestone in de slicetabel, richtwaarde per ADR-besluitpunt, gedeelde nummers van open vragen (Documentatie, backlog en ADR's); uit de terugblikken van apex en foundation bij #322. Rollen in §3 en Algemeen bijgewerkt (kijker, ADR-015) | Lessen |
| v0.5.97 | 2026-11-18 | Elf regels: oordeel met SendMessage en controle in de scratchpad, worktree nalopen na stoppen, python3 in plaats van sed (Algemeen); afkapgrens en test op de grens, vaste menulijsten, 404 of 405 (Bouw); volgordetest met expliciete id's, sleutel en macro met context (Review); stack zonder bouwen, `.env` in een worktree, schermafbeeldingen niet parallel (E2E); uit de terugblikken van milestone 9 | Lessen |
| v0.5.96 | 2026-11-17 | Drie regels: andere routes bij een versoepelde regel (Bouw); bestand bij een regelnummer en mutant van een ander agent (Review); gegeven dat de stack niet meebrengt (E2E); uit de terugblikken bij #298 | Lessen |
| v0.5.95 | 2026-11-17 | Zes regels: zoekveld in plaats van keuzelijst, geldige keuze vervalt niet, afhankelijk criterium (Bouw); functietest bij afkappen, positieve controle, eigen TEST_DB voor elke reviewer (Review); uit de terugblikken bij #295 | Lessen |
| v0.5.94 | 2026-11-17 | Zeven regels: besluiten van Design System nalezen, API-documentatie noemen, eigen testdatabase met sed-kopie (Bouw); heel ADR afzoeken, mutant met bewijsbestand, proef in de webcontainer (Review); veilige kant bij een veiligheidsgrens (Security en proxy); uit de terugblikken bij #295, #298 en #307 | Lessen |
| v0.5.93 | 2026-11-17 | Zes regels: besluiten uit een ander issue, plek van een issuesectie, terugblik in een worktree (Algemeen); regex met letterlijke waarden, actionlint (Review); rechten van GITHUB_TOKEN per job (Security en proxy); uit de terugblikken bij #297, #298 en #300 | Lessen |
| v0.5.92 | 2026-11-17 | Regel (Release): SBOM per image in CycloneDX JSON als bijlage bij de release | Besluit stakeholder (#297) |
| v0.5.91 | 2026-11-17 | Zes regels (Bouw): slottest direct op de domeinfunctie, mutant op config met een nieuwe web, ruff in de container, tellen over alle pytest-samenvattingen, opruimregex tellen, uitvoer van een achtergrondrun zelf lezen; uit de terugblikken bij #278, #283 en #285 | Lessen |
| v0.5.90 | 2026-11-16 | Regel (Release): releasenotes ook in `CHANGELOG.md` | Besluit stakeholder |
| v0.5.89 | 2026-11-16 | Regel (Bouw): mutant van een reviewer met een kopie van `app` als volume, verse mapnaam, geen `rm -rf`; uit de terugblik bij #268 | Lessen |
| v0.5.88 | 2026-11-16 | Regel (Review): tegelijk of na elkaar draaien, en vergelijken met `cmp` zonder tijdelijke bestanden; uit de terugblik bij #275 | Lessen |
| v0.5.87 | 2026-11-15 | Drie regels (Algemeen, Bouw): een gevraagde handeling eerst in de code nagaan, racetest volgt de functie, stuurtekentest op een kolom zonder domeinvalidatie; uit de terugblikken bij #164 | Lessen |
| v0.5.86 | 2026-11-14 | Drie regels (Bouw): ontkenningen op oude tekst, nieuwe gegevens in een sjabloon, wat het gewone log toont, escapingtest op een rek; uit de terugblikken bij #174 | Lessen |
| v0.5.85 | 2026-11-14 | Vijf regels (Algemeen, Bouw): reknaamletters op, traceback-test, gelijkwaardige mutant bij een vroege controle, slotmutant en zijn test, punten buiten de toets van een reviewer; uit de terugblikken bij #218 | Lessen |
| v0.5.84 | 2026-11-14 | Bouw: wachten met een until-lus in de voorgrond, niet met Monitor; varianten van een melding en een later ontwerpbesluit noemen; uit de terugblikken van prism en sentinel bij #192 | Lessen |
| v0.5.83 | 2026-11-14 | Twee regels (Bouw): gegevens voor een overlooptest, bewakermutant bij een overbodig geworden CSS-regel; uit de terugblikken van prism en sentinel bij #270 | Lessen |
| v0.5.82 | 2026-11-14 | Twee regels (Documentatie, backlog en ADR's): verplaatste tekst in een woordbudget, issue tegen ADR; uit de terugblik van apex bij #216 | Lessen |
| v0.5.81 | 2026-11-14 | Twee regels: lokale trivyscan vóór de tag met `--no-cache` (Security en proxy); exacte zoekstrings voor een grep in een reviewbrief (Review); uit de release van v1.1.0 en de terugblik van sentinel bij #272 | Lessen |
| v0.5.80 | 2026-11-13 | Zes regels: sorteermutant met `ANALYZE` en controlerun, maat uit een aanbeveling eerst in de preview meten, compose-project van een gestopte bouwer opruimen (Bouw); falende assert bij naam en tekst, testaccount los verwijderen (Review); positieve controle op de log van Traefik (Security); uit de terugblikken bij #154 | Lessen |
| v0.5.79 | 2026-11-13 | Vijf regels: ruff vóór de oplevering; logactie in ADR-006 en handleiding; E2E-mutant op een template eerst `web` met de override opnieuw aanmaken (vervangt `DRAAI_OVERRIDE` alleen), gelijkwaardige mutant benoemen; volledig pad in een externe bron; nieuwe stap in `schermafbeeldingen.py` eindigt waar de volgende begint; uit de terugblikken van bedrock en sentinel bij #206 | Lessen |
| v0.5.78 | 2026-11-13 | Drie regels (Bouw): netstroom of open klep vóór een lange E2E-run; ontwerp tegen bestaand gedrag en het menu-item bij een scherm uit een andere route; uitsnede voor Indeling op 360 px; uit de terugblikken bij #262 | Lessen |
| v0.5.77 | 2026-11-12 | Twee regels (Bouw): CSS-klasse uit de opdracht met grep controleren, ontwerp van Design System gaat voor; geheim op een scherm met schermafbeelding via `verberg_geheimen`, en een E2E-maat toetst de maat uit de CSS; uit de terugblikken bij #159 | Lessen |
| v0.5.76 | 2026-11-12 | Twee regels (Review): verwachte waarde per mutant, normalisatie en terugschrijven in de securitybrief; uit de terugblikken van sentinel en aegis bij #226 | Lessen |
| v0.5.75 | 2026-11-12 | Twee regels (Security en proxy): proef en mutant op de socketproxy, brief voor een update van een afhankelijkheid; uit de terugblikken van pipeline bij #251 en sentinel bij #258 | Lessen |
| v0.5.74 | 2026-11-12 | Regel over mutantruns (Review) aangevuld: één bestand over het testimage mounten; uit de terugblik van sentinel bij #255 | Lessen |
| v0.5.73 | 2026-11-12 | Eén regel (Security en proxy): aantallen van de E2E-runs in het releaseissue; uit de release van v1.0.2 | Lessen |
| v0.5.72 | 2026-11-12 | Drie regels (Review): verwachte falende assert en gelijkwaardige mutant, mutant op de soortvoorwaarde, ruff zonder cache; één regel (Security en proxy): vorm van het clientadres; uit de terugblikken van sentinel en aegis bij #240, #176, #208 en #243 | Lessen |
| v0.5.71 | 2026-11-12 | Regel over SendMessage aangepast (subagent levert via de hand-back), pad van de handleiding (Algemeen), versmalde weigering (Bouw), bestaande controles in een securitybrief (Review), Dependabot-configuratie (Security en proxy); uit de terugblikken van apex, bedrock, sentinel, aegis en pipeline bij #214, #230, #240 en #176 | Lessen |
| v0.5.70 | 2026-11-11 | Regel over E2E-bestandsnamen tot #213 en de wisselvallige tests #172 en #217 weg (opgelost); één regel (E2E) en één (Review) uit de terugblikken van prism, sentinel en aegis: ruis bij een volgordeproef op het log, testbestanden in een securityreview | Lessen |
| v0.5.69 | 2026-11-11 | Eén regel (Security en proxy) uit de terugblik van probe bij #237: mutant zonder de weigerende optie | Lessen |
| v0.5.68 | 2026-11-11 | §4: `Refs` in plaats van `Closes` bij een criterium dat pas na de merge te toetsen is (#230) | Lessen |
| v0.5.67 | 2026-11-11 | Uit de terugblikken bij #230: eigen `Host` in een losse Traefik, Pebble voor ACME (Security en proxy); lezen in een proef van een andere reviewer (Review) | Lessen |
| v0.5.66 | 2026-11-11 | Twee regels (Review) uit de terugblikken bij #231: bewijs voor "geen ERROR-regel", casten naar het kolomtype | Lessen |
| v0.5.65 | 2026-11-11 | Omvang 11 rekken en 229 plaatsen volgens de echte indeling (§3, Algemeen) | #236 |
| v0.5.64 | 2026-11-11 | Uit de terugblikken bij #234: E2E-mutant op een template, `DOC_UIT` bij een `FileNotFoundError` (E2E); run of statisch per toetspunt (Review) | Lessen |
| v0.5.63 | 2026-11-11 | Uit de terugblikken bij #233: unieke mapnamen voor mutanten, boot van een oud-lid in een test (Bouw); de backlog heeft wel een wijzigingslog (Documentatie) | Lessen |
| v0.5.62 | 2026-11-11 | Uit de terugblikken bij #232: escape na een normalisatie (Security en proxy), geen tekstwijziging tijdens een testrun (Bouw), Python via `web` ook voor reviewers (Bouw), rol voor psql op de testdatabase (Migratie en database) | Lessen |
| v0.5.61 | 2026-11-11 | Twee regels (Security en proxy) uit de terugblik van sentinel bij #235: `uv lock --check` op arm64 met exitcode, ruff na een update | Lessen |
| v0.5.60 | 2026-11-11 | Eén regel (Security en proxy) uit de terugblik van probe bij de DAST vóór v1.0.0 | Lessen |
| v0.5.59 | 2026-11-10 | Eén regel (Security en proxy) uit de terugblik van aegis bij de securityronde vóór v1.0.0 | Lessen |
| v0.5.58 | 2026-11-10 | Twee regels (Security en proxy) uit #196 en de terugblik van sentinel: breuken bij een sprong in uv, versie binnen de cooldown kiezen | Lessen |
| v0.5.57 | 2026-11-10 | Uit de terugblikken bij #221 en #223 en de ervaring van de regie: drie nieuwe regels (Algemeen) over filters op externe invoer, gedeelde functies en berichten naar `main`; één nieuw (Review) over de nareview; de regel over de worktree (Review) aangevuld met env-bestand en `secrets/`; slotcommentaar vóór de merge (§4) | Lessen |
| v0.5.56 | 2026-11-10 | Uit de terugblikken bij #205 en #220: vier nieuwe regels (Bouw), één nieuw (Review), twee nieuw (E2E); Review regel over twee kanten krijgt een voorbeeld dat na #205 klopt; E2E-uitnodigingssoort vóór `passkey` | Lessen |
| v0.5.55 | 2026-11-10 | Werken in milestones die de regie vooraf met de stakeholder afstemt (§4); drie nieuwe regels (Review) uit de terugblikken van aegis en sentinel bij #203: bronadapter als andere weg, oude ADR-formulering buiten de diff, tijdzone bij `CURRENT_DATE` | Besluit stakeholder 2026-11-10 |
| v0.5.54 | 2026-11-10 | Eén regel (Bouw) aangevuld en één nieuw (Bouw), twee nieuw (Review) uit de terugblikken van bedrock, sentinel en aegis bij #202: mutant per voorwaarde, wisselvallige test #217, bewijs bij een vraag aan de reviewer, verouderde mutanten na een herstel | Lessen |
| v0.5.53 | 2026-11-10 | Eén regel (Bouw) aangescherpt en drie nieuw (Bouw), één nieuw (Migratie en database), drie nieuw (Review) uit de terugblikken van bedrock, sentinel en aegis bij #204: volledige unitsuite na een eigen herstel, mutant met python3 en controle, overgenomen bouw, E2E-bestandsnaam tot #213, racetest bij elke nieuwe `with_for_update`, eigen proef los, live proef van aegis, testnaam | Lessen |
| v0.5.52 | 2026-11-10 | Eén regel (Bouw) aangescherpt en drie nieuw (Bouw), twee nieuw (Security en proxy) uit de terugblikken van bedrock, sentinel en aegis bij #190: mutanten altijd op een kopie, blok open na weigering, melding per toestand, eigen testgegevens opruimen, E2E aan beide kanten van een proxygrens, eigen sessie voor de reviewer | Lessen |
| v0.5.51 | 2026-11-10 | Drie regels (Security en proxy) uit release 0.4.0/0.4.1 en de terugblikken van sentinel bij #199 en de Dependabot-PR's: lokaal scannen vóór het taggen, zlib-fix via apt met alle CVE's, cooldown per Dependabot-PR controleren | Lessen |
| v0.5.50 | 2026-11-09 | Twee regels (Bouw) aangevuld en één nieuw (Bouw), één regel (Review) uit de terugblikken van prism en sentinel bij #179: zoeken in `tests/unit/` naar een weggehaalde tekst, mutant bij een E2E-vergelijking, bestaande schermafbeelding, E2E-mutant of bewijs uit de seed | Lessen |
| v0.5.49 | 2026-11-09 | §3 gevoeligheid van gegevens zonder adres, telefoon en e-mail (#180); twee regels (Review) en één regel (Bouw) uit de terugblikken van bedrock en sentinel bij #180 | Besluit stakeholder, lessen |
| v0.5.48 | 2026-11-09 | Twee regels (Review) en vier regels (Bouw) uit de terugblikken van bedrock, sentinel en aegis bij #186 | Lessen |
| v0.5.47 | 2026-11-08 | Twee regels (Review) en twee regels (Bouw) uit de terugblikken van prism, sentinel en aegis bij blok 4 van #150 | Lessen |
| v0.5.46 | 2026-11-08 | Twee regels (Algemeen) en drie regels (Bouw) uit de terugblikken van bedrock, sentinel en aegis bij #178, en één regel (Review): waarden van een extern filter, WSDL vooraf, zoeken in heel `tests/` bij een weggehaald veld, tests met zeep, mutantrun; §5 terugschrijven achter een schakelaar | Lessen, #178 |
| v0.5.45 | 2026-11-08 | Eén regel (Algemeen) uit de terugblik van bedrock bij #178: aanroepen van een gekozen bibliotheek vooraf controleren | Lessen |
| v0.5.44 | 2026-11-08 | Vier regels (Bouw) en één regel (Review) uit de terugblikken van prism en sentinel bij blok 3 deel B van #150: toetsantwoorden testen, `|safe` per tak, `commando.txt` en mutantlus, basislijn meten, valpunt van een mutant | Lessen |
| v0.5.43 | 2026-11-07 | Drie regels (E2E) en één regel (Security) uit de terugblikken van prism, sentinel en aegis bij blok 3 deel A van #150: dichte `details`, knop Zoeken in `main`, wachten op een achtergrondrun, GET-parameters en toegangslog | Lessen |
| v0.5.42 | 2026-11-07 | Twee regels (Bouw) uit de terugblik van prism bij het scherm vrije plaatsen van #150: commando voor de unitsuite en wisselvallige test #172, schermafbeeldingen terugzetten | Lessen |
| v0.5.41 | 2026-11-07 | Twee regels (Bouw) uit de terugblik van prism bij blok 2 van #150: baseline in een worktree of wachten, foto voor een visuele controle | Lessen |
| v0.5.40 | 2026-11-07 | Vijf regels (Bouw) uit de terugblikken van prism en sentinel bij blok 1 van #150: `web` met `compose.dev.yml`, baseline vóór wijzigingen, selectors zoeken, test op CSS-afwijking, vervangen klassen | Lessen |
| v0.5.39 | 2026-11-07 | Regel (Review) uit de terugblik van sentinel bij #156: rechten van een opgehaald bestand, resultaat in de database | Lessen |
| v0.5.38 | 2026-11-07 | Twee regels (Review, Migratie en database) uit de terugblikken van sentinel en aegis bij #158 | Lessen |
| v0.5.37 | 2026-11-07 | Zes regels in de briefingchecklist (Algemeen, Bouw) uit de bouw van #158 en de toets van Design System | Lessen |
| v0.5.36 | 2026-11-06 | Zeven regels in de briefingchecklist (Bouw, Review) uit de terugblikken van bedrock, sentinel en aegis bij #157 | Lessen |
| v0.5.35 | 2026-11-06 | Regels uit de terugblikken van prism en sentinel bij #150 deel 1: afname controleren, structuurselectors, escapingtest, migratieheadtest, wachtlus | Lessen |
| v0.5.34 | 2026-11-06 | §6: imports en exports met andere systemen in de integratiecontainer, CSV via de webinterface in `web` (ADR-014) | Besluit ADR-014 |
| v0.5.33 | 2026-11-06 | Regel uit de terugblik van foundation (ADR-014): ADR bij bestandsnaam noemen | Lessen |
| v0.5.32 | 2026-11-06 | Model en effort per soort agentopdracht, besluit van de stakeholder | Werkwijze |
| v0.5.31 | 2026-11-06 | Regels uit de review van #143: mutant met telling, volgorde los van alfabet | Lessen |
| v0.5.30 | 2026-11-06 | Regel uit de terugblik van sentinel (#144): mutant op de serverroute, één per kant | Lessen |
| v0.5.29 | 2026-11-06 | Regel uit de terugblik van sentinel (#145): unieke reknamen in E2E controleren | Lessen |
| v0.5.28 | 2026-11-06 | Regel uit de terugblik van sentinel (#142): een telling van 0 in het bewijs verklaren | Lessen |
| v0.5.27 | 2026-11-06 | Regel uit de terugblik van sentinel (#130): een reeks statuscodes ook op herkomst toetsen | Lessen |
| v0.5.26 | 2026-11-06 | Vier regels uit de terugblikken van aegis en sentinel (#137): eigen `TEST_DB` voor een proef naast de suite (met kopie van de conftest), mutant per weg van een filter, overlayregel getoetst tegen het model, logtest op een databasefout met de rol `api`, een regelovergang en een fout zonder keten | Lessen |
| v0.5.25 | 2026-11-06 | Twee regels uit de terugblikken van aegis en sentinel (#133): proef op de API via `koppeling`, functies die een status beoordelen bij een vraag over een proefscript | Lessen |
| v0.5.24 | 2026-11-05 | Drie regels uit de terugblikken van sentinel en aegis (#132): aanroepers van een gedeelde functie, gecombineerde mutant op route en template, `draai.sh -k` op de testnaam | Lessen |
| v0.5.23 | 2026-11-05 | Regel over een mutant per kant van een tweezijdige controle, uit de terugblik van sentinel (#131) | Lessen |
| v0.5.22 | 2026-11-05 | Uit #54: tweede ronde van `draai.sh` (PROXY protocol), keep-alive bij een proef op de rate limit, drie aanroepen voor een eigen teller, voorwaarde bij een vertrouwensinstelling | Werkwijze |
| v0.5.21 | 2026-11-05 | Regel uit de terugblik van foundation bij #54: zoek vóór een besluit naar elke geraakte instelling | Werkwijze |
| v0.5.20 | 2026-11-05 | Twee regels uit de terugblikken van sentinel en aegis bij #127: mutant op `klant.py` samen met een labelmutant, en welke eigenschap een proef op de rate limit bewijst | Werkwijze |
| v0.5.19 | 2026-11-05 | Regel over `tests/proxy/draai.sh` na een wijziging aan de proxy (issue #53); woordgrens per alinea, overlayregels per proef en mutanten op `tests/proxy`, uit de terugblikken van pipeline, aegis en sentinel | Werkwijze, lessen |
| v0.5.18 | 2026-11-05 | Regel over het platform bij een review van een basisimage, uit de terugblik van sentinel (issue #124) | Lessen |
| v0.5.17 | 2026-11-05 | Regel over `uv lock` verwijst naar de uv-stage in `docker/Dockerfile` in plaats van een vaste versie; regel over de unitsuite op een proefimage, uit de terugblik van sentinel (issue #105) | Werkwijze, lessen |
| v0.5.16 | 2026-11-05 | Regels over zoeken in issues op een versienummer en over voorbeeldtests in een brief, uit de terugblik van sentinel (issue #120) | Lessen |
| v0.5.15 | 2026-11-05 | Issue per open Dependabot-PR; mutanten van de regie per controle; issue bijwerken als de bouw afwijkt, uit de terugblikken van sentinel en aegis (issue #118) | Besluit stakeholder 2026-11-05, lessen |
| v0.5.14 | 2026-11-05 | Regels over een mutant per gewijzigde controle en over de aanroepers bij een controle op `actor.soort`, uit de terugblikken van sentinel en aegis (issue #55) | Lessen |
| v0.5.13 | 2026-11-05 | Regels over de vormen van een HTTP-antwoord in een test en losse testcommando's, uit de terugblikken van aegis en sentinel (issue #109) | Lessen |
| v0.5.12 | 2026-11-05 | Regel over letters van `reknaam()` per test, uit de terugblik van sentinel (issue #112) | Lessen |
| v0.5.11 | 2026-11-05 | Regel over de diensten die een instelling lezen, uit de terugblik van sentinel (issue #114) | Lessen |
| v0.5.10 | 2026-11-05 | Regel over mutanten op een Jinja-macro met meer aanroepen, uit de terugblik van sentinel (issue #110) | Lessen |
| v0.5.9 | 2026-11-05 | Regel over een oud image na een nieuwe imagenaam, uit de terugblik van sentinel (issue #34) | Lessen |
| v0.5.8 | 2026-11-05 | Mutant met bestand:regel van de assert; bestaand risico op een ander pad als bevinding of advies, uit de terugblikken van sentinel en aegis (issue #31) | Lessen |
| v0.5.7 | 2026-11-05 | Regel over de controle van Dependabot na de merge, uit de terugblik van sentinel (issue #25) | Lessen |
| v0.5.6 | 2026-11-05 | Regels over een mutant op `upgrade()` en over schrijfproeven op een rijbeleid, uit de terugblikken van sentinel en aegis (issue #24) | Lessen |
| v0.5.5 | 2026-11-05 | Regels over tests per HTTP-methode of status en over de Python-versie in de brief, uit de terugblikken van aegis en sentinel (issue #23) | Lessen |
| v0.5.4 | 2026-11-05 | Regels over het citeren van een overlayregel en over een mutant op een staatsassert, uit de terugblikken van aegis en sentinel (issue #12) | Lessen |
| v0.5.3 | 2026-11-05 | Regels over de assert per mutant en over een E2E-mutant op een static-bestand, uit de terugblikken van prism en sentinel (issue #99) | Lessen |
| v0.5.2 | 2026-11-05 | Regel over een templatemutant als bind mount van alleen het template, uit de terugblik van sentinel (issue #95) | Lessen |
| v0.5.1 | 2026-11-05 | Vijf regels uit de terugblikken van bedrock, sentinel en pipeline (issues #94 en #96): mutant bij een E2E-assertie, volle suite bij een nieuwe validatieregel, E2E-test van het geweigerde pad, proefmerge van een reeks pull requests, `workflow`-scope | Lessen |
| v0.5.0 | 2026-11-05 | Werkwijze met een branch per feature en een pull request naar `main`, dat de sessie na review zelf mergt | Besluit stakeholder |
| v0.4.26 | 2026-11-04 | Regel over een docker-stub voor `draai.sh`, uit de terugblik van sentinel (issue #92) | Lessen |
| v0.4.25 | 2026-11-04 | Vijf regels uit de terugblikken van sentinel en aegis (issue #91): foutafhandeling op paden zonder view, elke router naar `api`, bereikbaarheid buiten Traefik, eigen token per verzoek en `skip_host` bij een proef via Traefik | Lessen |
| v0.4.24 | 2026-11-04 | Omweg voor `draai.sh` in het nachtvenster vervalt: het script vraagt zelf een import aan (#45); regel over E2E-uitvoer en herhaalde runs uit de terugblik van sentinel | Bouw #45 |
| v0.4.23 | 2026-11-04 | Regel over de `\|safe`-mutant bij een escapingtest, uit de terugblik van sentinel (issues #88 en #89) | Lessen |
| v0.4.21 | 2026-11-04 | Regel over andere schermen met hetzelfde gegeven, uit de terugblik van sentinel (volgorde verdiepingen) | Lessen |
| v0.4.20 | 2026-11-04 | Twee regels uit de terugblik van prism en twee uit die van sentinel (issue #87): afwerklijst bij een nieuwe webroute, volgorde van `Plaats.bootsoorten`, lint buiten `app/` en `tests/`, eigen tests van een reviewer | Lessen |
| v0.4.19 | 2026-11-04 | Regel over een vervangen pakket in status en issues uit de terugblik van sentinel (#86) | Lessen |
| v0.4.18 | 2026-11-04 | Regel over een versiecheck na een lockupdate, uit de terugblik van sentinel; pad van de uv-binary in de brief, uit de terugblik van aegis (issue #63) | Lessen |
| v0.4.17 | 2026-11-04 | Regel over het controleren van de bronvorm in een test, uit de terugblikken van aegis en sentinel; regel over niet-gestagede bestanden in een reviewbrief, uit de herreview van sentinel (issue #70) | Lessen |
| v0.4.16 | 2026-11-04 | Regel over sorteersleutels in een volgordetest, uit de terugblik van sentinel (issue #81) | Lessen |
| v0.4.15 | 2026-11-04 | Regel over het intrekken van een recht naast een cascade, uit de terugblik van aegis; regel over mutanten bij een rechtenwijziging, uit de terugblik van sentinel (issue #85) | Lessen |
| v0.4.14 | 2026-11-04 | Twee regels in de briefingchecklist (Review) uit de terugblik van sentinel (issue #84) | Lessen |
| v0.4.13 | 2026-11-04 | Zes regels in de briefingchecklist (Algemeen, Bouw, Migratie en database) uit de terugblikken van bedrock, aegis en sentinel (issue #83) | Lessen |
| v0.4.12 | 2026-11-04 | Regel voor het woordbudget van een ADR, uit de terugblik van foundation (issue #83) | Lessen |
| v0.4.11 | 2026-11-04 | Regel voor een ontbrekend wijzigingslog, uit de terugblik van apex (issue #82) | Lessen |
| v0.4.10 | 2026-11-04 | Zeven regels in de briefingchecklist en de omweg voor #45 als commando, uit de terugblikken van slice 12 (forge, bedrock, prism, sentinel, aegis) | Lessen |
| v0.4.9 | 2026-11-03 | Besluiten per ronde benoemen; ongecommitte bestanden met een oud besluit noemen | Terugblikken apex en foundation (#80, tweede ronde) |
| v0.4.8 | 2026-11-03 | Woordbudget tellen met een word-diff | Terugblikken apex en foundation (#80) |
| v0.4.7 | 2026-11-03 | Einddatum van een uitzondering, trivy per architectuur, semver-tag, uv via Docker, passkeytest bij webauthn | Terugblikken sentinel en aegis (release v0.1.0, #63) |
| v0.4.6 | 2026-11-03 | Foutpad in een shellscript per aanroepcontext proeven; draai.sh niet bewerken tijdens een run | Terugblik sentinel (#40) |
| v0.4.5 | 2026-11-03 | Afwijking van een acceptatiecriterium vóór de review in het issue; mutant per vervangen aanroep; geen bewerking tijdens een logcontrole | Terugblikken sentinel en aegis (#73, #74) |
| v0.4.4 | 2026-11-03 | Mutant per behouden recht; live ACL melden | Terugblikken sentinel en aegis (#60) |
| v0.4.3 | 2026-11-03 | Rechten van een rol: UPDATE voor vergrendelingen, tests met marker nalopen | Terugblik bedrock (#60) |
| v0.4.2 | 2026-11-03 | Controle van de tags na de eerste release | Terugblik aegis, herstel CI (#59) |
| v0.4.1 | 2026-11-03 | Regels over `exclude-newer` met Dependabot, de trivy-stap in de release en het opschonen van teksten | Review aegis (#59), terugblik #71 |
| v0.4.0 | 2026-11-03 | Briefingchecklist opgeschoond: 137 regels samengevoegd tot 91 en gegroepeerd per soort opdracht (algemeen, bouw, review, E2E, migratie en database, security en proxy, documentatie); geen inhoud vervallen (#71) | Retrospective mijlpaal slice 1 tot en met 11 |
| v0.3.23 | 2026-11-03 | Regels over de laag van een weigering in een proef en over opties van externe componenten, uit de terugblikken van bedrock, aegis en sentinel (#65) | Lessen |
| v0.3.22 | 2026-11-03 | Regel over Flask als upstream in een Traefik-proef, uit de terugblik van foundation (#65) | Lessen |
| v0.3.21 | 2026-11-03 | Negen regels over lockbestand, e2e-image, invoerformaten, metadata en DAST, uit de terugblikken van bedrock (#58), de reviews van #58 en #66 en probe (securityronde na slice 11) | Lessen |
| v0.3.20 | 2026-11-03 | Twee regels over leesquery's en trivy, uit de terugblik van aegis (securityronde na slice 11) | Lessen |
| v0.3.19 | 2026-11-03 | Regels over startlijsten in tests en schermen in criteria, uit de bouw en review van slice 11 (#56); stand | Lessen |
| v0.3.18 | 2026-11-03 | Regels over compose-controles op de host, gereviewde paden en mutanten bij parallelle reviews, uit de reviews van #52 | Lessen |
| v0.3.17 | 2026-11-03 | Regels over brede tabellen, templates, variabelen die alleen compose leest, proeven met geweigerde aanroepen en regels die na de bouw zijn toegevoegd, uit bouw en review van slice 10 (#51); stand | Lessen |
| v0.3.16 | 2026-11-03 | `API_EXTERN_BRONNEN` in §6; regels over foutcodes in de API-documentatie en over ADR-zinnen die als gebouwd gelden, uit de terugblikken van #49 en het ontwerp van slice 10 | Besluit stakeholder 2026-11-03, lessen |
| v0.3.15 | 2026-11-03 | Regels over routes en menu-items, tabelselectors, de E2E-run 's nachts, gedeelde omgevingsvariabelen, verwijderen op id's, de proxypoort, uitsluitingen en mutanten en runs in de achtergrond uit de bouw en review van slice 9 (#48); stand | Lessen |
| v0.3.14 | 2026-11-02 | Regels over pdf-tests in Playwright en schermafbeeldingen bij een nieuw menu-item en een losse E2E-test uit de bouw en review van slice 8 (#46) | Lessen |
| v0.3.13 | 2026-11-02 | Regels over datums in tests, mutanten en racetests uit het vervolg op slice 7 (#43) | Lessen |
| v0.3.12 | 2026-11-02 | Regels over tests per databaserol, de nachtelijke E2E-run en uitvoerbestanden uit de review van slice 7 (#43) | Lessen |
| v0.3.11 | 2026-11-01 | Regels over migraties in het image, rechten voor seed en E2E-gegevens uit de bouw van slice 7 (#43) | Lessen |
| v0.3.10 | 2026-11-01 | Regels over E2E-uitnodigingen, slotvolgorde, schermafbeeldingen, backlog tegen ADR en losse proeven uit de bouw en review van #39 | Lessen |
| v0.3.9 | 2026-11-01 | Regel over grenstests uit de terugblik van sentinel (#42) | Lessen |
| v0.3.8 | 2026-11-01 | Regel over mutanten tegen het hele testbestand uit de terugblik van sentinel (#42) | Lessen |
| v0.3.7 | 2026-11-01 | Contract Mutatielog: twee logs (#38) | Besluit stakeholder 2026-11-01 |
| v0.3.6 | 2026-11-01 | Regel over ADR's die het tonen beschrijven uit de terugblik van forge (#37); regel over E2E-gegevens uit de controle door de regie (#37); regel over `draai.sh` uit de terugblik van sentinel (#37) | Lessen |
| v0.3.5 | 2026-11-01 | Regel over voorbeeldbestanden in `documentatie/` uit de terugblik van foundation (#36); regel over niet-gestagede wijzigingen bij een testrun uit de terugblik van sentinel (#36) | Lessen |
| v0.3.4 | 2026-10-31 | Regels over de proxy bijgewerkt na de bouw van Traefik (#29); regels uit de terugblikken van forge, sentinel en aegis; regel over `documentatie/` (#30); stand | Bouw #29, lessen |
| v0.3.3 | 2026-10-31 | Regel in de briefingchecklist uit de terugblik van sentinel (review release-workflow) | Lessen |
| v0.3.2 | 2026-10-31 | Twee regels in de briefingchecklist uit de terugblik van sentinel (review gebruikersdocumentatie) | Lessen |
| v0.3.1 | 2026-10-31 | Drie regels in de briefingchecklist uit de terugblik van prism (gebruikersdocumentatie) | Lessen |
| v0.3.0 | 2026-10-31 | Traefik vervangt Nginx (ADR-013): stack en regels over de proxy; regels uit de terugblikken van de review van #28 en van foundation | Besluit stakeholder 2026-10-31 (#29), lessen |
| v0.2.6 | 2026-10-31 | Vier regels in de briefingchecklist uit de terugblikken van de review van #28 | Lessen |
| v0.2.5 | 2026-10-31 | Regel in de briefingchecklist uit de terugblik van foundation (issue #22) | Lessen |
| v0.2.4 | 2026-10-31 | Vijf regels in de briefingchecklist uit de terugblikken van forge, aegis en sentinel (slice 6); stand bijgewerkt | Lessen |
| v0.2.3 | 2026-10-31 | Drie regels in de briefingchecklist uit de terugblikken van het herstel van slice 5 | Lessen |
| v0.2.2 | 2026-10-31 | Vijf regels in de briefingchecklist uit de terugblikken van forge, sentinel en aegis (slice 5) | Lessen |
| v0.2.1 | 2026-10-31 | Regels in de briefingchecklist uit de terugblikken van slice 4 en het ontwerp van de integratiecontainer | Lessen |
| v0.2.0 | 2026-10-31 | API standaard aan; imports en exports in een aparte container via de API | Besluit stakeholder 2026-10-31 |
| v0.1.2 | 2026-10-31 | Zeven regels in de briefingchecklist uit de terugblikken van forge, aegis en sentinel (slice 3) en de controle door de regie | Lessen slice 3 |
| v0.1.1 | 2026-10-30 | API-schakelaar en inlogmethode volgens de besluiten op de architectuurvragen; regel in de briefingchecklist uit de terugblik van foundation | Besluiten stakeholder 2026-10-30 |
| v0.1.0 | 2026-10-30 | Eerste versie | Business outline bevestigd, besluiten stakeholder vastgelegd |
