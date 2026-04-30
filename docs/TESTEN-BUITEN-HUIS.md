# De Daglog-server testen zónder thuis‑wifi

Je hoeft **niet** thuis te zitten, zolang de telefoon en de Mac (of de machine die de server draait) **iets** met elkaar delen.

## 1) iPhone als **Personal Hotspot** (eenvoudigst)

1. Zet op de iPhone: Instellingen → **Persoonlijke hotspot** (of Mobiele data → hotspot) aan.
2. Koppel de **Mac** aan die hotspot (zelfde wifi-netwerk als de telefoon: dat is dan bijv. “iPhone van …”).
3. Op de Mac, in Terminaal, in de map van het project:
  `cd /Users/jup/.../daglog-iphone`
4. Laat de server over **alles** luisteren, niet alleen `localhost`:
  `python3 -m http.server 8765 --bind 0.0.0.0`
5. Op de Mac: `ifconfig` of Systeem­instellingen → **Netwerk** en zoek het IP van de Wi‑Fi-verbinding op dat netwerk, bijv. `172.20.5.2`.
6. Op de **iPhone in Safari** (blijf op de hotspot): `http://DAT_IP:8765/`

(Als 8765 bezet is, kies je een andere vrije poort.)

## 2) Publiekelijke **tunnel** (donderweg, of geen gedeeld wifi)

Op de machine waar `python3 -m http.server` draait, kun je een dienst zoals **ngrok** of **Cloudflare Tunnel** gebruiken om `https://….ngrok.io` naar je `localhost:8765` te laten wijzen. In Safari op de iPhone zet je dan die **https**-link. (Let op: onbeveiligde of gehackte kunnen de pagina zien als de tunnel open is — voor privé-logs tóch liefst 1) gebruiken.)

## 3) Helemaal **zonder** server: Bestanden

De map/zip in **iCloud of `file://`**: dan geen thuis-wifi, maar ook geen wijziging live via URL — je veegt mappen heen/terug zoals in jullie workflow.

## Kort


| Situatie                                    | Aanpak                                         |
| ------------------------------------------- | ---------------------------------------------- |
| Buiten, iPhone + Mac                        | Hotspot (1) + `0.0.0.0` + Safari naar IP:poort |
| Geen fysiek bij elkaar                      | Ngrok/Cloudflare (2)                           |
| Alleen proef in iOS zonder rekenen met IP’s | iCloud (3)                                     |


Werk aan dezelfde map: na wijzigingen in `index.html` / `app.js` / `style.css` (en `triggers-bundle.js` als je die hebt) **verversen** in Safari of de map opnieuw synchroniseren.