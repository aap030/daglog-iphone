# De app overal kunnen openen (niet afhankelijk van je laptop thuis)

**Eerst checken:** Wil je alles op de iPhone, geen cloud-server, wél in Bestanden, zoals we nu concreet hebben neergezet: **[APP-OP-IPHONE-BESTANDEN.md](APP-OP-IPHONE-BESTANDEN.md)**. De pagina hieronder is vooral voor wie **thuis-IP** (`192.168.…:8765`) ooit zette, of eens een vaste `https://` overweegt.

---

## Waarom je thuis-IP wél in de trein stukloopt

Een begintegel of bladwijzer naar `http://192.168.2.8:8765` wijst naar de **webserver op je Mac** in je **huis-wifi**. Die laptop is **dichtgeklapt** of **niet in hetzelfde netwerk** = die computer is voor je telefoon **onbereikbaar** op internet. Dan kan Safari de pagina niet laden, **ongeacht** of je “Daglog” mooi op het beginescherm hebt staan. Dat is geen bug; zo werkt thuis-IP + laptop-server.

Daglog in de browser: **jouw ingevoerde dagen** staan in **Safari’s webopslag (localStorage)** per **oorsprong** (eigenlijk: per *adres* en *veilige manier* waarop de site geladen werd). Dus: wat jij in die modus hebt staan, blijft lokaal op de telefoon, maar de **kopp** om de zelfde app-versie te *openen* heb je wél strak nodig.

**Conclusie:** Wil je *openen* ver weg, zonder laptop, dan moet die open-kopp **ergens anders draaien** dan `192.168.…:8765` op je dichte laptop, óf de app **vanaf de telefoon zelf** al volledig geladen zijn (moeilijk betrouwbaar op oudere iOS tenzij je echt bewust offline bouwt). Meestal kies men daarom 1 van onderstaande vaste oplossingen.

---

## Optie 1 (aanrader, één “echte” URL, laptop nooit nodig)

**Publiceer** de inhoud van de map (dezelfde bestanden als in de zip) op een vaste, **publiek bereikbaar** `https://…` adres, bijvoorbeeld:

- **GitHub Pages** (gratis, simpel: repository → Settings → Pages → branch `main` en map `/` of `docs/`)
- of **Netlify** / **Cloudflare Pages** (zelfde idee: “statische site” = alleen onze `html`/`css`/`js`)

Dan op de iPhone:

1. Open in **Safari** (een keer op 4G thuis, maakt niet uit) jouw vaste link, bijv.  
   `https://<jouwnaam>.github.io/daglog-iphone/` (exacte pad kies je in GitHub; het moet `index.html` in de wortel hebben of in een submap in overeenstemming met Pages).
2. **Deel** → **Zet op beginscherm** (zelfde als vroeger).
3. De tegel wijst nu naar **internet-HTTPS** — dus **dichtgeklapte laptop, andere stad, trein: oké** zolang je (even) data hebt.

**Let op (belangrijk):** de **opslag van je dagen (localStorage)** hoornt bij *dit* vaste `https://…` adres, niet bij je oude thuis-`http://192.168…` tegel. Als je eerst op thuis-IP hebt getypt, zit die data in **een andere** “koker” dan de nieuwe GitHub-tegel. Niet gevaarlijk, maar: **kies of je dingen overschiet** of alleen in de ene of de andere koker verdergaat, of plak de export eens in de “nieuwe” kant als overzet.

Een stappenplan in detail kan apart; vraag als je wilt “GitHub Pages stap voor stap”, dan sluiten we die aan in dit project.

---

## Optie 2: Alles op de iPhone in Bestanden, geen “server” op aarde

- Zet de **uitgepakte** map of zip-inhoud in **iCloud Drive** of **On my iPhone**, **alle bestanden in één map** met `index.html` erbij.
- **Open** `index.html` via de app **Bestanden** → *Openen in* → **Safari**.
- **Zet op beginscherm** vanaf **die** pagina (dus **niet** de oude 192.168-tile als je offline wilt; die moet wijzen naar de `file://` / iCloud-versie, afhankelijk van hoe iOS dat vastlegt).

Dit is **géén** laptop, maar: gedrag (cache, of localStorage) kan op **iOS 12** wisselend zijn ten opzichte van `https://`. Bovendien: als iOS de “oorsprong” tóch wijzigt, kan het voelen alsof de data in een **andere** koker stond. Bovenstaande `https` op GitHub is **voorspelbaarder** voor “overal op dezelfde manier”.

---

## Praktische keuze in één lijn

| Situatie | Aanrader |
|----------|----------|
| Wil je in de bus, zonder thuis, zonder zorgen, **Daglog openen**? | Eén **vaste** `https://` (bijv. GitHub Pages) + beginscherm-tegel daarvan. |
| Wil je geen enkel stuk op het net publiceren? | Map in **iCloud** + vaste gewoonte `index.html` in Safari, **één** begintegel die die route gebruikt, niet 192.168. |
| Wil je alleen thuis snel testen? | `http://` laptop-blijft oké; dat is **geen** oplossing “ver weg” — voeg boven iets anders toe. |

**Verwijder** (of houd alleen ter referentie) de oude tegel `http://192.168.2.8:8765` als die je in de weg zit, zodat je altijd in **één** oplossing stopt die bij jouw leven past.

---

*Laatste update: aansluitend op: “ver weg van mijn dichtgeklapte laptop moet dit open kunnen.”*
