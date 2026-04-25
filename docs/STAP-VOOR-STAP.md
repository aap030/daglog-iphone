# Daglog — wat jij nu letterlijk doet (stap voor stap)

Dit is de **uitgebreide** handleiding. De kortversie staat in de README; hier staan **alle knoppen en keuzes** die je in de praktijk nodig hebt.

---

## Wat je nodig hebt

- **Mac** met de map `daglog-iphone` (op jouw machine staat die onder `~/Projects/daglog-iphone` als je niets hebt verplaatst).
- **iPhone** (bijv. 5s met iOS 12.5.x) op hetzelfde **thuis-wifi** als de Mac *als je de betrouwbare route gebruikt* (zie onder).
- **Safari** op de iPhone (niet Chrome in-app, niet Facebook-intern; die blokkeren vaak “Zet op beginscherm”).

---

## Deel 1 — Eerste keer: de app op je iPhone krijgen

Je hebt **twee** gangbare manieren. **Aanrader op oudere iOS: manier A (wifi + Mac).** Manier B (zip / Bestanden) werkt ook, maar iOS 12 kan met `file://` soms lastiger doen over opslag in de browser.

---

### Manier A (aanrader) — Mac deelt de map, iPhone opent in Safari

Zo draait de app via `http://` in plaats van rechtstreeks vanaf een bestand. Dat is vaak **rustiger** voor de webapp en localStorage.

#### A1) Op de Mac: Terminal openen

1. Druk `Cmd + spatie` (Spotlight), typ **Terminal**, druk Enter.
2. Zet de Terminal in de map van het project. Plak één van deze regels (afhankelijk van waar de map staat) en druk Enter:
  ```bash
   cd /Users/jup/Projects/daglog-iphone
  ```
   Werkt die pad niet, zoek in Finder naar de map `daglog-iphone`, open die map, **sleep de map-icoon** in het Terminal-venster: er verschijnt dan vanzelf het juiste pad na `cd`  (let op de spatie na `cd`).

#### A2) Een eenvoudige webserver starten

In hetzelfde Terminal-venster, plak:

```bash
python3 -m http.server 8765
```

- Je ziet iets als: `Serving HTTP on ... port 8765`.
- **Laat dit venster open** zolang je de iPhone erbij wilt gebruiken. Wil je stoppen: in dat venster `Ctrl + C` (of de Terminal sluiten).

#### A3) Het IP-adres van je Mac achterhalen

De iPhone moet weten *waar* de Mac in het netwerk heet. Kies **één** van deze manieren:

**Optie 1 — Systeeminstellingen (macOS Ventura en nieuwer):**  
*Systeeminstellingen* → *Netwerk* → je actieve verbinding (wifi) → daar staat het **IP-adres** (bijv. `192.168.1.42`).

**Optie 2 — Terminal, commando `ipconfig`:**

```bash
ipconfig getifaddr en0
```

- Vaak geeft dat je wifi-IP. Als `en0` niets geeft, probeer `en1` of in Terminal **Wifi**-details onder *System Information* kijken.

Schrijf dat getal op, bijvoorbeeld: **192.168.1.42** (jouw getal is anders).

#### A4) Zelf op de Mac even testen (optioneel, maar handig)

Open **Safari of een browser** op de Mac, ga naar:

`http://127.0.0.1:8765`

- Je zou de Daglog-pagina moeten zien. Zo niet: controleer of het Terminal-commando van stap A2 nog draait.

#### A5) Op de iPhone — verbonden met dezelfde wifi als de Mac

1. Zorg dat de iPhone **niet** alleen op 4G/5G zit, maar echt op hetzelfde wifinetwerk **als de Mac** (niet de gast-wifi, als die apart is, tenzij beide duidelijk mogen praten met elkaar; bij twijfel: thuis-SSID van de Mac).
2. Open **Safari** (grijze/kompas-app).
3. In de adresbalk tik je:
  `http://` *daarna het IP* `:` *8765*
   Concreet, als je IP `192.168.1.42` was:
   `http://192.168.1.42:8765`
4. Druk *Ga*. De Daglog-pagina moet laden.
5. Onderin Safari op het **deel-icoon** (rechthoek met pijl omhoog) → scroll tot **Zet op beginscherm** (soms onder “meer” of in het tweede menu op oude iOS) → kies **Toevoegen** of **Voeg toe**.
6. De app staat op je beginescherm, meestal als **Daglog** (of de titel die in de app staat). **Vanaf nu:** open de app vooral met dat **icoon** — dan draait hij het liefst consequent in dezelfde “webapp-”modus.

#### A6) Server weer uitzetten (als je klaar bent)

- Terug op de Mac, in het Terminal-venster waar de server draait: `Ctrl + C` om te stoppen.
- De beginescherm-**tile** op de iPhone blijft staan, maar wijst daarna nergens meer na totdat je de server weer start op dezelfde manier.

**Gevolg van deze manier:** Zolang de Mac-server niet draait, krijg je op de iPhone (via dat oude `http://192.168…`) geen pagina. Dat is normaal. Voor **on-the-go zonder Mac** heb je **manier B** of je zet de bestanden ooit op een vaste `https`/`http` URL thuis; dat is toekomstwerk.

---

### Manier B — zip naar de iPhone, alles in één map, `index.html` in Safari

Gebruik dit als je **niet** afhankelijk wilt zijn van de Mac in huis, of naast A.

#### B1) Op de Mac: het zip-pakket maken (als het nog niet bestaat of na wijzigingen)

In Terminal, in de map `daglog-iphone`:

```bash
cd /Users/jup/Projects/daglog-iphone
./pack-zip.sh
```

Er komt (of wordt vernieuwd) het bestand `**daglog-iphone.zip**` in diezelfde map.

#### B2) Zip op de iPhone krijgen

- **AirDrop:** in Finder, rechtsklik op `daglog-iphone.zip` → *Delen* → AirDrop naar iPhone, accepteren.
- **E-mail / Signal / etc.:** zip als bijlage naar jezelf, op de iPhone de bijlage openen.
- **Jouw “download-achterdeur” / eigen link:** zelfde idee: het bestand lokaal op de iPhone binnen krijgen.

#### B3) Uitpakken in Bestanden (Files)

1. Open de app **Bestanden** op de iPhone.
2. Tik op `daglog-iphone.zip` → *Decomprimeren* / *Uitpakken* / “Unzip” (tekst hangt van iOS af). Er ontstaat een map `**daglog-iphone`** (of vergelijkbaar) met daarin o.a.:
  - `index.html`  
  - `style.css`  
  - `app.js`  
  - `manifest.json`  
  - `app-icon-180.png`  
  - `docs/…` (uitleg; mag blijven)
3. **Controleer:** staan al die bestanden in **dezelfde** map? Goed. Alleen `index.html` los kopiëren = **fout** (geen stijl, geen app-logica).

#### B4) Openen in Safari

1. In **Bestanden**, lange druk op `**index.html`** (of open via preview → *Delen*), kies iets in de trant van *Openen in* → **Safari**.
2. Niet: “Open in” een willekeurige reader die geen webbrowser is; het moet **Safari** zijn (Apple’s blauw/kompas, afhankelijk van iOS-versie).

#### B5) Zet op beginscherm (zelfde als A5)

- Deel-icoon → **Zet op beginscherm** → bevestigen.
- Hetzelfde advies: **daarna** vooral de **tile** gebruiken, niet wisselend doolhof Safari ↔ tile voor dezelfde dag als je rare verschillen ziet (staat technisch in `docs/IOS12-SAFARI.md`).

#### B6) Icoon vernieuwd niet?

- Oude tegel verwijderen, opnieuw in Safari de pagina openen, opnieuw “Zet op beginscherm”.

---

## Deel 2 — Hoe je de app elke dag gebruikt

1. **Open** Daglog via het **beginscherm-icoon** (aanrader) of via Safari.
2. Bovenaan: kies of controleer de **datum** van “deze dag” (bijv. vandaag) — dat bepaalt in welk “logbestand” (op de telefoon) je schrijft.
3. Vul bij **bezigheid** in wat net klaar was sinds de vorige eindtijd in jouw werkelijkheid; dat is *jouw* korte omschrijving.
4. Tijd:
  - Tik **Tijd = nu** om de huidige klok te pakken, **of**
  - stel in het tijdveld de juiste eindtijd in als je bewust achteraf iets toevoegt.
5. Tik **Toevoegen aan vandaag** (of sluit de invoer op de manier die in de app aangeeft — Enter in het veld kan in veel gevallen de regel toevoegen, afhankelijk van toetsenbord en iOS).
6. Herhaal gedurende de dag.
7. Onder aan de pagina: in het **export-veld** zie je de hele dag als tekst. Tik **Kopieer tekst** (op iOS 12 valt de app soms terug op “alles geselecteerd kopiëren” — lees de melding; zo niet, tik **Alles selecteren in veld** en *Kopieer* in het plakbord van iOS).
8. Plak in **Notities** op de iPhone, of in een e-mail/Telegram naar jezelf, of wacht tot je de Mac pakt en **merge** de tekst in je grote dagenbestand (laptopdeel) zoals je nu al deed.
9. Vink **Bewaar deze tekst in de lijst met bekende bezigheden** aan/uit: aan = de volgende keer suggesties (autocomplete) bij de eerste letters.
10. Eerste regel (vaak iets met “wakker”) telt in je rekenkamer op de Mac straks vaak **zonder** duur — dat hoort bij jouw oorspronkelijke afspraak, niet iets dat deze app oplost.

---

## Deel 3 — Naar de Mac (samenvoegen en verderrekenen)

- Daglog geeft **platte tekst**; jouw toekomstige Mac-**reken**tool of `tijdsblokken_tool.py` verwachten waarschijnlijk dezelfde stijl regels: eerst regel = datum, daarna `tijd bezigheid` per regel.
- **Jij** plakt/merge in je langere notitie, voegt laptop-fragmenten toe, corrigeert rare tijden, stopt dat in één dagnbestand, en draait daar de Python- of nieuwe pijp op.

Geen automatisering daarvan in dit iPhone-bouwsel — bewust.

---

## Probleemoplossing in één oogopslag


| Probleem                                    | Meest waarschijnlijk oplossing                                                                                                                                |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Witte/lege pagina (manier A)                | Mac: zit `python3 -m http.server 8765` nog aan? Juiste `http://IP:8765`? Zelfde wifi?                                                                         |
| Geen stijl, alleen rommel-ttekst (manier B) | Niet alles in één map, of `style.css` mist — zip opnieuw uitpakken, 5 bestanden in één map.                                                                   |
| Geen “Zet op beginscherm”                   | Niet in Safari, of in een in-app browser: **echte Safari** gebruiken.                                                                                         |
| “Kopieer” doet niks                         | Dan “Alles selecteren” en handmatig *Kopieer*; op iOS 12 normaal.                                                                                             |
| Data weg / leeg                             | Websitegegevens gewist, andere opslag, of wissel tussen tile en Safari: zie `IOS12-SAFARI.md`. **Back-up = regelmatig de exporttekst** ergens anders plakken. |
| Ikonen oude beeld                           | Oude tegel wissen, `index.html` weer in Safari, opnieuw toevoegen.                                                                                            |


---

## Snel: wat je dus in volgorde doet (kort overzicht)

1. (Manier A) `cd` naar `daglog-iphone` → `python3 -m http.server 8765`
2. iPhone → Safari → `http://<mac-ip>:8765`
3. Zet op beginscherm
4. Dag inloggen, onderaan kopiëren, naar Notities of Mac-tekst

**of**

1. (Manier B) `pack-zip.sh` → zip naar iPhone → uitpakken → `index.html` in Safari
2. Zet op beginscherm
3. zelfde gebruik

---

Als iets in jouw concrete situatie wijkt (bijv. Alleen 4G, of geen wifi thuis), beschrijf dat dan apart; dan is de “beste route” (host op een vaste binnen-URL, of toch B met Bestanden) een tweede stappenplan.