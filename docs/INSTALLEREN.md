# Daglog installeren (iPhone) — stappenplan + ruimte

## Hoeveel ruimte vrijmaken? (schatting)


| Onderdeel                                                                 | Grootte (indicatie)                                                                                                        |
| ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Zelfde app** (zonder `docs/`, zonder `README` — alleen wat echt draait) | ongeveer **0,2 MB** (200 KB) — `index.html`, `style.css`, `app.js`, `manifest.json`, `app-icon-180.png`                    |
| **Hele projectmap** incl. uitleg in `docs/`, `README`                     | ongeveer **0,25–0,3 MB** (250–300 KB) op schijf                                                                            |
| **Zip** `daglog-iphone.zip` (als je die alleen even opslaat)              | ongeveer **0,05–0,06 MB** (50–60 KB)                                                                                       |
| **Lokale webdata** (regels, bekende bezigheden in Safari)                 | meestal **< 1 MB** zelfs na lang gebruik; alleen als je extreem veel dagen vult, blijf je ruim **onder een paar MB**       |
| **Exportbestanden** (`.txt` per dag)                                      | typisch enkele **KB per dag**; 1000 dagen aan lange logs zou ruwweg **< 5–10 MB** kunnen zijn — in de praktijk vaak minder |


**Praktisch advies:** je hebt **geen aparte “Daglog-partitie”** nodig. **5–20 MB** comfortabel vrij is meer dan genoeg voor de app + jaren aan tekst + marge. Jij gaf zelf **~1 GB** vrij; dat is **veel** ruimer dan wat dit ooit nodig heeft.

---

## Hoe je dit doet, in gewone taal (wat gebeurt er eigenlijk?)

Je installeert **géén app uit de App Store**. Je hebt straks **een map** op de iPhone (in de app *Bestanden*) met een paar bestanden, waaronder `index.html`. De programma’s *Safari* opent dat bestand en toont onze knoppen en lijst. Daarna **koppel** je die pagina aan je **beginscherm** (zo maak je een snelkoppeling, net een app-icoon). Alles draait **op je telefoon**; geen dure of doorlopende abonnementen, geen server die je 24/7 op je laptop draait.

- **Eerst:** de map (of zip) op de iPhone krijgen, uitpakken als het een zip is.  
- **Daarna:** `index.html` in **Safari** openen, niet in een vage voorbeeldweergave.  
- **Als laatst:** in Safari *Delen* → *Zet op beginscherm*, zodat je straks**met één tik** teruggaat.

Als iets anders oogt omdat je iOS-versie andere woorden toont, zoek dezelfde *bedoeling* (Uitpakken, Delen, Zet op beginscherm, Safari).

---

## Voor je begint (één minuut)

- Zet op de **Mac** in de map `daglog-iphone` (als je die nog hebt) het zip-pakket klaar:
  ```bash
  cd /Users/jup/Projects/daglog-iphone
  ./pack-zip.sh
  ```
  Bestand: **`daglog-iphone.zip`** in dezelfde map.  
- Of neem de **hele map** mee (USB, AirDrop de map) — zolang **alle bestanden in één map** blijven staan.

**Op de iPhone** heb je nodig: de app **Bestanden** (standaard op iOS) en **Safari**.

### Op de Mac eerst: zip maken (als je dat nog niet hebt)

1. Open **Terminal** (Spatie+Cmd, typ *Terminal*).
2. Plak, Enter:
  `cd /Users/jup/Projects/daglog-iphone`
3. Plak, Enter:
  `./pack-zip.sh`
4. In **Finder**: ga naar *Documenten* of *Gebruiker* → *Projects* → *daglog-iphone*. Daar ligt dan `**daglog-iphone.zip`**. (Of: in Terminal stond na het commando al een regel *Aangemaakt: …* — dat is hetzelfde bestand.)
5. *Alternatief zonder zip:* sleep in Finder de hele map `**daglog-iphone*`* naar de iPhone of naar iCloud — dan hoef je verderop geen zip uit te pakken, alleen wél in die ene map blijven.

---

## Stappenplan: installeren en klaar voor gebruik

### Stap 1 — Bestanden op de iPhone krijgen

Kies **één** manier en volg de onderstaande “zo doe je het”-details.

#### A. AirDrop (als Mac en iPhone dichtbij, allebei aan)

1. **Mac:** in Finder, zoek `daglog-iphone.zip` (in de map `daglog-iphone` op de schijf).
2. **Rechtsklik** op de zip (of: bestand geselecteerd, menu *Archief* / *Deel* — hangt van macOS af) → kies iets in de richting van **Delen** of **Rechtsklik** → *Delen*
3. Kies **AirDrop** en wacht tot je **iPhone** in de lijst komt. Tik die.
4. **iPhone:** melding *Accepteren* → kies meestal **Alleen opslaan** of **Openen in Bestanden** (tekst wisselt) → kies **iCloud Drive** of **Op mijn iPhone** (in het Engels: *On My iPhone*)
5. Tipp: maak een **nieuwe map** in Bestanden, bijv. **Daglog** — bewaar de zip daar, dan vind je alles straks terug.
6. *Let op AirDrop op de iPhone:* in *Instellingen* → *Algemeen* → *AirDrop* (of in het *Bedieningspaneel*): *Zet AirDrop op Aan* of *Alleen contacten* — anders ziet de Mac de telefoon soms niet.

#### B. E-mail (zonder AirDrop, of thuis in je eigen inbox)

1. **Mac:** mail `daglog-iphone.zip` naar jezelf als bijlage (of via een dienst waar je inlogt op beide toestellen).
2. **iPhone:** open de mail, tik de **bijlage** langer aan, of opent hem → kies **Deel** of **Bewaar in bestanden** / *Opslaan in Bestanden*
3. Kies de map *Daglog* of *iCloud Drive* → *Opslaan*
4. Ga verder met stap 2 hieronder (uitpakken).

#### C. iCloud (map staat al op beide toestellen)

1. **Mac:** open een Finder-venster met **iCloud Drive** in de zijbalk. Sleep de **map** `daglog-iphone` (zonder per se te zippen) in iCloud Drive, bijv. rechtstreeks, of in een submap.
2. Wacht kort tot iCloud sync klaar is (wolk-icoon op de iPhone wanneer alles binnen is).
3. **iPhone:** open de app **Bestanden** (icoon, vaak in een *Productiviteit*-map) → *iCloud Drive* → **tik de map** `daglog-iphone` open.
4. **Geen zip nodig** dan — spring naar **Stap 3** (index.html in Safari) als al je bestanden al in die map staan. Heb je alsnog een zip, eerst **Stap 2** doen.

### Stap 2 — Zip uitpakken (alleen als je een .zip hebt, niet als je al een vrije map hebt)

1. **Bestanden** openen (startscherm, of onderaan de zochtbalk: typ *bestanden*).
2. Ga naar de map waar `daglog-iphone.zip` ligt (bijv. *Daglog* in *iCloud* of *Op mijn iPhone*).
3. **Korte druk = openen in preview**; dat is vaak *niet* handig. **Lange druk** (vinger blijft even op de zip liggen) tot er een **menu** verschijnt → kies **Uitpakken** / *Unzip* / *Decomprimeren*. Soms: een tik opent een preview, zoek dan naar **Delen** of **Meer** en daarna *Uitpakken*.
4. Na het uitpakken: je ziet een **nieuwe map** (bijv. `daglog-iphone`). **Daar** moeten de losse bestanden in zitten, niet in de zip.
5. **Controle:** open die map en scroll tot je o.a. ziet: `index.html`, `style.css`, `app.js`, `manifest.json`, `app-icon-180.png` en (als je de zip van de Mac hebt) optioneel **`daglog-standalone.html`** — dezelfde app in **één** bestand, handig op oudere iOS wanneer de voorvertoning `index.html` niet alles goed meeneemt.
6. De map `docs/` is **alleen uitleg** (fijn om mee te lezen), **niet** strikt nodig.

### Stap 3 — Eerste keer: openen in Safari (belangrijk!)

1. Blijf in **Bestanden**, ga in de map staan **waar `index.html` in staat** (dus binnen de map `daglog-iphone`, niet één laag te hoog).
2. Tik op `index.html` (één korte tik). Soms toont de iPhone eerst **tekst in een voorbeeldscherm**; dan zoek de knop **Delen** of **openen in…** of rechtsboven **Gereed** / *Done*; of lange druk op het bestand: **Delen** → *Openen in* → **Safari**.
3. Jouw doel: de pagina **in Safari** — het **blauwe/witte** icoon, vaak *Safari* genoemd, **niet** Chrome, niet in-mail preview als die geen echt kladblok is. In Safari krijg je boven en onder de typische balk, en je ziet *Daglog* als titel, donkere achtergrond, en knoppen.

**Als Safari niet in de lijst staat:** tik op **Meer** (…), of *Copy to Safari*, of scroll in het deel-menu omlaag. Op oude iOS: *Open in* → *Safari* is een klassiek pad.

**Alleen voorvertoning, geen Safari?** (bovenaan *Gereed*, *3 van 5*) — dat is de **voorvertoning** van Bestanden, **geen** volle browser. Stijl en knoppen kunnen anders; je gegevens gaan in principe in **Safari** goed. Probeer in dezelfde map **`daglog-standalone.html`** te openen (één bestand, alles erin) en opnieuw **Delen**; of thuis kort in Safari: `http://<IP Mac>:8765` zodat je wél in echte Safari zit, daarna *Zet op beginscherm*.

### Stap 4 — Op het beginscherm (zoals een “echte” app)

1. Terwijl de Daglog-pagina in **Safari** goed in beeld is (met knop *Toevoegen* enz.): kijk **onderin** in Safari, vaak midden, voor het **Deel-icoon** (vierkant met pijl naar boven). *Niet* per se de pijl “terug”.
2. Tik op **Deel** → in het veld dat omhoog komt, **naar omlaag vegen in de bovenste horizontale rij** met iconen, of in de tweede lichtere sectie, tot je kiest: **Zet op beginscherm** of *Add to Home Screen* (Engels)
3. Soms is die optie in het tweede gedeelte, onderin lijst: tik **Zet op beginscherm**
4. Een kort bevestigingsrondje: titel is vaak *Daglog* — *Toevoegen* of *Add* aantikken.
5. Druk *Home* (cirkel onderaan de telefoon, of wuif omhoog): op je beginscherm zou **een nieuw icoontje** moeten staan, vaak met jouw plaatje `app-icon-180.png`
6. **Vanaf nu** Daglog meestal via **dat icoon** starten, niet wekenlang alleen weer helemaal via *Bestanden* (mag wel voor debuggen).

**Eerdere thuis-IP-tegel?** (een snelkoppeling die buiten huis niet werkte) — op het **beginscherm** icoontjes laten wiggelen (lang druk / bewerk-modus) → *x* op de **oude** *Daglog* → weg, zodat je de verkeerde niet aantikt. Gebruik de **nieuwe** tegel.

**Opmerking:** Een koppeling naar `http://192.168.…:8765` (Mac thuis) is iets anders dan Daglog via Bestanden + Safari + Zet op beginscherm. Die twee door elkaar houden geeft rommel; bedoeling is: **één duidelijke tegel** via deze installatie.

### Stap 5 — Eerste keer in de app

1. Open **Daglog** via het beginscherm-icoon.
2. Bovenaan de **datum** controleren (vandaag).
3. Een testregel: korte bezigheid → **Toevoegen aan vandaag**.
4. Onderaan: **Kopieer tekst** of **Download als .txt** proberen — dan weet je dat **export** werkt.

Klaar. **Geen installatie in de App Store**; dit is een **lokale webapp** in een map.

---

## Kort overzicht (5 regels)

1. Zip of map op de iPhone in **Bestanden** (liefst één map `Daglog` met alle bestanden).
2. **Uitpakken** als het een zip is.
3. `**index.html` → Openen in Safari**
4. **Deel → Zet op beginscherm**
5. Daglog vanaf het **icoon** openen; af en toe **.txt** of kopiëren voor de Mac.

Uitgebreidere uitleg over lokaal gebruik en op de Mac: [APP-OP-IPHONE-BESTANDEN.md](APP-OP-IPHONE-BESTANDEN.md) · oudere iOS: [IOS12-SAFARI.md](IOS12-SAFARI.md).