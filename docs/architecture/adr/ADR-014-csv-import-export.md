# ADR-014 CSV-import en -export van rekindeling en bezetting

**Status:** Voorgesteld
**Datum:** 2026-11-06
**Versie:** v0.2.13
**Stories:** issue #157 (rekindeling), issue #158 (bezetting), issue #202 (bootsoort kiezen); backlog BLB-045 (rekindeling) en BLB-048 (bezetting)

## Context

Beheerders willen indeling en bezetting via CSV overzetten en bewaren (besluiten stakeholder 2026-11-06). De bezetting bevat namen en lidnummers: externe invoer met persoonsgegevens (overlay §8). Overlay §6 legt imports en exports bij de integratiecontainer (ADR-012). Dat kader gaat over koppelingen met andere systemen. Een bestand dat een ingelogde beheerder uploadt of downloadt, hoort bij `web`, net als de Excel-export (open vraag 5).

## Besluit

### 1. Bestandsformaat

Het voorstel uit de issues blijft.

| Bestand | Kopregel |
|---------|----------|
| Rekindeling | `rek;omschrijving;verdieping;vak;bootsoorten;clubplaats`, één regel per plaats; `bootsoorten` gescheiden door `/` (leeg is geen bootsoort, alleen bij een nieuwe plaats of een plaats die al geen bootsoort heeft, zoals op het scherm), `clubplaats` is `ja` of `nee` |
| Bezetting | `plaats;boot;bootsoort;eigenaar;lidnummer`, één regel per bezette plaats; `lidnummer` optioneel; een clubboot heeft in `eigenaar` het woord `clubboot` (zonder verschil in hoofdletters) en een leeg lidnummer; beide leeg is een onbekende eigenaar |

| Onderwerp | Regel |
|-----------|-------|
| Scheidingsteken | Puntkomma; een kopregel zonder puntkomma geeft "verkeerd scheidingsteken" |
| Codering | Export UTF-8 met BOM. Import leest UTF-8 met of zonder BOM, anders "sla op als CSV UTF-8". Geen gok naar Windows-1252 |
| Commentaar | Voor de kopregel een regel waarvan de eerste cel na inlezen met `#` begint. Na de kopregel telt alleen de sleutelkolom (`rek` bij de rekindeling, `plaats` bij de bezetting), waar die ook staat; een omschrijving of bootnaam met `#` vooraan is dus gegevens (#492). Dat werkt ook als Excel de cel tussen aanhalingstekens zet. De lege export heeft uitleg, toegestane bootsoorten, een voorbeeldregel als commentaar en de kopregel |
| Kolommen | Precies die van de kopregel, volgorde vrij |
| Grenzen | Hooguit 256 kB (de route leest niet verder) en 2000 regels. Alleen `.csv`, gecontroleerd op inhoud. Veldlengtes als in het model. Een stuurteken, bidi-teken (opmaakteken) of regeleinde, ook U+2028 en U+2029, in een veld is een fout; reknaam, omschrijving, bootsoort en bootnaam weigeren stuurtekens ook op het scherm, zodat een rondgang altijd slaagt |
| Formules | Een exportcel die begint met `=`, `+`, `-`, `@`, tab of CR krijgt een `'` ervoor; de import haalt precies die `'` weg, zodat een rondgang niets verandert |

Omdat `/` de bootsoorten scheidt, weigert `_soortnaam` voortaan een `/`; een bestaande soort met `/` moet eerst hernoemd worden voor de export. Een reknaam die met `#` begint, is commentaar en dus een fout.

### 2. Rekindeling (#157)

**Alles of niets.** De import valideert het hele bestand en verzamelt per regel de reden van elke fout, in twee rondes: eerst de opbouw van elke regel, daarna de controles die de database vragen (bootsoort, gat, bezette plaats), hooguit 50 meldingen. Bij één fout verandert er niets en toont het scherm de lijst. Anders volgt alles in één transactie met één commit. Een lege export verandert niets.

**Herkennen.** Een rek aan zijn naam zonder verschil in hoofdletters (ADR-003), een plaats aan rek, verdieping en vak. Een andere naam is een nieuw rek; hernoemen kan alleen in het scherm. De omschrijving is binnen één rek gelijk. Plaatsen buiten het bestand blijven (besluit stakeholder).

**Standaardbootsoort per verdieping.** Die gaat niet mee in de CSV (besluit stakeholder 2026-11-14, issue #164). De kolom `bootsoorten` heeft alleen de soorten per plaats. Een rek dat de import aanmaakt, heeft dus geen standaard per verdieping. Een vak dat een beheerder later in het raster aanzet, krijgt daar geen bootsoort; de beheerder kiest die per plaats. De standaard is alleen te kiezen bij Nieuw rek (besluit stakeholder 2026-11-15).

**Hergebruik.** `rek_aanmaken`, `rek_wijzigen` en `plaats_wijzigen` krijgen een kern zonder commit en rollback; de publieke functies roepen die aan en houden hun gedrag. De import gebruikt de kernen, `_plaatsen_erbij`, `_naam`, `_omschrijving`, `_vakken` (geen gat na samenvoegen van bestaande en nieuwe vakken) en de controles uit `plaats_wijzigen` (een bezette plaats blijft geschikt voor haar boot en houdt haar clubplaats), die naar één gedeelde functie gaan.

**Vergrendelen en loggen.** Eerst de bestaande rekken (`FOR UPDATE`, oplopend op id), dan hun plaatsen, dan bootsoorten met `KEY SHARE`, zoals `indeling_instellen`. De bestaande logregels blijven, plus `indeling.geimporteerd` met alleen aantallen in het technische log.

### 3. Bezetting (#158)

**Lopende import.** Na de upload staat de import in tabel `bezettingsimport`, niet in de cookie: ingelezen regels en keuzes als JSON, niet het ruwe bestand. Hooguit één voor de hele installatie (stakeholder 2026-11-06, open vraag 3), afgedwongen in de database met een unieke kolom `enige` die altijd waar is: elke beheerder ziet de lopende import en kan koppelen, bevestigen of annuleren, dus de routes dragen geen id. De tabel bewaart wie uploadde (`beheerder_id`) en toont dat in het overzicht. Een nieuwe upload terwijl er een loopt, wordt geweigerd met een melding dat eerst de lopende import bevestigd of geannuleerd moet worden. Bevestigen vergrendelt de rij, zodat twee beheerders niet tegelijk bevestigen. Verlooptijd 2 uur. `web` verwijdert verlopen rijen bij elke upload en elk koppelscherm, de dagelijkse opschoning (ADR-006) ook.

**Koppelen.** Volgorde: lidnummer, onthouden koppeling, exacte naam (zonder spaties aan begin en eind). Een onbekend lidnummer valt door naar de volgende stap. Staat in `eigenaar` het woord `clubboot` (zonder verschil in hoofdletters) en hoort het lidnummer bij een bekend lid, dan koppelt de regel op dat lidnummer, zodat een lid met de naam clubboot door export en import komt. Zonder bekend lidnummer is de boot een clubboot; met een onbekend lidnummer erbij is dat een fout. Eigenaar en lidnummer leeg is een onbekende eigenaar (geen clubboot, issue #204): de boot past op een gewone plaats en staat daarna op Boten zonder eigenaar. Export en sjabloon schrijven `clubboot`. Een lid met de naam clubboot is alleen op lidnummer te importeren; de export schrijft dat nummer erbij. Een boot wordt bij de naam gezocht op naam, lid en toestand: een clubboot en een boot met een onbekende eigenaar zijn twee boten. Zonder precies één treffer komt de regel in het koppelscherm: lid (uit `leden.actieve_leden()`) of clubboot, en altijd het vakje Regel overslaan.

**Bootsoort kiezen (issue #202).** Een regel waarvan de bootsoort niet bestaat (zonder verschil in hoofdletters; de naam is uniek op `lower(naam)` sinds #522), geeft de uitkomst `fout` ("De bootsoort … bestaat niet, kies hem in de lijst."; #540). In het koppelscherm kiest de beheerder dan een soort uit de lijst `soort-N`, die alleen de soorten van `Plaats.bootsoorten` van die regel toont, en daarnaast het vakje Regel overslaan. Is de plaats leeg of onbekend, dan staat er alleen dat vakje. De beoordeling stopt niet meer bij de soort: de eigenaar wordt ook beoordeeld, zodat een regel met twee problemen twee lijsten krijgt (`soort-N` en `keuze-N`, in een `fieldset`) en één probleem één lijst. Na de keuze loopt de regel door dezelfde controles als elke regel (bestaande boot, "Boot … bestaat al als een …", `controleer_past`). De soort geldt alleen voor de lopende import en wordt niet onthouden (stakeholder 2026-11-10); er is geen nieuwe tabel. Een soort-id is externe invoer: `koppelen` accepteert alleen een soort van de plaats van die regel en weigert anders alle keuzes ("De keuzes kloppen niet meer"); verdwijnt de soort of past hij niet meer op de plaats voordat de beheerder bevestigt, dan is de regel een `fout` en blijft bevestigen geblokkeerd. Vorm van `bezettingsimport.keuzes` (JSONB, plat, geen migratie): `{"<regel>": "club" | <lid-id>, "soort-<regel>": <soort-id>, "overslaan-<regel>": "1"}`. De waarde `overslaan` als eigenaar- of soortkeuze bestaat niet meer: die was de opslag van vóór #295 en een import verloopt na 2 uur. Staat het vakje Regel overslaan aan, dan is de regel overgeslagen (issue #295).

**Onthouden.** Tabel `naamkoppeling`: `naam` (uniek), `lid_id` (FK, `ON DELETE CASCADE`) of `clubboot`, `gebruikt_op`; een check eist precies één van beide. Overslaan wordt niet onthouden. De opschoning verwijdert koppelingen die 5 jaar niet zijn gebruikt (open vraag 4). Beheerders zien de lijst en verwijderen per koppeling.

**Boot herkennen.** Zelfde naam zonder verschil in hoofdletters en zelfde eigenaar. Geen treffer is een nieuwe boot, meer dan één een fout. Een afwijkende bootsoort is een fout; de import wijzigt geen boot.

**Overzicht vóór bevestigen.** Elke regel krijgt één uitkomst:

| Uitkomst | Betekenis |
|----------|-----------|
| ongewijzigd | Boot ligt al hier |
| toewijzen | Plaats is vrij |
| overschrijven | Huidige boot gaat van de plaats en blijft bestaan (besluit 2) |
| verplaatsen | Boot ligt elders en komt hierheen (open vraag 2) |
| nieuwe boot | Aanmaken en toewijzen (besluit 1) |
| overgeslagen | Keuze van de beheerder |
| te koppelen | Nog geen lid gekozen |
| fout | Onbekende plaats of bootsoort (ook een gekozen soort die verdwenen is of niet past), melding van `controleer_past`, oud-lid, plaats of boot dubbel in het bestand, boot niet eenduidig |

Bevestigen kan pas zonder `te koppelen` en `fout`; zo'n regel slaat de beheerder over.

**Bevestigen, alles of niets.** Eén transactie:

1. De eigenaren van de regels vergrendelen met `FOR KEY SHARE`, oplopend op id, zoals `erop_zetten` (#44). Ook de eigenaar van een ongewijzigde regel, want een gekozen naamkoppeling neemt via de FK een slot op het lid. De ledenimport neemt alleen de leden (`FOR UPDATE`, oplopend op id), dus wacht bevestigen op haar en ziet het een lid dat tegelijk oud-lid wordt (#495). Dit gebeurt vóór stap 2, omdat de FK van een nieuwe boot anders al eerder, in de volgorde van het bestand, een slot op het lid neemt (#503). Vóór de boten en plaatsen kan: `erop_zetten` en `boot_wijzigen` nemen op een lid alleen `FOR KEY SHARE`, en dat botst niet. De ledenimport neemt `FOR UPDATE` in dezelfde volgorde, en de opschoning verwijdert alleen leden die bevestigen niet vergrendelt (een oud-lid zonder boot op een plaats).
2. Nieuwe boten aanmaken (kern van `boot_aanmaken`).
3. Vergrendelen zoals `toewijzen`: alle betrokken boten (uit het bestand en huidige bewoners) oplopend op id, daarna alle betrokken plaatsen (doel en herkomst) oplopend op id. Zo lopen twee imports niet op elkaar vast.
4. Elke regel opnieuw controleren.
5. Alle vrijgaven (kern van `vrijgeven`), daarna alle toewijzingen (kern van `toewijzen`, met `wachtlijst.na_toewijzen`).
6. Koppelingen onthouden, lopende import verwijderen, logregel, commit.

Faalt een controle, dan volgt een rollback en een nieuw overzicht.

**Oud-lid.** Ligt de boot van een oud-lid al op de plaats, dan is de regel `ongewijzigd`. Een nieuwe toewijzing of boot voor een oud-lid is een fout, ook binnen de bewaartermijn van 5 jaar (open vraag 1; besluit stakeholder 2026-11-16, issue #298, besluit 1). In het scherm Boten mag dat sinds #298 wel; de import houdt daarom haar eigen controle in de beoordeling van de regel (`_beoordeel_regel`) en leunt niet op `toewijzen` of het aanmaken van een boot. Bevestigen beoordeelt elke regel opnieuw na het vergrendelen, dus een lid dat tussendoor oud-lid wordt, geeft een fout en de import gebeurt niet. Het koppelscherm toont geen oud-leden (besluit stakeholder 2026-11-17, vraag 29 van de backlog). Wel herkent de import een oud-lid op lidnummer, onthouden koppeling of exacte naam; sinds #298 staan er meer oud-leden in de applicatie, dus een naam in het bestand wijst vaker naar een oud-lid. Die regel is dan een fout in plaats van te koppelen; heet een lid hetzelfde als een oud-lid, dan is er geen precies één treffer en komt de regel in het koppelscherm.

**Loggen.** De bootmutaties krijgen de bestaande regels van de hergebruikte kernen. Het technische log krijgt `bezetting.geimporteerd` met alleen aantallen (regels, nieuw, toegewezen, overschreven, verplaatst, ongewijzigd, overgeslagen, koppelingen) en `naamkoppeling.verwijderd` met `lid:<id>` of `clubboot`. Geen naam of veld uit het bestand komt in het technische log of in stdout, hooguit regelnummer en foutcode. Een onverwachte databasefout bij het uploaden wordt zonder de databasemelding opnieuw opgeworpen, want die kan de rij met de regels noemen; de melding van een Regelfout uit de kern bij het aanmaken van een nieuwe boot wordt de algemene melding (issue #167). Beide acties komen in `TECHNISCH`.

### 4. Rechten en migratie

Migratie `0016` (na `0015` van de open branch; anders volgt het nummer de head) maakt beide tabellen.

| Rol | `bezettingsimport` en `naamkoppeling` |
|-----|---------------------------------------|
| `botenloods_web` | SELECT, INSERT, UPDATE, DELETE, gebruik van de reeks |
| `botenloods_taken` | SELECT, DELETE |
| `botenloods_api` | geen |

`web` krijgt voor de import geen extra recht op `lid`: de import leest leden en wijzigt ze niet. Wel geeft migratie `0024` (issue #44) `botenloods_web` en `botenloods_taken` `UPDATE (id)` op `lid`: PostgreSQL vraagt dat voor het rij-slot `FOR KEY SHARE` waarmee `wachtlijst.erop_zetten` en `bezetting_csv.bevestigen` (#495, alleen `web`) het lid van de eigenaar vergrendelt, zodat de ledenimport (`FOR UPDATE` op alle leden, via `botenloods_api`) en het op de lijst zetten elkaar niet kruisen. Het kolomrecht op `id` laat geen andere kolom van `lid` schrijven; `botenloods_taken` heeft het omdat `flask seed` `erop_zetten` aanroept. De downgrade verwijdert beide tabellen met hun rechten. De migratietest doet upgrade, downgrade, upgrade. Een test bewijst dat de cascade werkt als de opschoning als `botenloods_taken` een lid verwijdert (zekerheid: Probable).

### 5. Webroutes

| Route | Methode | Doel | Vereist |
|-------|---------|------|---------|
| `/rekindeling.csv` | GET | Export, `?leeg=1` voor het sjabloon | inlog |
| `/rekindeling/import` | POST | Upload en uitvoeren | recente inlog |
| `/bezetting.csv` | GET | Export, `?leeg=1` voor het sjabloon | inlog |
| `/bezetting/import` | POST | Upload | recente inlog |
| `/bezetting/import` | GET | Koppelscherm en overzicht | inlog |
| `/bezetting/import/koppelen` | POST | Keuzes opslaan | inlog |
| `/bezetting/import/bevestigen` | POST | Uitvoeren | recente inlog |
| `/bezetting/import/annuleren` | POST | Lopende import weg | inlog |
| `/bezetting/koppelingen` | GET | Onthouden koppelingen | inlog |
| `/bezetting/koppelingen/<id>/verwijderen` | POST | Koppeling weg | inlog |

Elke POST heeft CSRF (ADR-011). Na opnieuw inloggen blijft de lopende import staan. Knoppen op `/indeling`; schermen volgens het Dajaks-ontwerp (#150) en de afwerklijst van overlay §4.

## Alternatieven

| Optie | Waarom niet |
|-------|-------------|
| Lopende import in de sessiecookie | Persoonsgegevens in de browser, weg na opnieuw inloggen |
| Bezetting per regel uitvoeren | Een half verwerkt bestand is lastig te herstellen; per regel kiest de beheerder al in het koppelscherm |
| Import via integratiecontainer en API | De API zou schrijvende routes voor boten en plaatsen krijgen |

## Gevolgen

- De opschoning verwijdert ook verlopen imports en ongebruikte koppelingen en telt die in `taakrun`.
- Regressie: toewijzen, vrijgeven, wachtlijst, rekoverzicht, kaartjes, Excel-export, openbare pagina.

## Open vragen voor de stakeholder

De standaard geldt tot een besluit.

| # | Vraag | Blokkerend | Standaard |
|---|-------|------------|-----------|
| 1 | Mag een oud-lid via de import een plaats of nieuwe boot krijgen? | Besloten | Nee, ook binnen de bewaartermijn (stakeholder 2026-11-06, bevestigd 2026-11-16 in issue #298, besluit 1); het koppelscherm toont geen oud-leden (stakeholder 2026-11-17) |
| 2 | Boot uit het bestand die elders ligt: verplaatsen of fout? | Besloten | Verplaatsen, zichtbaar in het overzicht (stakeholder 2026-11-06) |
| 3 | Ziet elke beheerder een lopende import, of alleen de uploader? | Besloten | Elke beheerder; één lopende import voor de installatie (stakeholder 2026-11-06) |
| 4 | Bewaartermijn van onthouden koppelingen | Besloten | Weg met het lid, en 5 jaar na laatste gebruik (stakeholder 2026-11-06) |
| 5 | Betreft "imports en exports in de integratiecontainer" alleen koppelingen met andere systemen? | Besloten | Ja (regie 2026-11-06, volgt de standaard); overlay §6 verduidelijkt |

## Wijzigingslog

| Versie | Datum | Wijziging | Reden |
|--------|-------|-----------|-------|
| v0.2.13 | 2026-12-02 | Ook bidi- en andere opmaaktekens en U+2028 en U+2029 zijn een fout in een veld en worden op het scherm geweigerd, net als stuurtekens | Issue #512 |
| v0.2.12 | 2026-12-01 | §3: de oude waarde `overslaan` als eigenaar- of soortkeuze is vervallen en de beschrijving van de keuzes volgt het vakje Regel overslaan (`overslaan-<regel>`); de code leest de oude waarde niet meer | Issue #493, #295 is uitgerold |
| v0.2.11 | 2026-12-01 | Commentaar na de kopregel alleen in de sleutelkolom; bevestigen vergrendelt de eigenaren van de regels met `FOR KEY SHARE`, na boten en plaatsen | Besluit stakeholder 2026-12-01, issues #492 en #495 |
| v0.2.10 | 2026-12-01 | Migratie 0024: `UPDATE (id)` op `lid` voor `botenloods_web` en `botenloods_taken`, voor het slot op het lid bij het op de wachtlijst zetten | Besluit stakeholder 2026-12-01, issue #44 |
| v0.2.9 | 2026-11-17 | Oud-lid: de import weigert ook binnen de bewaartermijn, met een eigen controle, nu het scherm Boten een oud-lid toestaat; het koppelscherm toont geen oud-leden | Besluiten stakeholder 2026-11-16 en 2026-11-17, issue #298 |
| v0.2.8 | 2026-11-15 | De standaardbootsoort per verdieping gaat niet mee in de CSV van de rekindeling; een rek uit een import heeft geen standaard | Issue #164, besluit stakeholder 2026-11-14, herzien 2026-11-15 |
| v0.2.7 | 2026-11-14 | Na Regel overslaan houdt de soortlijst de soorten van de plaats; een onverwachte databasefout bij het uploaden lekt geen bestandsinhoud; het aanmaken van een nieuwe boot valt onder de algemene melding | Issues #218 en #167 |
| v0.2.6 | 2026-11-14 | Verwijzing naar de backlogstories BLB-045 en BLB-048 | Issue #216 |
| v0.2.5 | 2026-11-12 | Het woord `clubboot` met een bekend lidnummer koppelt op dat lidnummer; met een onbekend lidnummer blijft het een fout | Issue #214, besluit regie 2026-11-12 |
| v0.2.4 | 2026-11-10 | De beheerder kiest bij een onbekende bootsoort de soort van de plaats in het koppelscherm; de eigenaar wordt ook beoordeeld bij een onbekende soort; `keuzes` krijgt `soort-<regel>` | Issue #202, besluiten stakeholder 2026-11-10 |
| v0.2.3 | 2026-11-10 | Het woord `clubboot` in `eigenaar` is een clubboot; leeg is een onbekende eigenaar in plaats van een clubboot | Issue #204, besluit stakeholder 2026-11-10 |
| v0.2.2 | 2026-11-07 | Kolom `enige` voor één lopende import; onbekend lidnummer valt door; aantallen in `bezetting.geimporteerd`; stuurtekens ook geweigerd in de bootnaam | Bouw #158 |
| v0.2.1 | 2026-11-06 | Fouten in twee rondes; lege cel `bootsoorten`; stuurtekens ook op het scherm geweigerd | Bouw en review #157 |
| v0.2.0 | 2026-11-06 | Open vragen besloten; één lopende bezettingsimport voor de installatie, zichtbaar voor elke beheerder | Besluiten stakeholder |
| v0.1.0 | 2026-11-06 | Eerste versie | Issues #157 en #158 |
