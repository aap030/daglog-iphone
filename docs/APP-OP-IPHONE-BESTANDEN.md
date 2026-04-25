# De app op de iPhone in Bestanden (zonder thuis-wifi, zonder server)

Dit is de **concrete hoofdbaan** als jij weinig op de iPhone zit, genoeg ruimte hebt, en de app **echt lokaal** wil — net als een eenvoudige offline spel-achtige workflow: alles in een map, geen permanente “website” in de cloud, geen draaiende Mac.

## Waarom dit logisch is (en waarom de uitleg eerst voorzichtiger was)

- De app is **klein** (honderden kilobyte tekst+plaatje), jouw dagen-exports zijn **kleine** `.txt`’s. Op een toestel met **~1 GB** vrij: ruim voldoende.
- Een “echte” native app in de App Store hadden we niet; een **webapp in een map** is wél alles lokaal, zolang je **niet** afhankelijk bent van een thuis-IP. Die voorzichtigheid eerder was vooral: **iOS 12** kan rondom `file://` en `localStorage` soms kieskeurig *zijn* — dus: één duidige gewoonte, dan is het in de praktijk voor jou wél stabiel.
- Thuis-IP is **fout** als *enige* plan voor “overal openen”. **Map op de telefoon (of in iCloud)** wél: dat is precies de bedoeling van jouw wens.

## Wat je fysiek op de iPhone hebt (één map)

Een map, bijvoorbeeld `Daglog` (naam vrije keuze), met **deze** vaste bestanden, **bij elkaar**:

- `index.html`  
- `style.css`  
- `app.js`  
- `manifest.json`  
- `app-icon-180.png`  

(De map `docs/` is uitleg; **niet** strikt nodig om te draaien, mag er wel in voor lezen in Bestanden / op de Mac.)

## Stap 1 — De map op de iPhone krijgen

- **Zip** van de Mac (`pack-zip.sh` of `daglog-iphone.zip`), zip naar de iPhone (AirDrop, e-mail, …), in **Bestanden** uitpakken, **alles in één map houden**.  
- **Of** dezelfde map in **iCloud Drive** neerzetten: op de iPhone in Bestanden komen bestanden in **iCloud** ook op de Mac in **Finder** onder iCloud — dan is “overhevelen naar de laptop” soms: **niet eens** — de map is **al** op beide kanten.

Kies: **iCloud = een plek, twee toestellen**, of “alleen op de iPhone” + later **AirDrop** of **Kabel / Finder-back-up** van de map/exports.

## Stap 2 — Eerste keer openen (beginscherm)

1. In **Bestanden** naar die map, tik op **`index.html`**.
2. **Openen in** → **Safari** (geen willekeurige viewer).
3. Onderin Safari: **Deel** (pijl) → **Zet op beginscherm**.
4. Vanaf dat moment: **open Daglog met dat icoon** (de gewoente die telt), niet wisselend met een al oude thuis-`192.168…`-tegel, die alleen thuis + laptop-server ooit werkte. Verwijder de oude tegel als die verwarring geeft.

Zo gebruik je de app **zonder thuis-wifi** en **zonder Mac aan**, vergelijkbaar met spelletjes zonder servertje — het zijn gewoon bestanden in je opslag, Safari toont de pagina.

## Stap 3 — Je dag naar de Mac (drie duidelijke manieren)

1. **In de app: “Download als .txt”** (knop) — geeft een bestand per gekozen **dag**, bv. `daglog-2026-04-25.txt`. Sla op in dezelfde iCloud-map of in **“On my iPhone”** → desgewenst later naar de Mac.  
2. **“Kopieer tekst”** — plak in Notities, mail, of in een leeg bestand in Bestanden.  
3. **Hele map in iCloud** — op de Mac: **Finder → iCloud Drive →zelfde map**; staan je `.txt`’s en (als je die zo handhaaft) alles in één keer **al** op schijf. Geen aparte “overzet-actie” behalve sync afwachten.

Voor grote bestanden: **AirDrop** van de iPhone (een `.txt` of de hele map) naar de Mac, als je bewust **buiten** iCloud blijft.

## Wat wél opletten (kort)

- **Nooit** alleen `index.html` los kopiëren: dan mist `app.js` / `app.css` en is het stuk.  
- **Bij iOS-versies die lastig doen** met “bestand in Safari” blijft **Kopieer** + notitie/bestand de gegarandeerde uitweg — daarom zitten beide in de app.

---

Samengevat: **wél** echt op de iPhone, **wél** zonder wifiafhankelijkheid, **wél** concrete overhevel-weg: **iCloud-map = sync**, of **Download .txt** / **Kopieer**, of **AirDrop**. Dat hadden we eerder mogen in één duidige zin bovenaan zetten; deze pagina is daarvoor de plek.
