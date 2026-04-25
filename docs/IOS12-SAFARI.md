# iOS 12 (incl. 12.5.8) en Safari / webapp

**Versie-naam:** er is **geen iOS 12.8.5** in Apple’s 12.x-lijn voor o.a. de iPhone 5s. De laatste build voor die toestellen is doorgaans **iOS 12.5.8** (security/certificaatlijn). Als je “12.8.5” bedoelde, lees verder alsof het **iOS 12.5.x** is — dezelfde generatie WebKit.

Dit bestand is geen apparaatgarantie: we hebben **geen fysieke 5s** in CI; de app is bewust **ES5-achtig** (geen `const`/`let`/pijlfuncties) en zonder build-stap, zodat **Safari op iOS 12** de kans krijgt. Test altijd op jouw toestel.

## Wat wél goed zou moeten

- `localStorage` (ongeveer 5 MB) voor bekende bezigheden en dagen
- `input type="date"` en `type="time"` (iOS kiest zelf wiel-UI)
- Eenvoudige DOM, `addEventListener`, `classList`, `JSON`
- Kopiëren via **selectie +** `document.execCommand("copy")` (fallback als `navigator.clipboard` ontbreekt; op iOS 12 is die API meestal **niet** beschikbaar in de praktijk)

## Bekende wrangen (quirks)

### 1) Beginscherm-webapp ≠ dezelfde “browser” als Safari

Een pagina die je via **Zet op beginscherm** opent, draait als **aparte webapp-shell**. In de praktijk:

- **localStorage in-kern** deelt dezelfde oorsprong, maar in-memory-gedrag kan **afwijken**: wissel niet fris tussen “in Safari getypt” en “in de tile” zonder te weten welke jij als waarheid neemt. Kies **één** manier (bijv. alleen de beginescherm-tile) om verwarring te vermijden.
- Soms moet je **Safari helemaal afsluiten** (app switcher) om wijzigingen van de andere “modus” te zien. Dit is oud en irritant, maar lang gedocumenteerd in WebKit-discussies.

**Advies:** Daglog **alleen** via je beginescherm-icoon gebruiken, of **alleen** in Safari — niet beide door elkaar voor dezelfde dataverwachting.

### 2) `file://` vs `http://` of `https://`

`index.html` rechtstreeks vanuit **Bestanden** openen levert soms een **`file://`-**URL. WebKit beperkt dan dingen (o.a. soepel localStorage, soms CORS-achtig gedrag). **Aanrader op iOS 12:** de app via **`http://` op je Mac** in hetzelfde WiFi (zie README) of een **eigen `https://` host** (zelfs een simpele server thuis) — daarna “Zet op beginscherm”.

### 3) “Progressive” functies

- **Web App Manifest** (`manifest.json`) ondersteunt Apple in latere iOS-versies beter; op **iOS 12** is het **niet** leidend. Wat telt, zijn vooral:  
  `meta name="apple-mobile-web-app-capable"`, `apple-mobile-web-app-title`, `link rel="apple-touch-icon"`.
- **Service workers** (offline cache) zijn op iOS 12 **niet** nuttig voor onze use-case; we gebruiken ze niet.

### 4) Webapp opnieuw opstarten

Beginescherm-apps worden vaak **elke keer opnieuw opgebouwd** (geen echte “achtergrond” zoals native apps). Dat is normaal; je data zit in **localStorage** op schijf.

### 5) Kopiëren

Op iOS 12 blijf je soms op **“selecteer alles in het vak + Kopiëren**” aangewezen. De knop *Kopieer tekst* roept eerst `navigator.clipboard` aan als die bestaat; anders de **oude** select+`execCommand("copy")`-route.

### 6) Ondersteuning `ev.key`

Oudere WebKit-versies stuurden soms **geen** `key` door op alle toetsen. In `app.js` zit daarom **fallback op `keyCode`/`which`** (Enter/space) voor de suggestielijst en toevoegen.

### 7) Veilige rand (safe area) onderaan

Oudere iOS gebruikte `constant(safe-area-inset-*)` vóór `env(...)`. In `style.css` staan beide varianten zodat de bodem-opvulling op oudere toestellen met home-indicator geen rare overlap geeft (op een 5s is het effect meestal nul).

### 8) Voorvertoning in Bestanden vs Safari (en `daglog-standalone.html`)

Tik je op `index.html` in **Bestanden**, opent iOS vaak de **voorvertoning** (bovenaan *Gereed*, soms *3 van 5*). Dat is **geen** volledige **Safari**-modus: stijl en JavaScript kunnen anders omlopen dan bedoeld, en *Openen in Safari* ontbreekt soms in het deel-menu.

- **Wens:** in de app **Safari** openen, daarna *Zet op beginscherm*.  
- **Moeilijk op jouw toestel?** Plaats naast de losse bestanden (of ervan in de plaats) het bestand **`daglog-standalone.html`**: alles in **één** bestand, minder kans op missende `style.css`/`app.js` in de file-loader. Open **die** in de voorvertoning of probeer *Delen* → Safari. Voor het **icoontje** op het begint blijft `app-icon-180.png` in dezelfde map handig.  
- `index.html` + `style.css` + `app.js` en `daglog-standalone.html` hebben **eigen** web-“adres” in Safari: **aparte** `localStorage`; kies in de praktijk **één** hiervan om te werken, of exporteer/merge handmatig.

Zie verder: [INSTALLEREN.md](INSTALLEREN.md).

## Samenvatting

| Onderwerp | Aanbeveling |
|-----------|-------------|
| Betrouwbaarste data | Lokaal `http://` of `https://` i.p.v. `file://` |
| Eén “modus” | Alleen tile **of** alleen Safari |
| Back-up | Geregeld **export kopiëren** (geen enkel apparaat is immuun voor opslagruimte of “gegevens wissen”) |
| iOS-versie | 5s eindigt op **12.5.8**, niet 12.8.5 |

Als iets op jouw 5s toch breekt, noteer **URL-vorm** (`file` vs `http`) en of je vanaf de **beginescherm-tile** of **Safari** start — dat zijn de eerste diagnostische vragen.
