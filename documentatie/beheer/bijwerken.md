# Bijwerken, tokens en logs

## Bijwerken

Een nieuwe versie start met dezelfde stappen als het voorbeeld dat de installatie volgt ([voorbeelden](voorbeelden.md)): `pull` of `--build`, en daarna `up -d`. `migrate` draait de databasemigraties vóór `web`, `api` en `worker` starten. Maak vóór elke update een back-up van de database; een migratie is niet altijd terug te draaien.

Vraagt een versie een nieuwe databaserol, zoals `botenloods_api`, zet dan eerst het wachtwoord in `.env` en maak de rol aan:

```sh
docker compose up -d db
docker compose exec db sh /docker-entrypoint-initdb.d/rollen.sh
```

De indeling met rek, verdieping en vak (migratie 0011) verwijdert bij de upgrade alle bestaande rekken en plaatsen; boten blijven bestaan, zonder plaats. Dat is bedoeld voor een installatie zonder echte gegevens. Bouw de indeling daarna op in de webinterface, of met `docker compose exec worker flask seed` in een testomgeving (die leest `app/seed_rekken.csv` en `app/seed_indeling.csv`). De migratie heeft een werkende downgrade; de omschrijving van een rek vervalt daarbij.

Migratie 0012 voegt de tabel `verdieping_bootsoort` toe (de bootsoort die een beheerder bij Nieuw rek per verdieping kiest). Bestaande rekken en plaatsen veranderen niet. De downgrade verwijdert alleen de tabel; plaatsen houden hun bootsoorten.

Migratie 0013 trekt een ongebruikt recht van de webapplicatie op die tabel in. Er verandert niets aan gegevens of schermen.

Migratie 0015 (versie 0.3.0) haalt de instelbare kleuren weg: de app volgt vast de Dajaks-huisstijl. De downgrade zet de oude kleuren niet terug. Naam en logo blijven instelbaar. Migratie 0016 voegt de tabellen voor de bezettingsimport en de onthouden naamkoppelingen toe; bestaande gegevens veranderen niet. `docker-compose.yml` is in 0.3.0 gewijzigd: haal hem opnieuw op bij de tag. Compose start daarna niet als `docker/db-init.sh` ontbreekt (`installatie.md`).

Een herstart van Traefik is na een update niet nodig: hij volgt de containers via de labels. Wel aanbevolen na deze versie: de opties tegen gecodeerde tekens op de entrypoints (zie `installatie.md`); de applicatie weigert zo'n pad ook zelf met 400.

Migratie 0017 zet het logo in de database. Het logo in `huisstijl/logo.png` en de variabele `LOGO_BESTAND` doen niets meer; een bestaand logo moet één keer worden geüpload op Instellingen (blok Logo). Haal `docker-compose.yml` opnieuw op bij de tag: de koppeling van `./huisstijl` is eruit en er is een router voor `/instellingen/logo` bij. Daarna is een nieuw logo uploaden of verwijderen zonder herstart. De downgrade verwijdert een geüpload logo.

Versie 0.4.0 bevat migratie 0017 hierboven en migratie 0018. Migratie 0018 haalt adres, telefoon en e-mail van leden weg en het tokenrecht `persoonsgegevens`. Een actief token met alleen dat recht wordt ingetrokken, met een regel in het technische log; andere tokens verliezen alleen dat recht. De downgrade zet de kolommen leeg terug; de gegevens en het recht komen niet terug. `.env` kent nieuwe variabelen voor de koppeling met e-boekhouden (`EBOEKHOUDEN_USERNAME`, `EBOEKHOUDEN_CODE1`, `EBOEKHOUDEN_CODE2`, `BOOTAANTALLEN_SCHRIJVEN`), alleen nodig bij `LEDENBRON=eboekhouden` (`integratiecontainer.md`). `LOGO_BESTAND` kan uit `.env` weg.

Versie 1.3.0 heeft geen migratie. De eerste ledenimport daarna neemt oud-leden op van wie de opzegdatum hooguit 5 jaar geleden is, ook oud-leden zonder boot die eerder zijn verwijderd. Levert de ledenbron `lid_sinds` of de opzegdatum niet als JJJJ-MM-DD, dan stopt de import met een 409 en blijven de leden ongewijzigd; kijk die eerste import daarom na.

Versie 1.4.0 heeft geen migratie en wijzigt `docker-compose.yml` en `.env` niet.

Versie 2.0.0 bevat migratie 0022 (rollen, de kijker). Migratie 0022 geeft elk bestaand account de rol beheerder en wijzigt `docker-compose.yml` en `.env` niet. `flask beheerder uitnodigen` maakt altijd een beheerder; een kijker nodig je uit via `/gebruikers`. De downgrade blokkeert eerst elke kijker, met een regel `beheerder.geblokkeerd` van `migratie` voor elke kijker die nog actief was in het technische log, omdat de oude versie geen rollen kent; na een nieuwe upgrade zijn het geblokkeerde beheerders die je deblokkeert of verwijdert.

Versie 2.1.0 heeft geen migratie en wijzigt `docker-compose.yml` en `.env` niet. Terug naar 2.0.0 kan zonder downgrade van de database.

Versie 2.2.0 bevat migratie 0023. Migratie 0023 (een gebruiker koppelen aan een lid, issue #353) voegt de kolom `lid_id` aan `beheerder` toe en geeft `botenloods_taken` het recht om kijkers te verwijderen (lezen van vier kolommen en `DELETE` op `beheerder`). `docker-compose.yml` en `.env` wijzigen niet. Alle accounts staan daarna als niet gekoppeld op de statuspagina, tot een beheerder ze koppelt. De downgrade trekt de rechten in en verwijdert de kolom: de koppelingen gaan verloren.

Na de update verwijdert de nachtelijke opschoning elke kijker die gekoppeld is aan een lid dat geen lid meer is. Direct na de upgrade is niemand gekoppeld, dus de eerste nacht verdwijnt er niemand; dat begint pas na het koppelen op Gebruikers (**Lid koppelen**). Een beheerder met een oud-lid blijft staan en komt op de statuspagina. Terug naar 2.1.0 vraagt de downgrade van 0023.

Versie 2.2.1 heeft geen migratie. In `docker-compose.yml` is het pad van het tokenbestand nu `${API_TOKEN_BESTAND:-./secrets/api_token}`; laat `API_TOKEN_BESTAND` leeg, dan verandert er niets. `.env` wijzigt niet. Terug naar 2.2.0 kan zonder downgrade van de database.

Versie 2.2.2 heeft geen migratie en wijzigt `.env` niet; in `docker-compose.yml` verandert alleen een opmerking. Alleen het image van de integratiecontainer verandert van gedrag. Terug naar 2.2.1 kan zonder downgrade van de database.

Versie 2.3.0 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Alleen het image van de app verandert. Terug naar 2.2.2 kan zonder downgrade van de database.

Versie 2.4.0 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Alleen het image van de app verandert. Terug naar 2.3.0 kan zonder downgrade van de database.

Versie 2.5.0 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Alleen het image van de app verandert. Terug naar 2.4.0 kan zonder downgrade van de database.

Versie 2.6.0 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Alleen het image van de app verandert. Terug naar 2.5.0 kan zonder downgrade van de database.

Versie 2.6.1 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Beide images veranderen: de app door de herstelling in de sessie, beide door een beveiligingsupdate van `libzstd1`. Het voorbeeld `voorbeelden/traefik/compose.yml` heeft een nieuwe digest voor dezelfde Traefik v3.7.17; wie dat voorbeeld volgt, haalt het image opnieuw op. Terug naar 2.6.0 kan zonder downgrade van de database.

Versie 2.6.2 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Alleen de app verandert inhoudelijk (de markering in het menu); het image van de integratie is opnieuw gebouwd zonder wijziging in `integratie/`. Terug naar 2.6.1 kan zonder downgrade van de database.

Versie 2.7.0 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. De images zijn opnieuw gebouwd zonder wijziging in `app/` of `integratie/`. Nieuw is het optionele vangnet hieronder. Terug naar 2.6.2 kan zonder downgrade van de database.

Versie 2.7.1 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Het image van de integratie verandert (een 503 van het vangnet telt als tijdelijk); het image van de app is opnieuw gebouwd zonder wijziging in `app/`. Het voorbeeld `voorbeelden/traefik/compose.yml` noemt Traefik v3.7.18; draai je die stack, werk dan ook de Traefik daarin bij naar die versie. Terug naar 2.7.0 kan zonder downgrade van de database.

Versie 2.7.2 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Het image van de integratie verandert (de wachttijd na een fout rond zomer- en wintertijd); het image van de app is opnieuw gebouwd zonder wijziging in `app/`. Terug naar 2.7.1 kan zonder downgrade van de database.

Versie 2.7.3 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Het image van de app verandert (de ledenimport weigert een losse surrogaat in de naam); het image van de integratie is opnieuw gebouwd met alleen ingekort commentaar. Terug naar 2.7.2 kan zonder downgrade van de database.

Versie 2.7.4 bevat migratie 0024. Die geeft `botenloods_web` en `botenloods_taken` het recht `UPDATE` op alleen de kolom `id` van `lid`, nodig voor een rij-slot op het lid (#44, #495); de applicatie schrijft die kolom nooit. `docker-compose.yml` wijzigt niet. Controleer vóór de update `.env`: `APP_OMGEVING` moet `productie`, `ontwikkeling` of `test` zijn en `PROXY_HOPS` een geheel getal van 0 of hoger, anders start de applicatie niet (#491). Het image van de app verandert; het image van de integratie is opnieuw gebouwd zonder wijziging in `integratie/`. De downgrade van 0024 trekt alleen dat kolomrecht in.

Versie 2.7.5 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Het image van de app verandert (ledenimport en bezettingsimport); het image van de integratie is opnieuw gebouwd zonder wijziging in `integratie/`. Terug naar 2.7.4 kan zonder downgrade van de database. Een ledennaam met een onzichtbaar teken wordt bij de eerstvolgende ledenimport opgeschoond.

Versie 2.7.6 heeft geen migratie en wijzigt `.env` en `docker-compose.yml` niet. Het image van de app verandert (controle op onzichtbare tekens in namen, log van uitnodigingen); het image van de integratie is opnieuw gebouwd zonder wijziging in `integratie/`. Terug naar 2.7.5 kan zonder downgrade van de database. Een naam die al is opgeslagen met een onzichtbaar teken blijft staan; bij opnieuw opslaan vraagt het scherm om een naam zonder dat teken.

Versie 2.7.8 heeft geen migratie, maar vraagt een nieuwe variabele in `.env` en wijzigt `docker-compose.yml` (issue #524). `api` weigert nu elk verzoek dat niet via Traefik komt, met 404, en Traefik zet daarvoor de kop `X-Botenloods-Proxy` met een geheim. Zet vóór de update `API_PROXY_GEHEIM` in `.env` (minstens 32 tekens, bijvoorbeeld uit `python3 -c 'import secrets;print(secrets.token_urlsafe(32))'`) en haal `docker-compose.yml` en, als je `compose.api-extern.yml` gebruikt, dat bestand opnieuw op bij de tag. Zonder de variabele start compose `api` niet en blijft de API weg. Een verzoek dat Traefik overslaat, zoals een eigen script in een container op `achterkant`, krijgt na de update 404; de integratiecontainer en elke koppeling via Traefik werken zoals voorheen. Terug naar 2.7.7 kan zonder downgrade van de database; de variabele mag dan blijven staan. Versie 2.7.8 zet daarnaast alleen TLS 1.3 aan, met hybride sleuteluitwisseling (`X25519MLKEM768`, daarna `X25519`, `CurveP256`, `CurveP384`; issue #545). De routers op `websecure` verwijzen met `tls.options=modern@file` naar een TLS-optie die in de file provider van Traefik moet staan. **Wie een gedeelde Traefik beheert, voegt die optie toe vóór de update:** neem `voorbeelden/traefik/tls.yml` over, zet `--providers.file.filename=<pad naar dat bestand>` op Traefik en mount het bestand. Heeft de gedeelde Traefik al een file provider (`filename` of `directory`), zet de optie dan in dat bestand of die map. Zonder de optie sluit Traefik elke verbinding op `DOMEIN` en is de site weg tot hij er staat. Een client met alleen TLS 1.2 kan na de update niet meer verbinden. Draai je het vangnet, haal dan ook `vangnet/compose.yml` opnieuw op en start het opnieuw: zijn router krijgt dezelfde optie, anders past Traefik voor het hele domein de standaardopties toe (en is TLS 1.2 weer toegestaan). Controleer daarna met de commando's onder "TLS controleren" in de installatiehandleiding; alleen zo vangt `-tls1_2` een vergeten vangnet. Bestaat de naam `modern` al in de gedeelde Traefik, controleer dan dat die optie gelijk is aan `tls.yml`. Bij een terugkeer naar 2.7.7 mag de optie blijven staan.

Versie 2.7.7 bevat migraties 0025 en 0026 en wijzigt `.env` en `docker-compose.yml` niet. Migratie 0025 maakt de naam van een bootsoort uniek zonder op hoofdletters te letten. Staan er al twee bootsoorten die alleen in hoofdletters verschillen, dan stopt de migratie met hun namen in de melding en start de applicatie niet; hernoem of verwijder er dan eerst één in de vorige versie. Migratie 0026 voegt de tabel `gebruikte_challenge` toe voor de eenmalige passkey-challenge. Wie op het moment van de update halverwege een passkey-inlog is, moet die opnieuw starten. Het image van de app verandert; het image van de integratie is opnieuw gebouwd zonder wijziging in `integratie/`. Terug naar 2.7.6 vraagt eerst, nog met de images van 2.7.7, `docker compose run --rm migrate alembic downgrade 0024`: dat verwijdert de tabel en zet de oude unieke sleutel terug. Het image van 2.7.6 kent migraties 0025 en 0026 niet.

Het vangnet (nieuw in 2.7.0, `vangnet/compose.yml` naast `.env`, zie installatie) is een aparte stack met één dienst, `vangnet`. Het is optioneel en wijzigt `docker-compose.yml` en `.env` niet. De stack van de botenloods herstart het niet: bij een update van de botenloods blijft het vangnet staan en vangt het de verzoeken op terwijl `web` en `api` opstarten. Het image staat op een digest. Een nieuwe digest in het voorbeeld haal je op met `docker compose --env-file .env -f vangnet/compose.yml pull` en `up -d`. Zie [installatie](installatie.md#vangnet).

## Tokens

- Beheerders maken, wijzigen en trekken tokens in op het scherm Tokens (`/tokens`), ook persoonlijke tokens; zie de handleiding. Een kijker heeft geen tokens: wordt een account kijker, dan vervallen zijn persoonlijke tokens en weigert de API ze, met dezelfde 401 als bij een geblokkeerde eigenaar.
- Maken met de CLI: `docker compose exec web flask token robot <naam> --recht leden:importeren --recht bootaantallen:lezen`. Het token verschijnt één keer. Zonder `--whitelist` geldt `KOPPELNET`, zonder `--dagen` 365 dagen, hooguit 1095. Een reeks breder dan /8 (IPv4) of /32 (IPv6) weigert de CLI.
- Vernieuwen: een nieuw token onder een andere naam maken, in `secrets/api_token` zetten en daarna het oude intrekken.
- Intrekken: `docker compose exec web flask token intrekken <naam>`.
- API uitzetten: `API_INGESCHAKELD=false` in `.env` en `docker compose up -d api web`.
- De statuspagina (`/status`) waarschuwt 31 dagen voordat een token verloopt, met naam en vervaldatum, en toont per robottoken de laatste aanroep. Ze waarschuwt ook voor beheerders van wie het gekoppelde lid oud-lid is en voor gebruikers zonder gekoppeld lid, elk met het aantal en de gebruikersnamen (`/status.json`: `beheerders_oud_lid` en `niet_gekoppeld`). Geblokkeerde accounts tellen mee. Een account dat bewust aan geen lid hoort, zoals een account van de hosting, houdt de status op waarschuwing.

## Logs

Elke dienst schrijft naar stdout: `docker compose logs <dienst>`. `web` en `api` schrijven per verzoek één toegangsregel, met adres, tijd, methode, pad, status en bytes:

```
10.203.0.4 [31/Oct/2026:18:25:46 +0100] "GET /api/v1/ik" 401 25
```

Het pad staat er zonder querystring, dus zonder zoektermen, en de code van een uitnodiging is vervangen door `/uitnodiging/...`. De healthcheck van Docker zelf staat er niet in.

Een weigering door Traefik, zoals een 429 van een rate limit of een 413 boven 3 MB op de API, komt in geen enkele log. De routers van de botenloods schrijven niets in de toegangslog van Traefik.

De toegangsregels bevatten IP-adressen. Bewaar de logs daarom niet langer dan nodig, en stem de bewaartermijn van logs en back-ups af op de termijn van 5 jaar voor gegevens van oud-leden.

## Bewaartermijn

De `worker` verwijdert elke dag na `OPSCHOON_TIJDSTIP` (standaard 04:00) de logregels van meer dan 5 jaar oud, eerst elke kijker van wie het gekoppelde lid oud-lid is (opzegdatum of datum uit de bron is vandaag of eerder; een beheerder blijft, ook een geblokkeerde kijker gaat weg), met een regel `beheerder.verwijderd` en de reden `oud-lid` in het technische log, en oud-leden van wie de opzegdatum meer dan 5 jaar geleden ligt, met hun boten en foto's en met de logregels die naar het oud-lid of zijn boten verwijzen (ook de regel `beheerder.verwijderd` van een kijker van dat lid). Zonder opzegdatum telt de datum waarop het lid uit de bron verdween. Een oud-lid met een boot op een plaats blijft staan. Loopt er op dat moment een import, dan probeert de opschoning het in de volgende ronde opnieuw, na 15 seconden. De worker gebruikt daarvoor de databaserol `botenloods_taken`, de enige rol die logregels mag verwijderen; op `beheerder` leest ze vier kolommen en mag ze verwijderen (migratie 0023). Een gekoppeld lid dat na 5 jaar wordt opgeschoond, wist de koppeling; het account blijft en staat dan als niet gekoppeld op de statuspagina. Mislukt de opschoning, dan staat dat met de foutklasse op de statuspagina en volgt de volgende dag een nieuwe poging. De uitkomst staat ook in het technische log als `opschoning.uitgevoerd`.

Back-ups vallen buiten de applicatie. Een back-up bevat verwijderde gegevens tot hij zelf wordt verwijderd; bewaar back-ups daarom niet langer dan nodig.
