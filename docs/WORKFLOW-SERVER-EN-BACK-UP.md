# Server op de Mac: wanneer nodig, en wat wél / niet gebeurt

De **hoofd-flow “app op mijn iPhone, geen laptop, geen thuis-IP”** hoort in **[APP-OP-IPHONE-BESTANDEN.md](APP-OP-IPHONE-BESTANDEN.md)**; onderstaand gaat over de *optionele* thuis-`http.server` op je Mac en export/back-up.

---

## Wat jij net beschrijft (kort en oké)

- **Geen** server 24/7: dat is onpraktisch, begrijpelijk.
- **Af en toe wél** `python3 -m http.server 8765` aanzetten: **prima** voor een **moment van overschakelen**: iPhone en Mac in hetzelfde wifinetwerk, dan pagina’s verversen of op de **Mac in de browser** dezelfde app openen (`http://192.168.2.8:8765` of lokaal `http://127.0.0.1:8765`).

Dit is een **gezonde** afspraak. Die server hoeft namelijk **niet** de hele dag te draaien.

---

## Iets belangrijks: wat de webserver wél en niet doet

De Python `http.server` op je laptop dient **alleen** de **bestanden uit de projectmap** (`index.html`, `app.js`, …) aan de browser. Dat is de **app** zelf.

- **Hij stuurt niet automatisch** de inhoud van je **ingevoerde dagen** van de iPhone naar de Mac. Die gegevens zitten in **Safari’s opslag** op de telefoon (localStorage), los van je laptop.
- Dus: **server aan** = handig om de app te **laden/verversen** over het netwerk, niet omdat er dan een onzichtbare “iPhone → Mac bestanden”-kabel ontstaat.

Kort: **back-up en import op de Mac** gaan vandaag de dag nog steeds over **tekst die jij bewust exporteert** (kopiëren) of later over eventuele uitbreidingen in dezelfde app.

---

## Werkvoorstel (past bij jouw ritme)

1. **Op de iPhone** (gedurende de dag, **geen** Mac-server nodig): regels in Daglog, zoals je nu al doet. Opgeslagen op de telefoon in de app.
2. **Af en toe** (wanneer jij tijd hebt, en **dan** de server 5 minuten aanzetten, of helemaal zonder server):
  - Onderaan: **Kopieer tekst** (hele dagnota).
  - Plak in iets dat **ook op je Mac** binnenkomt, bijv. **Notities met iCloud**, of een e-mail naar jezelf, of plak in een bestand in **iCloud Drive** vanaf de telefoon. Dan heb je op de **Mac meteen** een back-uptje zonder vaste server.
3. **Video / Python / Premiere later:** de Mac leest liefst vaste bestanden in een map (bijv. `dagen/2025-04-25.txt` of later CSV). Jij (of straks een script) plakt/merge de export in zo’n bestand. De **korte server** was alleen nuttig om **lokaal in de browser** of om dezelfde app-versie te testen, niet omdat die server zelf de data transporteert.
4. **Als je tóch de server aanzet** (om de app in Safari op de **Mac** te openen, of omdat je thuis wifinetwerk fijn vindt):
  - Op de Mac: `http://127.0.0.1:8765` —zelfde scherm, maar de **dagen** die op de iPhone in de app staan, **staan standaard niet in die browser** op de Mac, tenzij we later een gezamenlijke import/sync bouwen. **Data zit per apparaat/browser.**
  - Dus: voor de Mac-back-up telt alsnog: **kopiëren op de iPhone** of sync via notities/icloud.

---

## Samenvatting in één zin

- **Géén draaiende server = normaal.**
- **Soms server aanzetten = oké** (laden, testen, fijn in je workflow).
- **Dagen-data naar de Mac / naar je videotool = exporttekst of geplakt bestand,** niet automatisch “server aan en het vliegt mee” — zolang we geen extra upload- of syncstap inbouwen.

Als jij straks **één knop** wilt (“Download vandaag als .txt” op de telefoon) om direct een bestand in **Bestanden** of via **Delen** weg te schrijven, kan dat als kleine v1+ uitbreiding; zeg het dan even.