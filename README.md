# Daglog (iPhone / Safari)

Eerste opzet: lokaal een dagregistratie bijhouden met **eindtijden** en **bezigheden**, export als platte tekst voor de Mac (merge met laptop-notities, daarna reken- en videoscripts).

**→ Installatie op de iPhone + ruimte-schatting: [docs/INSTALLEREN.md](docs/INSTALLEREN.md)**  
**→ Uitgebreid letterlijk stappenplan: [docs/STAP-VOOR-STAP.md](docs/STAP-VOOR-STAP.md)**  
**→ Geen vaste server op de laptop nodig; af en toe server oké. Wat de server wél doet, en back-up naar de Mac: [docs/WORKFLOW-SERVER-EN-BACK-UP.md](docs/WORKFLOW-SERVER-EN-BACK-UP.md)**  
**→ App lokaal op de iPhone in Bestanden (zonder wifithee thuis, concrete overhevel-weg): [docs/APP-OP-IPHONE-BESTANDEN.md](docs/APP-OP-IPHONE-BESTANDEN.md)**  
**→ Ook: publieke `https://` of thuis-IP, uitleg: [docs/OPENEN-ELKE-PLEK.md](docs/OPENEN-ELKE-PLEK.md)**

**Oude iPhone (5s, iOS 12):** er is **geen** Apple-build “iOS 12.8.5”; de 5s eindigt op **iOS 12.5.8**. WebKit-quirks (beginscherm vs Safari, `file://`, kopiëren) staan in [docs/IOS12-SAFARI.md](docs/IOS12-SAFARI.md). De code is nagekeken op **geen** moderne-alleen-JS-taal (geen `const`/`let`/pijlen) en met **keyCode-fallbacks** voor toetsen. Echte test op jouw toestel blijft leidend.

## Wat het doet

- Per **dag** een lijst regels: `9:35 wakker` (tijd, spatie(s), bezigheid).
- **Eindtijd** standaard = nu, of stel in met de klok; knop *Tijd = nu*.
- **Bekende bezigheden**: worden bewaard op je telefoon, verschijnen in **autocomplete**; tik een suggestie om in te vullen.
- Vinkje: nieuwe bezigheid ook in die lijst (uit/aan).
- **Export** met datumregel bovenaan, kopieer-knop, of selecteer alles in het tekstveld.
- Alles in **localStorage** (lokaal in Safari op dit toestel). Geen server.
- **`daglog-standalone.html`**: zelfde app, **alles in één bestand** (regenereer met `./build-standalone.sh`) — handig op oudere iOS als *Bestanden* de losse `index.html` + `style.css` + `app.js` in de **voorvertoning** niet goed meeneemt. Houd `app-icon-180.png` in dezelfde map voor het begint-icoon.

## Als “app” op je iPhone (beginscherm, zonder App Store)

Dit is een **webapp** (html+css+js). Op iOS staat die op je beginscherm net als een app, als je één regel volgt: **alles in dezelfde map** + **openen in Safari** + **Zet op beginscherm**.

### A. Download vanaf internet (jij bepaalt de URL)

1. Op de Mac, in deze map, draai (eenmalig of na wijzigingen):
   ```bash
   ./pack-zip.sh
   ```
2. Zet `daglog-iphone.zip` **ergens** waar je iPhone met jouw “download-achterdeur” (of Safari) bij kan: eigen site, gedeelde link, of AirDrop de zip naar de telefoon.
3. Op de iPhone: **zip uitpakken** in **Bestanden** (tap houden → “Decomprimeren” / Unzip, of de ingebouwde zip-viewer) zodat je één map krijgt met o.a. `index.html`, `style.css`, `app.js`, `manifest.json`, `app-icon-180.png`.
4. **Open `index.html` in Safari** (niet in een in-app browser die geen “Zet op beginscherm” heeft): via Bestanden → *Open in* → **Safari**, of lange druk op `index.html` → *Delen* → *Safari*.
5. In Safari, tik **Deel** (vierkant met pijl) → **Zet op beginscherm** → bevestig.  
   Dan krijg je het **Daglog**-icoon (jouw 180×180 `app-icon-180.png`); de webapp opent **zonder adresbalk** (zo ver `apple-mobile-web-app` meewerkt op jouw iOS-versie).  
   **Nieuw icoon niet zichtbaar?** iOS cachet soms: verwijder de oude beginescherm-tile, open `index.html` weer in Safari en zet opnieuw op beginscherm.

**Belangrijk:** De vijf bestanden horen in **dezelfde map**; niet alleen `index.html` kopiëren, anders ontbreekt stijl en logica.

### B. Zonder zip (iCloud of kabel)

- Zet de hele map `daglog-iphone` in iCloud Drive / Overzetten en open `index.html` in Safari, daarna dezelfde stappen 5 (Zet op beginscherm).

### C. Lokaal op hetzelfde WiFi (vaak soepeler dan `file://`)

Op de Mac: `python3 -m http.server 8765` in deze map, op de iPhone in Safari: `http://<ip-van-je-mac>:8765` → *Zet op beginscherm*. (Dan laadt de app via http; sommige oudere iOS’en hebben daarmee minder rare `file://`-grensjes.)

Daarna: bezigheden toevoegen, onder aan **Kopieer tekst** voor de Mac, enz.

**Let op (oudere iOS, zoals 12 op een 5s):** alles draait in de browser; grote wijzigingen in Safari of “websitegegevens wissen” kunnen localStorage wissen. Maak dus geregeld een **kopiëexport** als back-up, of houdt een tekstversie in Notities in sync.

## Lokaal op de Mac proberen

In Terminal, in deze map:

```bash
cd /Users/jup/Projects/daglog-iphone && python3 -m http.server 8765
```

Open vervolgens `http://127.0.0.1:8765` in de browser. Zelfde interface.

## Niet in deze v1

- Geen koppeling met de Mac-videotool; export is bewust platte tekst.
- Geen iCloud- of app-backend; sync is: kopiëren/plakken/merge.
- Geen expliciete *placeholder* voor video’s: dat beheer je in het latere Mac-deel. De bezigheids-teksten kun je dezelfde houden als in je dataset aldaar.
