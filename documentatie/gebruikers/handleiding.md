# Handleiding voor de botenloods

Met botenloodsbeheer houd je bij welke boot op welke plaats in de loods ligt en van wie die is. Deze handleiding beschrijft per taak wat je kunt doen en hoe. Ze geldt voor een loods van 11 rekken, 229 plaatsen, ongeveer 210 leden en 180 boten, met gebruikers in twee rollen: de beheerder ziet en wijzigt alles, de kijker ziet de loods en wijzigt niets. Beheerders hebben onderling dezelfde rechten. Er is geen aparte systeembeheerder in de applicatie. De handleiding gaat uit van een beheerder; wat een kijker anders ziet, staat onder [Kijkers](#kijkers).

Alle schermen werken in een gewone browser, ook op een telefoon. Schermen over boten en plaatsen tonen onderaan de bootmutaties die erbij horen. Op een telefoon zit het menu achter de knop **Menu** in de kopbalk; op een groter scherm staat de rij koppen in de kopbalk. Het menu heeft voor een beheerder vijf koppen: Loods, Boten, Leden, Beheer en Account. Kies een kop om de lijst met schermen te openen en kies een scherm. Open je een andere kop, dan sluit de vorige. Een klik buiten het menu of de toets Escape sluit de open kop. De kop en het scherm waar je bent, zijn gemarkeerd; op een telefoon staat die kop open. De voorbeelden en afbeeldingen gebruiken verzonnen gegevens.

![De kopbalk met het zoekveld en het menu met vijf koppen; de kop Boten is open en toont de vijf schermen eronder.](afbeeldingen/menu.png)

## Inloggen

Je logt in met een passkey (telefoon, vingerafdruk of beveiligingssleutel) of met een wachtwoord plus een code uit een authenticator-app. Een passkey is het eenvoudigst en niet te phishen, daarom staat hij bovenaan.

1. Open `/inloggen`.
2. Kies **Inloggen met passkey** en volg de vraag van je apparaat. Of klap **Met wachtwoord en code** uit, vul je gebruikersnaam en wachtwoord in en kies **Verder**.
3. Bij een wachtwoord vraagt de applicatie daarna de code van zes cijfers uit je authenticator-app.

Na het inloggen sta je op het rekoverzicht, tenzij je via een link, een bladwijzer of een verlopen sessie op een andere pagina kwam: dan kom je daar terug (na een formulier op de pagina van dat formulier, zonder de ingevulde gegevens). Een mislukte poging met je wachtwoord laat het blok **Met wachtwoord en code** open staan, zodat je het direct opnieuw kunt proberen.

![Het inlogscherm met een knop voor de passkey en een dicht blok voor gebruikersnaam en wachtwoord.](afbeeldingen/inloggen.png)

![Het scherm waar je de code van zes cijfers uit je authenticator-app invult.](afbeeldingen/code.png)

Na vijf mislukte pogingen kun je 15 minuten niet met je wachtwoord inloggen. Met een passkey lukt het wel. De applicatie zegt niet of de gebruikersnaam of het wachtwoord fout was. Een sessie duurt 12 uur. Met **Uitloggen** (Account > Uitloggen) sluit je hem eerder af.

Een paar handelingen vragen een inlog van hooguit 10 minuten oud: een gebruiker uitnodigen, zijn rol wijzigen, hem herstellen, blokkeren, deblokkeren of verwijderen, inlogmethodes wijzigen en de instellingen opslaan. Is je inlog ouder, dan vraagt de applicatie je opnieuw in te loggen.

## Gebruikers

Het scherm `/gebruikers` (Beheer > Gebruikers) toont alle accounts met hun rol, status en inlogmethodes. Een beheerder ziet en wijzigt alles; een kijker ziet de loods en wijzigt niets. De eerste beheerder maakt wie de installatie beheert (zie de beheerdocumentatie). Daarna nodigen jullie elkaar uit. De oude url `/beheerders` verwijst door naar `/gebruikers`.

![De pagina Gebruikers met het formulier om uit te nodigen en de lijst met accounts.](afbeeldingen/beheerders.png)

### Een gebruiker uitnodigen

1. Vul onder **Gebruiker uitnodigen** een gebruikersnaam in (2 tot 50 tekens: a-z, cijfers, punt, streepje en onderstreping), kies bij **Rol** Beheerder of Kijker (er is geen voorkeur; zonder keuze maakt de applicatie geen account) en kies **Uitnodigen**.
2. Geef de link die verschijnt aan de nieuwe gebruiker. De link werkt één keer en is 24 uur geldig. Hij staat alleen op dit scherm, als tekst en als QR-code. De nieuwe gebruiker kan de QR-code met de telefoon scannen in plaats van de link over te typen. Bij **Toegang herstellen** verschijnt dezelfde combinatie.
3. De nieuwe gebruiker opent de link en kiest een passkey, of klapt **Wachtwoord en authenticator-app** uit voor een wachtwoord van 12 tot 128 tekens met de QR-code of sleutel voor de authenticator-app en een eerste code. De link zelf staat in een kader; selecteer hem met één tik.

![Het scherm Gebruiker uitgenodigd met de uitnodigingslink, hier onherkenbaar gemaakt.](afbeeldingen/uitnodiging-link.png)

![Het scherm Account instellen met de passkey bovenaan en het uitgeklapte blok voor wachtwoord met authenticator-app.](afbeeldingen/uitnodiging.png)

### De rol van een gebruiker wijzigen

Achter elk account, ook het jouwe, staat één knop met de andere rol: **Maak kijker** of **Maak beheerder**. De wijziging geldt bij het volgende verzoek van die gebruiker, zonder dat hij opnieuw inlogt. Een kijker mag niets wijzigen, dus zijn persoonlijke tokens vervallen op het moment dat hij kijker wordt; terug naar beheerder brengt ze niet terug, hij maakt zo nodig nieuwe. Robottokens blijven werken. Er blijft altijd minstens één beheerder die kan inloggen: de laatste actieve beheerder kan geen kijker worden, ook niet als twee beheerders het tegelijk proberen. Een beheerder die zijn uitnodiging nog niet heeft gebruikt, telt daarbij niet mee. De applicatie meldt dan dat er geen beheerder overblijft die kan inloggen. Maak je jezelf kijker, dan kom je op het rekoverzicht met een melding en kun je dit scherm niet meer openen. De wijziging staat in het technische log als `beheerder.rol_gewijzigd`, met de oude en de nieuwe rol.

### Een gebruiker aan een lid koppelen

In de lijst met accounts staat onder elke gebruikersnaam het lid waaraan het account hangt, bijvoorbeeld "Lid: Anna de Vries (1001)", of "Lid: niet gekoppeld". Heet het lid oud-lid, dan staat daarachter de tag **oud-lid**. De koppeling is niet verplicht. Bij het uitnodigen kies je geen lid; dat doe je daarna.

![De pagina Lid koppelen met een zoekveld en een lijst met treffers.](afbeeldingen/lid-koppelen.png)

1. Kies in de lijst **Lid koppelen** (of **Lid wijzigen** als er al een lid is) bij het account. Je komt op de pagina van dat account.
2. Typ een deel van de naam of het lidnummer (minstens 2 tekens) en kies **Zoeken**.
3. Kies een lid uit de treffers en kies **Koppelen**. Kies je geen lid, dan blijft de koppeling zoals ze was en staat er een foutregel bij het zoekveld.
4. Met **Lid loskoppelen** (alleen bij een gekoppeld account) maak je de koppeling los. Je komt terug op Gebruikers met een melding.

Een lid mag aan meer dan één account gekoppeld zijn. Een kijker koppel je niet aan een oud-lid: voor een kijker staan oud-leden niet in de treffers, en de applicatie weigert ze ook als iemand het formulier nabootst. Een beheerder mag wel aan een oud-lid gekoppeld zijn. Maak je een account kijker dat aan een oud-lid hangt, dan weigert de applicatie dat, met de melding dat je eerst de koppeling losmaakt of het account beheerder laat. De wijziging staat in het technische log als `beheerder.lid_gewijzigd`, met het oude en het nieuwe lid.

De nachtelijke opschoning verwijdert een kijker zodra het gekoppelde lid oud-lid is (opzegdatum of datum uit de bron is vandaag of eerder), met een regel `beheerder.verwijderd` in het technische log. Een beheerder blijft staan; de [technische status](#de-technische-status) meldt hem. Wordt een lid na de bewaartermijn van 5 jaar opgeschoond, dan vervalt de koppeling en staat het account weer als niet gekoppeld.

### Een collega blokkeren, herstellen of verwijderen

Achter elk ander account staan naast de rolknop drie knoppen. Je eigen account kun je hier niet blokkeren, herstellen of verwijderen, zodat er altijd een actieve beheerder blijft; alleen de rol kun je wijzigen.

| Knop | Gevolg |
|---|---|
| Blokkeren | De gebruiker kan niet meer inloggen. **Deblokkeren** maakt dat ongedaan. |
| Toegang herstellen | Oude inlogmethodes en sessies vervallen. Je krijgt een nieuwe link van 24 uur voor de gebruiker, bijvoorbeeld na een verloren telefoon. |
| Verwijderen | Het account verdwijnt, met zijn persoonlijke tokens. Het log blijft. |

### Je eigen inlogmethodes

Op `/profiel` (Account > Profiel) staan je inlogmethodes met een knop **Intrekken** per methode. Daaronder voeg je een passkey toe (het blok heet **Passkey toevoegen**, en **Nog een passkey** als je er al een hebt) of, als je er nog geen hebt, een wachtwoord met authenticator-app. Intrekken beëindigt al je sessies. Je houdt altijd minstens één methode.

![Het profiel met de lijst van inlogmethodes en het blok om nog een passkey toe te voegen.](afbeeldingen/profiel.png)

## Rekken en plaatsen

De loods is ingedeeld in rekken. Een rek heeft een korte naam, een omschrijving en vakken op 1 tot en met 5 verdiepingen, met per verdieping 1 tot en met 12 vakken. Elk vak dat aan staat is een plaats. De aanduiding van een plaats volgt uit rek, verdieping en vak: `A/1/1` is rek A, verdieping 1, vak 1. Een verdieping heeft geen gaten: de vakken zijn altijd 1 tot en met n. Een verdieping met alleen vak 1 en 3 weigert de applicatie, met een melding die de verdieping en het ontbrekende vak noemt.

De pagina `/indeling` (Beheer > Indeling) toont elk rek met zijn omschrijving en plaatsen. Per plaats staan de aanduiding, de status (vrij, bezet of clubplaats), de boot, de eigenaar en de bootsoorten waarvoor de plaats geschikt is. Een clubplaats is alleen voor boten van de vereniging. Kies een aanduiding om de plaats te openen. Exporteren en importeren doe je op de pagina Import/export, die je opent met Beheer > Import/export.

![De pagina Indeling met het formulier voor een nieuw rek, met het raster van verdiepingen en vakken, en het eerste rek.](afbeeldingen/indeling.png)

- **Rek aanmaken:** vul bovenaan een naam in (1 tot 10 tekens, zonder `/`, uniek zonder verschil in hoofdletters) en eventueel een omschrijving (hooguit 60 tekens). Vink in het raster de vakken aan die bestaan. Het raster staat zoals het rek in de loods: verdieping 1 onderaan. Elk vakje heet "Verdieping 2, vak 3" voor schermlezers. Kies eventueel per verdieping een bootsoort: elke plaats op die verdieping krijgt die soort als geschikte bootsoort. Een verdieping zonder keuze geeft haar plaatsen geen bootsoort. Kies **Rek aanmaken**.
- **Naam en omschrijving wijzigen:** open **Rek wijzigen of verwijderen**, pas ze aan en kies **Rek opslaan**. Een nieuwe naam verandert de aanduiding van alle plaatsen in het rek. De QR-codes en de toewijzingen blijven gelijk.
- **Vakken aan- of uitzetten:** open **Rek wijzigen of verwijderen**, verander het raster en kies **Indeling opslaan**. Een nieuw vak is een nieuwe plaats, met de bootsoort die je bij Nieuw rek voor die verdieping koos (geen keuze betekent geen bootsoort). Bestaande plaatsen veranderen niet. Een vak dat uit gaat, verdwijnt met zijn plaats. Ligt er een boot op, dan weigert de applicatie en verandert er niets; geef de plaats eerst vrij. Zet je een vak uit dat niet het laatste van zijn verdieping is, dan weigert de applicatie ook, omdat er dan een gat ontstaat. De andere vakken houden hun nummer, boot en QR-code.
- **Rek verwijderen:** kies **Rek ... verwijderen**. Dat lukt alleen als er geen boten meer op liggen.
- **Plaats wijzigen:** open de plaats via de aanduiding. Onder **Plaats wijzigen** pas je bootsoorten en clubstatus aan. De aanduiding zelf wijzigt alleen met de naam van het rek. Een nieuwe plaats heeft de bootsoort van haar verdieping als je die bij Nieuw rek koos; anders vink je er minstens één aan voordat je een boot toewijst. Een plaats weghalen doe je in het raster: zet het vak uit (zie Vakken aan- of uitzetten). Een wijziging die niet past bij de boot die er ligt, weigert de applicatie.

![Het uitgeklapte blok om de naam, omschrijving en vakken van een rek te wijzigen.](afbeeldingen/rek-wijzigen.png)

### Rekoverzicht

De pagina `/rekoverzicht` (Loods > Rekoverzicht) toont elk rek zoals het in de loods staat: een rij per verdieping tot en met de hoogste verdieping met een plaats (verdieping 1 onderaan; een lege verdieping daaronder blijft staan), een kolom per vak tot en met het hoogste vak van dat rek, met een plaatje per plaats. Je ziet in één blik waar nog plek is. Kies een plaatje om de plaats te openen. Een rek met veel vakken schuift op een telefoon opzij; de verdiepingen blijven in beeld.

![Het Rekoverzicht van één rek, met een plaatje per plaats.](afbeeldingen/rekoverzicht.png)

- **Gevulde romp:** de plaats is bezet, met het plaatje van de bootsoort van de boot die er ligt.
- **Romp met alleen een omtrek:** de plaats is vrij, met het plaatje van de eerste bootsoort waarvoor de plaats geschikt is. Is de plaats voor meer soorten geschikt, dan noemt de alternatieve tekst ze allemaal.
- **Gestippelde rand:** een clubplaats zonder boot. Die is niet vrij voor leden. Een clubplaats met een clubboot toont een gevulde romp.
- **Alleen een naam:** een bootsoort zonder plaatje, bijvoorbeeld een soort die je zelf toevoegt, toont de naam als tekst, in een gevulde cel bij bezet en een omrande cel bij vrij. De C11 gebruikt het plaatje van de Canadese kano.
- **Leeg vak:** een plaats zonder bootsoort heeft geen plaatje.

De kleur is niet de enige aanwijzing: elk vak heeft een tekst voor schermlezers, bijvoorbeeld "Plaats A/2/3, Surfski, vrij".

Welke bootsoorten er zijn, stel je in op `/instellingen` (zie Naam, logo en bootsoorten). Een nieuwe installatie begint met kajak, Canadese kano, surfski, C11 en supboard.

## Zoeken vanuit de kop

In de kop van elk scherm staat een zoekveld. Typ een deel van een plaatscode (zoals `B/2`), een bootnaam, de naam van een eigenaar of een lidnummer en kies **Zoeken**. Je zoekt in boten, in leden zonder boot en in plaatsen zonder boot, ook van oud-leden. Hoofdletters en accenten tellen niet mee, en meer woorden zoeken als één tekst. De zoektekst telt minstens 2 tekens (spaties ervoor en erachter tellen niet mee) en hooguit 100.

Is er precies één treffer, dan opent die meteen: de boot, het lid of de plaats. Een lidnummer van een lid met één boot opent de boot. Zijn er meer treffers, dan staat er een lijst op `/zoeken` met eerst de boten, dan de leden zonder boot en dan de vrije plaatsen en clubplaatsen. Een boot toont zijn eigenaar met lidnummer, en de tag oud-lid als de eigenaar is opgezegd. Een oud-lid zonder boot heeft de tag achter zijn naam. Bij meer dan 50 treffers staan de eerste 50 in de lijst; zoek dan preciezer. Zonder treffers staat er "Geen treffers voor" met de zoektekst. De zoektekst komt niet in de logs.

![De pagina Zoekresultaten met het zoekveld in de kop en een lijst met boten en leden.](afbeeldingen/zoeken.png)

## Boten

Op `/boten` (Boten > Boten) staan alle boten met bootsoort, eigenaar en plaats, met het aantal boten erboven. Zoek met **Zoek op boot of lid** (hoofdletters en accenten tellen niet mee: `jose` vindt ook `José`, en `josé` ook `Jose`) en beperk de lijst met **Alleen soort**. De lijst verandert direct: bij een andere keuze, en bij het zoeken zodra er drie tekens staan (even na het typen). Een schermlezer hoort het aantal boten. Zonder JavaScript staat er een knop **Toon boten**. Zonder zoektekst en zonder soort staan alle boten in de lijst. Een boot heeft een naam, een bootsoort en een eigenaar: een actief lid, de vereniging zelf (clubboot) of nog niemand (eigenaar onbekend, zie Boten zonder eigenaar hieronder). Het blok **Nieuwe boot** staat bovenaan, onder de kop, als knop.

![De pagina Boten met de lijst met boten en het uitgeklapte formulier voor een nieuwe boot.](afbeeldingen/boten.png)

1. Open **Nieuwe boot**. Vul de naam in, kies de bootsoort en zoek de eigenaar: typ een deel van de naam of het lidnummer in **Eigenaar** en kies **Zoeken**. Onder het veld staan de treffers (hooguit 10) als keuzerondjes met naam en lidnummer; kies er een. Bij precies één treffer staat die al gekozen. Typ `clubboot` voor de vereniging. Geeft de zoekopdracht te veel treffers, zoek dan preciezer; vindt ze niemand, dan zegt een regel onder het veld wat je kunt zoeken. Laat het veld leeg als de eigenaar nog niet bekend is. Een oud-lid dat hooguit 5 jaar geleden opzegde, is te kiezen; het staat in de treffers met de tag **oud-lid** achter het lidnummer. Een oud-lid van meer dan 5 jaar geleden staat er niet in. Heb je getypt maar niets gekozen, dan weigert de applicatie de boot en vraagt ze eerst te zoeken. Een gekozen foto moet je na het zoeken opnieuw kiezen.
2. Voeg eventueel een foto toe (JPEG, PNG of WebP, hooguit 10 MB). Is het bestand groter, dan zegt de applicatie dat en wordt de boot niet vastgelegd.
3. Kies **Boot vastleggen**. Je ziet daarna de pagina van de boot. Weigert de applicatie de boot, dan staat het blok **Nieuwe boot** weer open met de melding erboven; vul de velden dan opnieuw in.

Een nieuwe boot heeft nog geen plaats. Bovenaan de pagina van de boot staan de bootsoort, de eigenaar (een link naar het lid; bij een clubboot staat er geen link, bij een onbekende eigenaar staat er alleen "onbekend"), de plaats en, bij een boot zonder plaats, of de boot op de wachtlijst staat. Is er een foto, dan staat die klein rechts. Daaronder staat één blok met de taak die nu past. Heeft de boot een plaats, dan zegt het blok dat je vrijgeven op de plaats doet, met een link naar de plaats; verplaatsen kan vanaf de boot zelf (zie **Boot verplaatsen** hieronder). Heeft de boot geen plaats, dan staan er **Plaats toewijzen** en **Wachtlijst**. Is de eigenaar al meer dan 5 jaar oud-lid en heeft de boot geen plaats, dan is de taak **Boot verwijderen**. Een boot van een oud-lid binnen die 5 jaar kan gewoon een plaats krijgen, maar geen clubplaats en geen plek op de wachtlijst. Bij een boot met een plaats staat daaronder het blok **Boot verplaatsen**. De blokken **Boot verplaatsen**, **Boot wijzigen of verwijderen**, **Foto vervangen** en **Log** zijn dicht; open ze met een klik. Onder **Foto vervangen** kies je een andere foto (hooguit 10 MB). Is die groter, is het geen geldige afbeelding of kies je geen bestand, dan staat het blok open met de melding erboven. Een vorige foto blijft dan staan. Bij een boot van een oud-lid van meer dan 5 jaar zonder plaats heet het eerste blok **Boot wijzigen**, omdat de knop om te verwijderen dan in het taakblok staat. Een boot met een plaats verwijderen weigert de applicatie: geef de plaats eerst vrij. Verwijderen vraagt niet om een bevestiging.

**Boot wijzigen:** open de boot, open het blok **Boot wijzigen of verwijderen** en pas onder **Boot wijzigen** de naam, de bootsoort of de eigenaar aan (een lid, een oud-lid van hooguit 5 jaar geleden of de vereniging) en kies **Boot opslaan**. Het veld **Eigenaar** toont de huidige eigenaar. Zoek met **Zoeken** een andere eigenaar en kies die in de treffers. Maak je het veld leeg bij een boot van een lid of oud-lid, dan geeft de applicatie een foutregel: zo'n boot kan niet zonder eigenaar. Een clubboot mag wel een onbekende eigenaar krijgen; de boot staat dan op **Boten zonder eigenaar**. Staat de boot op de wachtlijst en krijgt hij een andere eigenaar, dan gaat hij van de lijst; krijgt hij een oud-lid als eigenaar, dan gaat hij ook van de lijst, met de reden `oud-lid` in het log, en de applicatie meldt dat. Een onbekende eigenaar hoort net als een lid op een gewone plaats: een clubboot op een clubplaats kan pas onbekend worden als je de plaats eerst hebt vrijgegeven. Een oud-lid van meer dan 5 jaar geleden kan geen nieuwe eigenaar worden; een boot die al van zo'n oud-lid is, kan wel zo blijven als je alleen de naam of de bootsoort wijzigt. Heeft de boot een plaats, dan weigert de applicatie een bootsoort die niet bij de plaats past en een wissel tussen een boot van een lid en een clubboot, en zegt ze waarom. Geef de plaats dan eerst vrij. Elke wijziging komt als "boot gewijzigd" in het log onder de boot, onder het oude en het nieuwe lid en in het log van de bootmutaties. Naam, bootsoort en eigenaar staan er met de oude en de nieuwe waarde. De eigenaar staat er als lidverwijzing (zoals `lid:7`), als `vereniging` of als `onbekend`, zonder naam. Wie opslaat zonder iets te veranderen, geeft geen logregel.

**Boot verplaatsen:** open een boot met een plaats en open het blok **Boot verplaatsen**. Kies bij **Verplaats naar een vrije plaats voor** de bootsoort een plaats en kies **Verplaats**. De keuzelijst begint op "Kies een vrije plaats" en toont dezelfde vrije plaatsen als **Plaats toewijzen**; voor een clubboot staan ze onder **Clubplaatsen** en **Gewone plaatsen**. De boot ligt daarna op de nieuwe plaats en de oude plaats is vrij. De wachtlijst verandert niet. Is de gekozen plaats intussen bezet, geschikt voor een andere bootsoort of een clubplaats voor de boot van een lid, dan weigert de applicatie met de reden en met "De boot blijft op" de oude plaats; het blok staat dan open. Is er geen vrije plaats voor de bootsoort, dan staat er "Er is geen vrije plaats voor" de bootsoort en is er geen knop. Ook een boot van een oud-lid van meer dan 5 jaar geleden mag verplaatsen; alleen toewijzen weigert zo'n boot. Het log krijgt één regel, "boot verplaatst", met de oude en de nieuwe plaats; die staat onder de boot, onder beide plaatsen en in het log van de bootmutaties.

![Het blok Boot verplaatsen, open, met de keuzelijst met vrije plaatsen en de knop Verplaats.](afbeeldingen/boot-verplaatsen.png)

![De pagina van een boot zonder plaats, met bootsoort, eigenaar, foto en de taak Plaats toewijzen.](afbeeldingen/boot.png)

## Boten zonder eigenaar

Op `/boten/zonder-eigenaar` staan de boten waarvan de eigenaar onbekend is, met bootsoort en plaats. Zo'n boot ontstaat door een bezettingsimport met een lege eigenaar, of doordat je bij **Nieuwe boot** de eigenaar open laat. Je opent de lijst met Boten > Boten zonder eigenaar. Daar staat het aantal naast de naam; bij nul staat er geen aantal. Klik op de naam van een boot om een eigenaar toe te kennen: kies de eigenaar bij **Boot wijzigen** op de pagina van de boot (zie hierboven). Daarna staat de boot niet meer op de lijst. De plaats is een link naar de plaats. Zijn er geen boten meer, dan staat er "Alle boten hebben een eigenaar." Een boot op de wachtlijst houdt zijn plek als hij een eigenaar krijgt, behalve bij een oud-lid: dan gaat hij van de lijst, met een melding en de reden `oud-lid` in het log. Een oud-lid van hooguit 5 jaar geleden is te kiezen, met de tag **oud-lid** in de treffers.

![De pagina Boten zonder eigenaar met een lijst van boten, met bootsoort en plaats.](afbeeldingen/boten-zonder-eigenaar.png)

## Boten zonder plaats

Op `/boten/zonder-plaats` staan alle boten zonder plaats, ook die op de wachtlijst, een clubboot en de boot van een oud-lid. Je opent de lijst met Boten > Boten zonder plaats; het menu toont hier geen aantal. Boven de lijst staat hoeveel boten het zijn. Bij elke boot staan de bootsoort en de eigenaar, met de tag **oud-lid** bij een oud-lid. Klik op de naam van een boot om op de pagina van de boot een plaats toe te wijzen; daarna staat de boot niet meer op de lijst. Staat een boot op de wachtlijst, dan staat er "op de wachtlijst sinds" met de datum. Bij een boot die er nog niet op staat, zet **Zet [boot] op de wachtlijst** hem op de lijst van zijn bootsoort, met de datum van vandaag, en kom je terug op dit scherm met de melding "De boot staat op de wachtlijst." Een eerdere aanmelddatum kies je op de pagina van de boot. Bij een clubboot of de boot van een oud-lid staat geen knop maar "kan niet op de wachtlijst". Zijn er geen boten zonder plaats, dan staat er "Alle boten hebben een plaats." Een kijker ziet dezelfde lijst met de eigenaar als platte tekst, zonder uitleg boven de lijst, zonder knop, zonder wachtliststatus, zonder de tag oud-lid en zonder link naar een lid; het menu van een kijker heeft dit scherm onder de kop Boten.

![De pagina Boten zonder plaats met een lijst van boten, met bootsoort, eigenaar en de knop Zet op de wachtlijst.](afbeeldingen/boten-zonder-plaats.png)

## Boten zonder foto

Op `/boten-zonder-foto` staan de boten die nog geen foto hebben, zodat je tijdens een ronde door de loods gericht foto's maakt. Je opent de lijst met Boten > Boten zonder foto; het menu toont hier geen aantal. Boven de lijst staat het aantal, bijvoorbeeld "6 boten zonder foto". Per boot staan de naam (een link naar de pagina van de boot), de bootsoort, de eigenaar en de plaats. De eigenaar staat als tekst: de naam van het lid, "clubboot" of "eigenaar onbekend"; bij een oud-lid staat de tag **oud-lid** erachter. Eerst staan de boten met een plaats, in de volgorde van de loods (rek, verdieping, vak); daarna staan de boten zonder plaats ("geen plaats"), op naam.

Open een boot uit de lijst en voeg bij **Foto vervangen** een foto toe (zie Boten). Daarna staat de boot niet meer op de lijst. Hebben alle boten een foto, dan staat er "Alle boten hebben een foto."

## De wachtlijst

Een boot van een lid of met een onbekende eigenaar, zonder plaats, kan op de wachtlijst van zijn bootsoort. Op `/wachtlijst` (Boten > Wachtlijst) staat per bootsoort een eigen lijst, met per boot het lid (of "eigenaar onbekend"), de aanmelddatum en de wachttijd, en het aantal boten op de wachtlijst erboven. De langst wachtende staat bovenaan. Zoek met **Zoek op boot of lid** (hoofdletters en accenten tellen niet mee) of kies bij **Alleen soort** één bootsoort. De lijst verandert direct, bij het zoeken vanaf drie tekens; zonder JavaScript staat er een knop **Toon wachtlijst**. Die volgorde is informatie: jij kiest welke boot een vrije plaats krijgt.

![De wachtlijst met per bootsoort de boten, het lid, de aanmelddatum en de wachttijd.](afbeeldingen/wachtlijst.png)

**Een boot op de wachtlijst zetten:** open de boot en kies onder **Wachtlijst** de knop **Op de wachtlijst zetten**. Laat je de aanmelddatum leeg, dan geldt vandaag. Een eerdere datum mag, zodat wie al op een oude lijst stond zijn wachttijd houdt. Een datum in de toekomst weigert de applicatie. De aanmelddatum is daarna niet te wijzigen. Wil je een andere datum, haal de boot dan van de lijst en zet hem er opnieuw op.

![De pagina van een boot zonder plaats met het formulier om de boot op de wachtlijst te zetten.](afbeeldingen/boot-wachtlijst.png)

De applicatie weigert een clubboot, een boot van een oud-lid, een boot met een plaats en een boot die al op de lijst staat. Een boot op de wachtlijst kan geen clubboot worden; haal hem eerst van de lijst. Krijgt een boot een andere bootsoort, dan staat hij op de lijst van die soort, met dezelfde aanmelddatum. Een verwijderde boot gaat van de lijst.

**Van de lijst halen:** kies op `/wachtlijst` of op de pagina van de boot de knop om de boot van de lijst te halen. Drie gevallen gaan vanzelf:

- een boot die een plaats krijgt, gaat van de lijst;
- krijgt de boot een andere eigenaar (een ander lid), dan gaat hij van de lijst. De applicatie meldt dat en het log noemt de reden `andere eigenaar`. Zet de boot er daarna zo nodig opnieuw op. Een boot van een lid kan niet onbekend worden, dus dat is geen reden meer om van de lijst te gaan;
- wordt de eigenaar oud-lid, dan haalt de eerstvolgende import van leden de boot van de lijst. Het log noemt dan het robottoken van de import als uitvoerder. Tot die import zegt de pagina van de boot: "De eigenaar is oud-lid. Bij de volgende ledenimport gaat de boot van de wachtlijst." Je kunt de boot ook zelf van de lijst halen;
- kies je bij **Boot wijzigen** een oud-lid als eigenaar van een boot op de wachtlijst, dan gaat hij meteen van de lijst. De applicatie meldt dat en het log noemt de reden `oud-lid`.

Op de pagina van een lid staat een boot op de wachtlijst met de regel **Wachtlijst: Sinds** en de aanmelddatum; een boot die niet op de lijst staat, heeft die regel niet.

## Een plaats toewijzen of vrijgeven

De applicatie wijst nooit zelf een plaats toe. Jij kiest boot en plaats.

![De pagina van een bezette plaats met boot, eigenaar en de knop Vrijgeven.](afbeeldingen/plaats-bezet.png)

**Toewijzen:** open een vrije plaats (via `/indeling` of `/vrij`), kies onder **Boot zonder plaats** de boot en kies **Plaats toewijzen**. Bovenaan de keuzelijst staan, bij een gewone plaats, de boten op de wachtlijst van een bootsoort die op de plaats past, de langst wachtende eerst. Daaronder staan de andere boten zonder plaats. De applicatie weigert in deze gevallen en zegt waarom:

- de plaats is bezet, of de boot heeft al een plaats;
- de plaats is niet geschikt voor de bootsoort;
- een boot van een lid of met een onbekende eigenaar op een clubplaats (een clubplaats is alleen voor clubboten; een clubboot mag ook op een gewone plaats);
- de eigenaar is meer dan 5 jaar oud-lid.

**Vanaf de boot:** een boot zonder plaats, op de wachtlijst of niet, kan ook vanaf zijn eigen pagina een plaats krijgen. Kies onder **Plaats toewijzen** een vrije plaats en kies **Wijs toe aan plek**. De lijst toont alleen vrije plaatsen voor de bootsoort, in de volgorde van de loods; voor een clubboot staan de vrije clubplaatsen eerst, onder **Clubplaatsen**, en daarna de vrije gewone plaatsen, onder **Gewone plaatsen**. Een boot op de wachtlijst gaat daarna van de wachtlijst af. Is er geen vrije plaats, dan zegt de pagina dat. Een boot van een oud-lid krijgt nooit een clubplaats.

![De pagina van een vrije plaats met de keuze van een boot zonder plaats.](afbeeldingen/plaats-vrij.png)

**Vrijgeven:** open de bezette plaats en kies **Plaats ... vrijgeven**. De boot blijft bestaan, zonder plaats. De plaats blijft vrij tot jij een boot kiest, ook als er een wachtlijst is. Wie twee collega's tegelijk dezelfde plaats laat vrijgeven, krijgt één wijziging in het log.

Na het toewijzen toont de plaats de boot, de eigenaar met lidnummer, en de link naar de openbare pagina. In het blok **Eigenaar** is de naam een link naar het lid; bij een oud-lid staat de tag oud-lid achter de link. Bij een clubboot of een onbekende eigenaar staat er geen link. De openbare pagina heeft geen link naar het lid. Het lidnummer is alleen voor beheerders; een kijker ziet de eigenaar als platte tekst, zonder link, lidnummer of tag. Adres, telefoon en e-mail haalt de applicatie niet op uit de ledenadministratie.

![Een plaats direct na het toewijzen, met de melding dat de boot de plaats heeft gekregen.](afbeeldingen/plaats-toegewezen.png)

## Overzichten

Drie overzichten staan onder twee koppen: Loods en Leden. Ze zijn alleen om te lezen; je werkt vanuit de plaats zelf. Opgezegd en Gaan opzeggen hebben een zoekveld en tonen het aantal erboven; de lijst verandert direct, zoals bij Boten en Leden.

| Menu | Adres | Wat je ziet |
|---|---|---|
| Loods > Vrije plaatsen | `/vrij` | Vrije plaatsen voor boten van leden, clubplaatsen niet, met het aantal erboven. Kies bij **Geschikt voor** een bootsoort; de lijst verandert direct. Zonder JavaScript staat er een knop **Toon vrije plaatsen**. |
| Leden > Opgezegd | `/opgezegd` | Boten van oud-leden die nog een plaats hebben, de oudste opzegging bovenaan. Zoek op boot of oud-lid; hoofdletters en accenten tellen niet mee. De lijst verandert direct, zodra er drie tekens staan (even na het typen), en een schermlezer hoort het aantal. Zonder JavaScript staat er een knop **Toon plaatsen**. |
| Leden > Gaan opzeggen | `/opzeggend` | Boten met een plaats van leden met een opzegdatum in de toekomst, de vroegste bovenaan. Zoek op boot of lid; hoofdletters en accenten tellen niet mee. De lijst verandert direct, zodra er drie tekens staan (even na het typen), en een schermlezer hoort het aantal. Zonder JavaScript staat er een knop **Toon boten**. |

![De vrije plaatsen voor kajaks, met rek, aanduiding en geschikte bootsoorten.](afbeeldingen/vrij.png)

![De plaatsen van opgezegde leden met boot, oud-lid en opzegdatum.](afbeeldingen/opgezegd.png)

![Boten van leden die gaan opzeggen, met plaats en opzegdatum.](afbeeldingen/opzeggend.png)

Een lid verhuist van **Gaan opzeggen** naar **Opgezegd** zodra de opzegdatum is bereikt. Open de plaats met de link en geef haar vrij.

## Export naar Excel

Op `/import-export` (Beheer > Import/export) staat onder **Indeling als Excel** de link **Indeling exporteren naar Excel**. Je krijgt het bestand `indeling.xlsx` met een rij per plaats. De kolommen zijn Rek, Code, Status, Bootsoort, Bootnaam, Eigenaar en Lidnummer. Bij een vrije plaats staat in de kolom Bootsoort waarvoor de plaats geschikt is, tussen haakjes. Adres, telefoon, e-mail en foto zitten er bewust niet in.

![De pagina Import/export met vier panelen: Leden uit e-boekhouden, Indeling als Excel, Indeling als CSV en Bezetting als CSV.](afbeeldingen/import-export.png)

## Indeling als CSV exporteren en importeren

Op `/import-export` (Beheer > Import/export) staan onder **Indeling als CSV** twee downloads en een uploadformulier. **Indeling exporteren als CSV** geeft `rekindeling.csv` met een regel per plaats. **Leeg sjabloon met uitleg downloaden** geeft `rekindeling-leeg.csv`: de kopregel, de uitleg en een voorbeeldregel, alles als commentaar.

De kolommen zijn `rek`, `omschrijving`, `verdieping`, `vak`, `bootsoorten` en `clubplaats`. Zet bij `bootsoorten` de namen zoals de applicatie ze toont, gescheiden door een `/`, bijvoorbeeld `Kajak/Surfski`. Een lege cel betekent "geen bootsoort"; dat kan alleen bij een nieuwe plaats of een plaats die al geen bootsoort heeft. Bij `clubplaats` staat `ja` of `nee`. De omschrijving is op alle regels van hetzelfde rek gelijk.

Het bestand is UTF-8 met puntkomma's, zoals Excel in het Nederlands het opent en opslaat (kies "CSV UTF-8"). Een regel die met `#` begint, is commentaar. Staat de kopregel al in het bestand, dan telt alleen de kolom `rek` (indeling) of `plaats` (bezetting): een omschrijving of bootnaam met `#` vooraan blijft gewoon staan. Het bestand is hooguit 256 kB en heeft hooguit 2000 regels. Een tekst die met `=`, `+`, `-` of `@` begint, krijgt in de export een `'` ervoor, zodat Excel er geen formule van maakt. De import haalt die `'` weer weg.

**Importeren** vult aan en werkt bij. Een nieuw rek of een nieuwe plaats komt erbij en een bestaande plaats krijgt de waarden uit het bestand. Een rek wordt herkend aan zijn naam, een plaats aan rek, verdieping en vak. Plaatsen die niet in het bestand staan, blijven. Een rek hernoemen kan alleen op het scherm. De standaardbootsoort per verdieping zit niet in het bestand: een rek dat de import aanmaakt, heeft er geen. Een vak dat je later in het raster aanzet, krijgt dan geen bootsoort; kies die per plaats. Je moet kort geleden zijn ingelogd; anders log je opnieuw in.

Staat er een fout in het bestand, dan verandert er niets en noemt het scherm elke foute regel met het regelnummer en de reden. Fouten zijn bijvoorbeeld een onbekende bootsoort, een gat in een verdieping, een verkeerd scheidingsteken en een bezette plaats die ongeschikt wordt voor haar boot of van clubplaats verandert. Een export die je ongewijzigd importeert, verandert niets. Je vindt de wijziging terug in het technische log (`indeling.geimporteerd`, alleen aantallen) en in het rekoverzicht.

## Bezetting als CSV exporteren en importeren

Op `/import-export` (Beheer > Import/export) staat onder **Bezetting als CSV** een export, een leeg sjabloon, een uploadformulier en een link naar de onthouden koppelingen. De export geeft `bezetting.csv` met een regel per bezette plaats. De kolommen zijn `plaats` (zoals `A/1/1`), `boot`, `bootsoort`, `eigenaar` en `lidnummer`. Een clubboot heeft in de kolom `eigenaar` het woord `clubboot` (hoofdletters tellen niet mee) en een leeg lidnummer. Heet een lid zelf "clubboot", dan staat in de export het lidnummer erbij en koppelt de import op dat lidnummer. Een clubboot met een lidnummer dat bij geen lid hoort, weigert de import. Zijn eigenaar en lidnummer beide leeg, dan is de eigenaar onbekend: de boot komt op Boten zonder eigenaar en past op een gewone plaats. Voor het bestand gelden dezelfde regels als bij de indeling: UTF-8, puntkomma's, commentaar met `#`, hooguit 256 kB.

Na het uploaden zie je een overzicht, en er verandert nog niets. Elke regel heeft een uitkomst:

| Uitkomst | Betekenis |
|---|---|
| ongewijzigd | De boot ligt al op die plaats. |
| toewijzen | De plaats is vrij. |
| overschrijven | Er ligt een andere boot. Die gaat van de plaats en blijft bestaan. |
| verplaatsen | De boot ligt elders en komt hierheen. |
| nieuwe boot | De boot bestaat nog niet en wordt aangemaakt. |
| te koppelen | Er is nog geen lid gekozen. |
| fout | Bijvoorbeeld een onbekende plaats of bootsoort (kies de soort in de lijst), een boot die niet past, een oud-lid of een dubbele regel. |
| overgeslagen | Jij sloeg de regel over. |

Het lidnummer gaat voor. Zonder lidnummer, of met een onbekend nummer, zoekt de import een onthouden koppeling of een lid met exact die naam. Past er niet precies één lid, dan staat bij die regel een zoekveld met de naam uit het bestand. Kies **Zoeken** (één knop zoekt alle regels tegelijk). Per regel verschijnen de treffers (hooguit 10) als keuzerondjes met naam en lidnummer; typ `clubboot` voor de vereniging. Bij één treffer staat die al gekozen. Zonder treffer staat er een regel onder het veld. Een melding bovenaan noemt de regels die nog een keuze nodig hebben, met links naar die regels. Kies daarna **Keuzes opslaan**. Oud-leden staan hier nooit tussen. Die keuze wordt onthouden voor een volgende import. Op **Onthouden koppelingen** verwijder je ze weer. Een koppeling vervalt met het lid en vijf jaar na het laatste gebruik.

Staat er in het bestand een bootsoort die de applicatie niet kent, bijvoorbeeld een spelfout, dan kies je bij die regel in de lijst **Bootsoort** een van de soorten die de plaats toelaat. Elke regel met een keuzecel heeft het vakje **Regel overslaan**; een aangevinkte regel toont alleen dat vakje, en uitvinken brengt de velden en je eerdere keuzes terug. Is de plaats zelf onbekend of fout, dan kun je de regel alleen overslaan. Past ook de eigenaar niet, dan staan de lijst **Bootsoort** en het zoekveld **Eigenaar** onder elkaar. De gekozen bootsoort geldt alleen voor deze import en wordt niet onthouden. Je kunt beide keuzes na **Keuzes opslaan** nog wijzigen.

**Bezetting importeren** kan pas als geen regel nog te koppelen is of een fout heeft. Het is alles of niets. Een oud-lid krijgt geen nieuwe plaats of boot, en een bestaande boot wijzigt de import niet. De import verloopt na twee uur. Er is één lopende import voor de hele vereniging: elke beheerder kan hem koppelen, bevestigen of annuleren. De bootmutaties staan in het mutatielog en de aantallen in het technische log (`bezetting.geimporteerd`).

## Kaartjes printen

Op `/kaartjes` (Beheer > Kaartjes) kies je voor welke plaatsen je een kaartje wilt. Elk rek heeft een eigen vak dat altijd open staat. Vink losse plaatsen aan, een heel rek (**Heel** en de naam van het rek) of **Alle plaatsen**, en kies **Kaartjes maken**. Je krijgt de printpagina `/kaartjes/print` met acht kaartjes per A4, in twee kolommen en vier rijen.

Elk kaartje toont het logo (zonder logo de naam van de vereniging), de aanduiding van de plaats, de bootsoorten waarvoor de plaats geschikt is (bijvoorbeeld "Geschikt voor Kajak/Canadese kano") en een QR-code. Heeft de plaats geen bootsoort, dan valt die regel weg. De omschrijving van het rek en de naam van de eigenaar staan er niet op, zodat je geen nieuw kaartje hoeft te printen als een plaats een andere boot krijgt. Wie op de plaats ligt, staat op de openbare pagina achter de QR-code. Adres, telefoon, e-mail en lidnummer staan nooit op een kaartje.

Print de pagina met **Afdrukken** in de browser, of bewaar haar als pdf. Zet de schaal op 100 procent en de marges op standaard. Knip langs de stippellijnen.

![De printpagina met kaartjes: logo, aanduiding, bootsoorten en QR-code, met stippellijnen om te knippen.](afbeeldingen/kaartjes.png)

De QR-code opent de openbare pagina van de plaats. Krijgt het rek een andere naam, dan blijft het oude kaartje naar dezelfde plaats wijzen; alleen de aanduiding op het kaartje is verouderd. Print dan een nieuw kaartje.

## De openbare pagina

Elke plaats heeft een openbare pagina op `/p/` met een lange, niet te raden sleutel. Je vindt de link op de pagina van de plaats, onder **Openbare pagina**. Wie de link opent, hoeft niet in te loggen. De pagina begint met de aanduiding van de plaats en een label: **Bezet**, **Clubplaats** of **Vrij**. **Clubplaats** staat alleen bij een clubplaats; een clubboot op een gewone plaats staat bij **Bezet**. Daaronder staat de zin "Hier hoort de boot van eigenaar", bij een clubboot met de vereniging als eigenaar en bij een onbekende eigenaar zonder eigenaar, met de foto van de boot ernaast of eronder. Een vrije plaats zegt dat ze vrij is en wijst wie een plaats wil naar de beheerder. Een vrije clubplaats zegt dat ze voor een clubboot is. Onderaan staat de omschrijving van het rek, als die er is. Er is geen zoekfunctie, geen menu en geen link vanaf het logo, en er staan geen adresgegevens op. De pagina gebruikt de naam en het logo van de vereniging.

![De openbare pagina van een plaats met boot, eigenaar en foto.](afbeeldingen/openbaar.png)

## Leden en de import

De ledenlijst komt uit de ledenbron. Je maakt of wijzigt leden niet in de applicatie. De integratiecontainer haalt de lijst dagelijks op en stuurt haar naar de applicatie.

Op `/leden` (Leden > Leden) staat per lid de naam, met in de regel eronder het lidnummer, de datum van lid sinds en het aantal boten (zoals "4 boten", "1 boot" of "0 boten"; alle boten van het lid tellen, ook zonder plaats of op de wachtlijst), met bij een oud-lid de tag **oud-lid** achter de naam, en het aantal leden erboven. Zoek op naam of lidnummer; hoofdletters en accenten tellen niet mee. De lijst verandert direct, zodra er drie tekens staan (even na het typen). Een schermlezer hoort het aantal leden. Zonder JavaScript staat er een knop **Toon leden**. De import van leden staat niet op deze pagina, maar bij Import/export. Een lid opent op `/leden/` met zijn boten en plaatsen. Een lid met een opzegdatum van vandaag of eerder heet oud-lid; zijn gegevens en plaatsen blijven staan. De import neemt een oud-lid dat nog niet in de applicatie stond op als de opzegdatum hooguit 5 jaar geleden is (precies 5 jaar valt er nog binnen), zodat je het kunt kiezen als eigenaar van een boot. Een lid dat langer geleden opzegde, komt er niet in en telt als overgeslagen. Een lid dat later opzegt, blijft staan, zodat zijn boot als boot van een oud-lid wordt herkend. Een opzegdatum in de toekomst komt ook binnen.

Op de pagina van een lid staan de boten als lijst, met bootsoort en plaats. De aantallen per bootsoort staan niet op deze pagina. De integratiecontainer haalt ze op via de API: alleen boten met een plaats tellen, een boot op de wachtlijst of zonder plaats telt niet, een clubboot ook niet, en een oud-lid staat er niet in, ook niet als zijn boot een plaats heeft. De ledenadministratie kan ze later overnemen. Terugschrijven naar de ledenbron staat standaard uit; de beheerder kan het aanzetten.

**Bewaartermijn.** Elke nacht om 04:00 verwijdert de applicatie gegevens die ouder zijn dan 5 jaar. Een oud-lid verdwijnt 5 jaar na de opzegdatum, met zijn boten en foto's. Heeft een boot van het oud-lid nog een plaats, dan blijft alles staan tot je de plaats vrijgeeft. Een regel in een log verdwijnt 5 jaar na de wijziging. Een verwijderd oud-lid komt niet terug met de volgende import, want de import neemt geen lid op dat langer dan 5 jaar geleden opzegde. De termijn van 5 jaar geldt ook voor wat je kunt kiezen: een oud-lid daarbuiten staat niet in de treffers van **Eigenaar** en krijgt geen plaats meer. In de logs blijft een verwijderd lid staan als `lid:` met een nummer, zonder naam.

**Een import aanvragen.** Kies op `/import-export` (Beheer > Import/export) in het paneel **Leden uit e-boekhouden** de knop **Leden nu ophalen**. Je komt terug op Import/export, met de melding en de laatste importruns eronder. De integratiecontainer begint binnen een minuut. Ververs daarna de pagina. Een tweede verzoek terwijl er al een klaarstaat, weigert de applicatie.

![Het paneel Leden uit e-boekhouden op Import/export, met de melding dat de import is aangevraagd en de uitkomsten van eerdere imports.](afbeeldingen/import-export.png)

**De uitkomst lezen.** De tabel toont de laatste vijf imports met tijdstip, status en resultaat.

| Status | Betekenis |
|---|---|
| aangevraagd | Het verzoek wacht op de integratiecontainer. |
| geslaagd | De import is verwerkt. Het resultaat telt de leden: ontvangen, nieuw, bijgewerkt, overgeslagen, ongeldig en uit_bron (leden die in de bron ontbraken en oud-lid zijn geworden). |
| mislukt | Het resultaat noemt de reden: de ledenbron is niet bereikbaar, het antwoord is onleesbaar, of de bron weigerde de inloggegevens. De ledenlijst is dan niet gewijzigd. |

Blijft een verzoek op aangevraagd staan, dan draait de integratiecontainer waarschijnlijk niet. Meld dat aan wie de installatie beheert.

## Het mutatielog

Elke wijziging van een gebruiker en elke wijziging door een robottoken komt in een log, met tijdstip, wie het deed, de handeling, waarop die betrekking had en een paar gegevens. Een log kan niet worden aangepast. Een wijziging van een lid door de import staat er niet in, een wijziging in de botenadministratie als gevolg daarvan wel. In het mutatielog staat de handeling als tekst, zoals "plaats toegewezen" of "boot aangemaakt". Het technische log toont de handeling zoals de applicatie ze opslaat, in de vorm onderwerp.handeling, zoals `token.gemaakt`.

Er zijn twee logs. Elke beheerder ziet ze allebei; een kijker ziet geen van beide als scherm, alleen het log onder een boot, een plaats of een overzicht dat hij mag zien.

| Log | Menu | Inhoud |
|---|---|---|
| Mutatielog (`/log`) | Loods > Log | Boten aangemaakt, gewijzigd of verwijderd, een foto toegevoegd of vervangen, een plaats toegewezen of vrijgegeven, een boot verplaatst ("boot verplaatst"), een boot op de wachtlijst gezet ("wachtlijst toegevoegd", met de aanmelddatum) of eraf gehaald ("wachtlijst verwijderd") |
| Technisch log (`/log/techniek`) | Beheer > Technisch log | Tokens, geweigerde API-aanroepen, gebruikers (ook een rolwijziging, `beheerder.rol_gewijzigd`) en inlogmethodes, instellingen, importverzoeken, de indeling (rekken aanmaken, wijzigen of verwijderen, en plaatsen die erbij komen, wijzigen of verdwijnen), de bootsoorten en de nachtelijke opschoning (`opschoning.uitgevoerd`, met alleen de aantallen), en het koppelen van een gebruiker aan een lid (`beheerder.lid_gewijzigd`) |

Het mutatielog toont bij elke regel waarop de handeling betrekking had als tekst: "Plaats B/2/2", "Rek B", "Boot Zeemeeuw", "Lid Anna de Vries (1001)" en "Gebruiker anna" (een account). Een kijker ziet het lid zonder lidnummer, geen regels over de wachtlijst ("wachtlijst toegevoegd" en "wachtlijst verwijderd"), en niet de link **Meer in het log**. Bestaat een boot of lid niet meer, dan staat de verwijzing er zoals opgeslagen, bijvoorbeeld `boot:183`. Het technische log toont de verwijzingen zoals opgeslagen. Beide tonen per pagina 50 regels, de nieuwste bovenaan, onder een kop per dag met de weekdag (in de tijdzone van de installatie, niet in UTC); met **Oudere regels** en **Nieuwere regels** blader je verder. Onder een overzicht staat het log in een uitklapblok **Log** dat dicht begint; open het met een klik. Een overzicht toont hooguit 50 regels; toont het er 50, dan opent **Meer in het log** het hele log. Onder een boot staan de mutaties van die boot, onder een lid de mutaties van de boten van dat lid en onder een plaats de toewijzingen, vrijgaven en verplaatsingen op die plaats. De wachtlijst toont de handelingen op de wachtlijst. De overzichten van vrije plaatsen en van (gaan) opzeggen tonen de toewijzingen, vrijgaven en verplaatsingen op hun plaatsen. Onder `/indeling` en de schermen voor gebruikers, profiel, leden en instellingen staat geen log; zoek die wijzigingen in het technische log.

![Het mutatielog met tijdstip, wie, handeling, betreft en gegevens.](afbeeldingen/log.png)

![Het technische log met een importverzoek, uitnodigingen en inlogs van gebruikers.](afbeeldingen/log-techniek.png)

## De technische status

Onder Beheer > Status (`/status`) zie je of de installatie goed draait. Elk onderdeel heeft de status ok, waarschuwing of fout.

| Onderdeel | Wat je ziet | Waarschuwing als |
|---|---|---|
| Database | versie van PostgreSQL en van de migratie | de migratie niet de verwachte is (fout) |
| Worker | laatste heartbeat | die ouder is dan 2 minuten |
| Import van leden | laatste import met resultaat, aantallen en bij een fout de reden; bij ongeldige records de lidnummers met de reden; laatste geslaagde import | de laatste import mislukte, of de laatste geslaagde is ouder dan 26 uur |
| Opschoning | laatste opschoning met het aantal verwijderde logregels, leden, boten, foto's, verlopen imports en koppelingen | de laatste opschoning mislukte; de worker probeert het de volgende nacht opnieuw |
| API | aan of uit | |
| Bootaantallen | wanneer de integratiecontainer ze voor het laatst ophaalde | |
| Tokens die verlopen | tokens die binnen 31 dagen verlopen, met naam en vervaldatum | er zo'n token is |
| Beheerders met een oud-lid | het aantal en de gebruikersnamen van beheerders van wie het gekoppelde lid oud-lid is; de rij staat er alleen bij een aantal boven nul | er zo'n beheerder is |
| Gebruikers zonder lid | het aantal en de gebruikersnamen van accounts zonder gekoppeld lid, ook geblokkeerde; de rij staat er alleen bij een aantal boven nul | er zo'n account is |

Onderaan staat per robottoken de laatste aanroep. De pagina toont geen tokenwaarden of wachtwoorden. Van leden toont ze alleen de lidnummers van ongeldige records, zie hieronder. Dezelfde gegevens staan als JSON op `/status.json`, voor wie de installatie bewaakt.

Telt de laatste import ongeldige records, dan staan onder Import van leden hooguit 10 lidnummers met de reden: naam ontbreekt, datum niet als JJJJ-MM-DD, lidnummer dubbel of ongeldige tekst. Zoek die relaties in e-boekhouden en verbeter ze; bij de volgende import verdwijnen ze uit de lijst. Mislukt de volgende import, dan staat er geen lijst; die komt terug bij een geslaagde import met ongeldige records. Zijn er meer dan 10, dan staat erbij hoeveel lidnummers niet getoond worden. Een record zonder bruikbaar lidnummer staat als aantal onder de lijst; dat zoek je in e-boekhouden op de relaties zonder lidnummer. Alleen een beheerder ziet deze lijst.

Een waarschuwing bij de import betekent meestal dat de integratiecontainer niet draait of dat zijn token verlopen is. Een token dat bijna verloopt, vervang je op tijd; dat doet wie de installatie beheert.

![De technische status met per onderdeel de status en een waarschuwing voor een token dat binnenkort verloopt.](afbeeldingen/status.png)

## Tokens voor de API

Met een token gebruik je de API (`/api/v1`) zonder je wachtwoord te delen. Onder Beheer > Tokens (`/tokens`) staan alle tokens van de installatie, met naam, soort, eigenaar of maker, rechten, whitelist, vervaldatum, laatste gebruik en de datum van intrekken. De waarde van een token staat er nooit. Elke beheerder ziet en beheert alle tokens, ook die van een collega.

![De pagina Tokens met een persoonlijk token en een robottoken, hun rechten en de knop Intrekken.](afbeeldingen/tokens.png)

Er zijn twee soorten tokens:

| Soort | Hoort bij | Werkt niet meer als |
|---|---|---|
| Persoonlijk | de beheerder die het maakt | het verloopt, is ingetrokken, of het account geblokkeerd of verwijderd is. Na deblokkeren werkt het weer; na toegang herstellen blijft het werken |
| Robot | een koppeling, zoals de integratiecontainer | het verloopt of is ingetrokken. Het blijft werken als de maker vertrekt; de naam van de maker blijft in het overzicht staan |

### Een token maken

1. Kies **Token maken** (`/tokens/nieuw`).
2. Kies onder **Wie en hoe lang** de soort, een naam (a-z, cijfers, punt, - en _) en hoeveel dagen het geldig is: standaard 365, hooguit 1095 (3 jaar).
3. Vink onder **Wat mag het token** minstens één recht aan. `leden:importeren` staat er niet bij: dat recht geeft wie de installatie beheert met de CLI, aan het robottoken van de integratiecontainer.
4. Vul de IP-whitelist in: adressen of reeksen, gescheiden door komma's. Het formulier vult het netwerk van de integratiecontainer voor. Een robottoken heeft altijd een whitelist, zonder reeksen breder dan /8 (IPv4) of /32 (IPv6), dus niet `0.0.0.0/0` of `::/0`; een persoonlijk token zonder whitelist werkt vanaf elk adres dat de installatie doorlaat.
5. Kopieer de waarde die verschijnt. Ze staat onder een waarschuwing in een kader; met één tik selecteer je haar helemaal. Er is geen kopieerknop. De waarde is daarna niet meer te zien; ben je haar kwijt, maak dan een nieuw token en trek het oude in.

![Het formulier Token maken met soort, naam, geldigheid, rechten en whitelist.](afbeeldingen/token-nieuw.png)

![Het scherm na het maken met de tokenwaarde, hier onherkenbaar gemaakt.](afbeeldingen/token-waarde.png)

Een persoonlijk token werkt alleen als wie de installatie beheert de API van buiten heeft opengezet. Zonder dat laat de installatie alleen de integratiecontainer bij de API.

| Recht | Geeft |
|---|---|
| `plaatsen:lezen` | alle plaatsen met rek, clubplaats, bootsoorten en boot |
| `boten:lezen` | alle boten met bootsoort, plaats en naam en lidnummer van de eigenaar |
| `leden:lezen` | alle leden met naam, lidnummer, of het een oud-lid is, en de datums van lidmaatschap en opzegging |
| `wachtlijst:lezen` | de wachtlijst per bootsoort met aanmelddatum |
| `leden:importeren` | de import van leden, alleen voor de integratiecontainer en alleen met de CLI te geven |
| `bootaantallen:lezen` | het aantal boten per bootsoort per lid |

### Rechten wijzigen en intrekken

Onder **Rechten wijzigen**, onder de lijst, klap je een token uit, pas je de vinkjes aan en kies je **Rechten opslaan**. De nieuwe rechten gelden vanaf de volgende aanroep. Heeft een token `leden:importeren`, dan blijft dat recht staan; het is alleen met de CLI te geven of af te nemen.

![Het blok Rechten wijzigen met een uitgeklapt token en de vinkjes per recht.](afbeeldingen/token-rechten.png)
 **Intrekken** werkt direct: de volgende aanroep met dat token wordt geweigerd. Naam, whitelist en vervaldatum zijn niet te wijzigen; daarvoor maak je een nieuw token.

Maken, rechten wijzigen en intrekken vragen een inlog van hooguit 10 minuten oud. Elke handeling staat in het technische log, zonder de waarde van het token.

## Kijkers

Een kijker is een gebruiker die de loods ziet en niets wijzigt. Een beheerder nodigt hem uit of zet een account om (zie [Gebruikers](#gebruikers)). Een kijker logt in zoals een beheerder, met een passkey of een wachtwoord met code.

Het menu van een kijker heeft dezelfde koppen, met alleen de schermen die hij mag openen: Loods (Rekoverzicht, Vrije plaatsen), Boten (Boten, Boten zonder plaats) en Account (Profiel, Uitloggen). Een kop zonder schermen ontbreekt. Het zoekveld staat in de kop. Er staan geen tellingen in.

| Scherm | Wat een kijker ziet |
|---|---|
| Rekoverzicht en Vrije plaatsen | Zoals een beheerder, zonder knoppen. |
| Boten | De lijst en het filter, zonder **Nieuwe boot**; de eigenaar is platte tekst, zonder link. Het filter zoekt op de naam van de boot of van de eigenaar, niet op een lidnummer, ook al heet het veld "Zoek op boot of lid". |
| Een boot | De feiten (bootsoort, eigenaar, plaats, foto) en het log. Geen taken, geen **Boot verplaatsen**, **Boot wijzigen** of **Foto vervangen**, en bij een boot zonder plaats geen regel Wachtlijst. |
| Een plaats | De panelen Boot, Eigenaar (alleen de naam) en Openbare pagina. Een vrije plaats zegt alleen dat ze vrij is. |
| Boten zonder plaats | Via het adres `/boten/zonder-plaats`: de lijst met de eigenaar als platte tekst, zonder knop en zonder wachtliststatus. |
| Zoeken | Boten en vrije plaatsen, geen leden, en een eigenaar zonder lidnummer of tag oud-lid. Een zoekterm met een lidnummer geeft geen treffer. |
| Profiel | De eigen inlogmethodes, zoals bij een beheerder. |

![De pagina van een boot voor een kijker: de feiten en het log, zonder knoppen.](afbeeldingen/kijker-boot.png)

Een kijker ziet nergens een lidnummer, een opzegdatum of de melding dat een eigenaar oud-lid is. De schermen Wachtlijst, Boten zonder eigenaar, Gaan opzeggen, Leden, Opgezegd, Log, de pagina van een lid en alles onder Beheer (Indeling, Kaartjes, Boten zonder foto, Import/export, Gebruikers, Technisch log, Tokens, Instellingen en Status) staan niet in zijn menu. Typt hij zo'n adres toch, dan toont de applicatie de pagina Geen toegang (403), met een link naar het rekoverzicht. Een adres dat niet bestaat geeft voor iedereen de pagina Pagina niet gevonden (404), ook met die link. Hetzelfde geldt voor elke handeling die iets wijzigt, ook als iemand het formulier nabootst: alleen inloggen, uitloggen en het eigen profiel mogen. Een kijker heeft geen API-tokens.

## Naam, logo en bootsoorten

Op `/instellingen` (Beheer > Instellingen) pas je de naam van de vereniging aan. Ze staat op elke pagina, ook de openbare. De kleuren zijn vast en niet in te stellen. Opslaan vraagt een inlog van hooguit 10 minuten oud.

In het blok **Logo** upload je het logo van de vereniging: kies een bestand in JPEG, PNG of WebP tot 10 MB en kies **Logo opslaan**. De applicatie verkleint het tot 800 pixels en haalt de gegevens uit het bestand weg, zoals de locatie. Het logo staat direct in de kopbalk, op de openbare pagina's en op de kaartjes, en een nieuw logo vervangt het vorige. **Logo verwijderen** haalt het weg; dan toont de kopbalk alleen de naam. Beide vragen een inlog van hooguit 10 minuten oud. Is het bestand groter dan 10 MB of geen geldige afbeelding, dan blijft het vorige logo staan, als er een is, en staat het blok open met de melding. Een bestand boven 25 MB weigert de server met een foutpagina zonder uitleg.

In het blok **Bootsoorten** staan de soorten die je bij boten en plaatsen kiest. Het blok staat dicht, en na elke handeling hier open. Ook elke wijziging vraagt een inlog van hooguit 10 minuten oud.

- **Toevoegen:** vul onder **Nieuwe bootsoort** een naam in van 1 tot 50 tekens en kies **Bootsoort toevoegen**. De soort staat daarna in de keuzelijsten voor boten, plaatsen en vrije plaatsen. Zodra een boot van die soort op de wachtlijst staat, heeft de soort een eigen lijst op `/wachtlijst`.
- **Hernoemen:** pas de naam aan en kies **Naam opslaan**. Boten, plaatsen, wachtlijst, export en API tonen direct de nieuwe naam. Toewijzingen en aanmelddata blijven gelijk.
- **Verwijderen:** kies **... verwijderen**. Gebruikt een boot of plaats de soort nog, dan weigert de applicatie en noemt ze de aantallen. Geef die boten een andere soort of verwijder ze, en haal de soort weg bij die plaatsen.

Twee soorten met dezelfde naam kunnen niet, ook niet als ze alleen in hoofdletters verschillen. Toevoegen, hernoemen (met de oude en de nieuwe naam) en verwijderen staan in het technische log.

![De instellingen met de naam en de uitgeklapte blokken Logo en Bootsoorten.](afbeeldingen/instellingen.png)

## Alle adressen

Wat tussen accolades staat, vult de applicatie zelf in.

| Adres | Pagina |
|---|---|
| `/` | Stuurt een beheerder naar het rekoverzicht en een bezoeker naar het inloggen |
| `/inloggen` | Inloggen |
| `/inloggen/code` | Code uit de authenticator-app |
| `/uitnodiging/{code}` | Account instellen met een uitnodigingslink |
| `/profiel` | Je inlogmethodes |
| `/gebruikers` | Gebruikers uitnodigen, hun rol wijzigen en ze beheren |
| `/gebruikers/{nummer}/lid` | Een gebruiker aan een lid koppelen of losmaken |
| `/beheerders` | De oude url van Gebruikers; verwijst door |
| `/tokens` | Tokens voor de API |
| `/tokens/nieuw` | Een token maken |
| `/indeling` | Rekken, omschrijvingen en plaatsen |
| `/import-export` | Leden ophalen, indeling en bezetting exporteren en importeren |
| `/indeling.xlsx` | Export naar Excel |
| `/rekindeling.csv` | Export van de indeling als CSV, met `?leeg=1` het sjabloon |
| `/bezetting.csv` | Export van de bezetting als CSV, met `?leeg=1` het sjabloon |
| `/bezetting/import` | Overzicht en koppelscherm van de lopende bezettingsimport |
| `/bezetting/import/koppelen` | Keuzes van de import opslaan |
| `/bezetting/import/bevestigen` | De lopende import uitvoeren |
| `/bezetting/import/annuleren` | De lopende import weghalen |
| `/bezetting/koppelingen` | Onthouden koppelingen |
| `/bezetting/koppelingen/{nummer}/verwijderen` | Een koppeling verwijderen |
| `/rekoverzicht` | Plaatje per plaats, per rek |
| `/kaartjes` | Plaatsen kiezen voor kaartjes |
| `/kaartjes/print` | Kaartjes met QR-code om te printen |
| `/plaatsen/{nummer}` | Een plaats, toewijzen en vrijgeven |
| `/boten` | Boten |
| `/boten/{nummer}` | Een boot, een plaats toewijzen of de boot verplaatsen |
| `/vrij` | Vrije plaatsen |
| `/wachtlijst` | Wachtlijst per bootsoort |
| `/zoeken` | Zoeken vanuit de kop, de lijst met treffers |
| `/boten/zonder-eigenaar` | Boten met een onbekende eigenaar, met een link naar de boot |
| `/boten/zonder-plaats` | Boten zonder plaats, met de knop om een boot op de wachtlijst te zetten |
| `/boten-zonder-foto` | Boten zonder foto |
| `/opgezegd` | Plaatsen van opgezegde leden |
| `/opzeggend` | Boten van leden die gaan opzeggen |
| `/leden` | Leden en de import |
| `/leden/{nummer}` | Een lid |
| `/log` | Mutatielog: boten en plaatsen |
| `/log/techniek` | Technisch log |
| `/instellingen` | Naam, logo en bootsoorten |
| `/status` | Technische status |
| `/status.json` | Technische status als JSON |
| `/p/{sleutel}` | Openbare pagina van een plaats |
| `/afbeelding/{sleutel}` | Foto op de pagina van een boot of plaats |
| `/logo/{kenmerk}` | Logo in de kopbalk |

Ververs de afbeeldingen met `documentatie/gebruikers/schermafbeeldingen.sh` (start een eigen testomgeving en ruimt die op).
