#!/usr/bin/env python3
"""
Bronnen voor trigger-koppeling (standaard, voor review):
  CSV (kolom Beschrijving), tijd tabellen v1 .docx, korte regels Placeholderlijst .docx.

  Premiere .prproj: alleen de <Name>-tekst — vaak `*.mp4`-exportnamen die jij in tijdsregistratie
  niet plakt. Standaard wél inlezen voor logging, maar niet meenemen in de review-kandidaten
  (zet env KANDIDAAT_BRON_PREMIERE=1 om dat oude gedrag terug te zetten).

  Clip-achtige regels (één bestandsnaam, evt. 10:30 … .mp4) worden uit de tekst-bron ook weggefilterd.

Koppelt varianten (ruw) aan platte lijst time-stamp-hoofdtitels-flattened.txt.
Output: trigger-kandidaten.md, trigger-kandidaten-review.csv
"""
from __future__ import annotations

import csv
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from collections import defaultdict

# --- paden: project data + SD (override met env) ---
# Volumenaam exact: `ls /Volumes/` (meestal sdKAARTJ met kleine letters sd)
SD_ROOT = os.environ.get("SD_ROOT", "/Volumes/sdKAARTJ/tijdvideografiek project")
# Zelfde map op SD als build-hoofdtitels-overzicht.py; override met env SD_EXPORT_DIR
SD_EXPORT_FOLDER_NAME = "gegenereerde-hoofdtitels"
DATA_DIR = Path(__file__).resolve().parent
TITLES_FILE = DATA_DIR / "time-stamp-hoofdtitels-flattened.txt"
CSV_GLOB = "tijd tabbellen v2 excel cvc"  # spelfout mapnaam
DOC_V1 = Path(SD_ROOT) / "data kopie" / "tijd tabellen v1 kopie.docx"
PLACEHOLDER = Path(SD_ROOT) / "data kopie" / "Placeholderlijst kopie.docx"
PR_PROJ = (
    Path(SD_ROOT)
    / "voorbeelden"
    / "het premier bestand"
    / "tijd kopie.prproj"
)

# "true" / "1" / "ja" → neem .prproj-namen mee in dezelfde koppel-loop als handgeschreven bronnen (niet de default)
KANDIDAAT_PREMIERE_ON = str(os.environ.get("KANDIDAAT_BRON_PREMIERE", "")).lower() in (
    "1",
    "true",
    "ja",
    "yes",
    "j",
)


def resolve_sd_export_dir() -> Path | None:
    over = os.environ.get("SD_EXPORT_DIR", "").strip()
    if over:
        return Path(over)
    pro = Path(SD_ROOT).resolve()
    if not pro.is_dir():
        return None
    vol = pro.parent
    if not vol.is_dir():
        return None
    if pro.name == "tijdvideografiek project":
        return vol / SD_EXPORT_FOLDER_NAME
    return pro / SD_EXPORT_FOLDER_NAME


@dataclass
class BronRegel:
    bron: str  # 'csv' | 'v1' | 'placeholder' | 'premiere_name'
    datum: str  # of ""
    regel: str
    notitie: str = ""


def docx_to_text(p: Path) -> str:
    if not p.is_file():
        return ""
    r = subprocess.run(
        ["textutil", "-convert", "txt", "-stdout", str(p)],
        capture_output=True,
        text=True,
    )
    return (r.stdout or "") if r.returncode == 0 else ""


def laad_titels(p: Path) -> list[str]:
    r = []
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        t = line.strip()
        if not t or t.startswith("#"):
            continue
        r.append(t)
    return r


def titel_kern(rij: str) -> str:
    t = re.sub(r"^(\d{1,4})\.\s+", "", rij.strip(), count=1)
    t = t.replace("(niet in Placeholderlijst .docx)", "").strip()
    return t.lower().strip()


def verzamel_csvs() -> list[Path]:
    d = Path(SD_ROOT) / "data kopie" / "tijd tabbellen v2 excel cvc "
    if not d.is_dir():
        return []
    return sorted(
        f for f in d.glob("*.csv")
        if not f.name.startswith("._") and "tijdsblokken" in f.name
    )


def parse_csv_beschrijvingen(p: Path) -> list[BronRegel]:
    datum = ""
    mm = re.search(r"(\d{1,2})-maart-2026", p.name, re.I)
    if mm:
        datum = f"2026-03-{int(mm.group(1)):02d}"
    raw = p.read_text(encoding="utf-8", errors="replace", newline="")
    if raw.startswith("\ufeff"):
        raw = raw[1:]
    out = []
    for line in raw.splitlines():
        llo = line.lower()
        if (
            not line.strip()
            or ("beschrijving" in llo and "eindtijd" in llo)
        ):
            continue
        parts = line.split(";")
        if len(parts) < 2:
            continue
        b = parts[1].strip()
        if b and b != "-":
            out.append(BronRegel("csv", datum, b))
    return out


def verzamel_v1_zinnen(txt: str) -> list[str]:
    """Grove splijting: alles met letters dat geen louter tijd/percentage is."""
    u = set()
    for line in txt.splitlines():
        s = line.strip()
        if 3 <= len(s) <= 500 and re.search(r"[A-Za-zÀ-ÿa-zàèéíóúǎěêôůū]", s):
            if re.fullmatch(r"[\d:,\.()\s%\-]+", s):
                continue
            if re.match(r"^\d{1,2}:\d{2}\s*$", s):
                continue
            if s.startswith("(") and s.endswith(")") and '","' in s:
                continue
            if s.startswith('"') and "\t" in s:
                continue
            u.add(s)
    return list(u)


def prproj_namen(p: Path) -> list[str]:
    if not p.is_file():
        return []
    import gzip
    with gzip.open(p, "rb") as f:
        s = f.read().decode("utf-8", errors="replace")
    nms: set[str] = set()
    for m in re.finditer(r"<Name>([^<]{1,400})</Name>", s):
        t = m.group(1).strip()
        t = re.sub(r"\s+", " ", t)
        if 2 < len(t) and t not in {
            "Root Bin",
            "V1",
            "Video",
            "Audio",
            "Label",
            "Selected",
            "Name",
        }:
            nms.add(t)
    return sorted(nms)


def is_export_stijl_clipnaam(s: str) -> bool:
    """
    Export-/clipnamen (vaak in Premiere) die in tijdsloven zo niet getypt worden:
    `6anneliesamenzijn.mp4`, `10:30 iets.mov` — wel uitfilteren voor kandidaten.
    Lange vrije zin met toevallig `.mp4` op het eind laten we door (geen korte één-weg-string).
    """
    t = (s or "").strip()
    if not t or len(t) > 800:
        return False
    if not re.search(r"\.(mp4|m4v|mov|mpe?g|webm)\s*$", t, re.I):
        return False
    # Tijd + bestand, typisch binaire tijdlijn-clip
    if re.match(r"^\d{1,2}:\d{2}[\s:.\-]", t):
        return True
    nsp = t.count(" ")
    if nsp == 0:
        return True
    # 1 of 2 "woorden" totaal → nog export-achtig
    if nsp <= 2 and len(t) < 120:
        return True
    return False


def _ratio(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    a, b = a[:800], b[:800]
    return max(
        SequenceMatcher(None, a, b).ratio(),
        SequenceMatcher(None, a, b[: min(len(b), 300)]).ratio(),
    )


def woord_overlap( kern: str, d: str) -> float:
    wk = {w for w in re.findall(r"[A-Za-zÀ-ÿa-zàèéêô]{3,}", kern.lower())}
    wd = set(re.findall(r"[A-Za-zÀ-ÿa-zàèéêô]{3,}", d.lower()))
    if not wk or not wd:
        return 0.0
    if wk <= wd or (len(wk & wd) / len(wk) >= 0.75):
        return 0.85
    if len(wk) >= 2 and len(wk & wd) / max(len(wk), 1) >= 0.4:
        return 0.55
    return 0.0


def beste_titels(
    d: str, titelregels: list[str], tcores: dict[str, str], min_score: float
) -> list[tuple[str, float]]:
    dlo = d.lower()
    h: list[tuple[str, float]] = []
    for vol in titelregels:
        c = tcores[vol]
        if len(c) < 2:
            continue
        sc = 0.0
        if c in dlo and len(c) >= 3:
            sc = 0.98
        elif len(dlo) > 2 and dlo in c and len(c) > 6:
            sc = 0.7
        else:
            sc = _ratio(c, dlo)
        wo = woord_overlap(c, dlo)
        sc = max(sc, wo)
        if sc >= min_score:
            h.append((vol, sc))
    h.sort(key=lambda x: -x[1])
    if not h:
        return []
    top = h[0][1]
    return [x for x in h if x[1] >= top * 0.9 and x[1] >= min_score * 0.9]


def substrings_titels_in_omsch(
    d: str, titelregels: list[str], tcores: dict[str, str]
) -> list[str]:
    """2+ **verschillende** titel-kernen die in dezelfde beschrijving zitten (lange kern eerst, korte overslaan als deel van lange)."""
    dlo = d.lower()
    matches: list[tuple[str, str]] = []
    for t in titelregels:
        c = tcores.get(t, "")
        if 5 <= len(c) <= 200 and c in dlo:
            matches.append((t, c))
    matches.sort(key=lambda x: -len(x[1]))
    keep: list[tuple[str, str]] = []
    for t, c in matches:
        if any(c != c2 and c in c2 and c != c2 for _t2, c2 in keep):
            continue
        if any(c2 != c and c2 in c for _t, c2 in keep):
            continue
        keep.append((t, c))
    if len(keep) < 2:
        return []
    return [t for t, _c in keep]


def main() -> int:
    print(
        "Start: trigger-kandidaten (CSV, Word, ~50MB Premiere .prproj — even geduld)…",
        flush=True,
    )
    if not Path(SD_ROOT).is_dir():
        wrn = (
            f"Let op: SD-bron ontbreekt of pad klopt niet: {SD_ROOT!s}\n"
            f"  → Zet SD in en check: ls /Volumes/  (vaak /Volumes/sdKAARTJ/...)\n"
            f"  → Script gaat verder; output is dunner zonder die mappen."
        )
        print(wrn, flush=True)
        print(wrn, file=sys.stderr, flush=True)
    titels = laad_titels(TITLES_FILE)
    if not titels:
        print("Geen", TITLES_FILE, file=sys.stderr)
        return 1
    tcores: dict[str, str] = {}
    for t in titels:
        c = titel_kern(t)
        if not c and re.match(r"^[\d.]", t):
            c = t.lower()
        tcores[t] = c

    alle: list[str] = []
    bron: list[BronRegel] = []

    def _add_tekstbron(regel: str) -> None:
        if is_export_stijl_clipnaam(regel):
            return
        alle.append(regel)

    for csvp in verzamel_csvs():
        for br in parse_csv_beschrijvingen(csvp):
            bron.append(br)
            _add_tekstbron(br.regel)
    t1 = docx_to_text(DOC_V1)
    for s in verzamel_v1_zinnen(t1):
        bron.append(BronRegel("v1", "", s))
        _add_tekstbron(s)
    t2 = docx_to_text(PLACEHOLDER)
    for line in t2.splitlines():
        s = line.strip()
        if "placeholder" in s.lower() and len(s) < 20:
            continue
        m = re.match(r"^(\d{1,3})\.?\s*(.*)$", s, re.DOTALL)
        if m and 3 <= len(s) < 500:
            if m.group(2).strip():
                bron.append(BronRegel("placeholder", "", s))
                _add_tekstbron(s)
    print("  → Premiere .prproj inlezen (groot bestand)…", flush=True)
    pnames = prproj_namen(PR_PROJ)
    n_mxp = sum(1 for t in pnames if re.search(r"\.(mp4|mov|m4v|mpe?g|webm)$", t, re.I))
    if KANDIDAAT_PREMIERE_ON:
        for t in pnames:
            if re.search(r"\.(mp4|mov|m4v|m4a|mpe?g|webm)$", t, re.I):
                bron.append(BronRegel("premiere_name", "prproj <Name>", t))
            if not is_export_stijl_clipnaam(t):
                alle.append(t)
        print(
            f"  → {len(pnames)} <Name> uit .prproj (KANDIDAAT_BRON_PREMIERE=1: meegekoppeld, export-achtige weggefilterd). "
            f"O.a. {n_mxp} met video-extensie.",
            flush=True,
        )
    else:
        print(
            f"  → {len(pnames)} <Name> uit .prproject — geen kandidaten daaruit (jouw voorkeur: typen = Word/Excel). "
            f"Optioneel: KANDIDAAT_BRON_PREMIERE=1. {n_mxp}× had clip-extensie.",
            flush=True,
        )

    uniek: dict[str, int] = {}
    for s in alle:
        k = s.lower().strip()
        uniek[k] = uniek.get(k, 0) + 1

    # kandidaten: titel -> set( variant )
    by_t: dict[str, set[str]] = {t: set() for t in titels}
    onzeker: list[dict] = []
    gecombineerd: list[dict] = []

    eerst_zo: dict[str, str] = {}
    for s in alle:
        k0 = s.lower().strip()
        if k0 and k0 not in eerst_zo:
            eerst_zo[k0] = s.strip()

    for s in sorted(uniek.keys(), key=str.lower):
        weergave = eerst_zo.get(s, s)[:2000]
        count = uniek[s]
        if is_export_stijl_clipnaam(weergave):
            continue
        hits = beste_titels(s, titels, tcores, 0.42)
        if not hits:
            onzeker.append({"voorbeeld": weergave[:500], "voorkomt": count})
            continue
        comp = substrings_titels_in_omsch(s, titels, tcores)
        if len(comp) >= 2 and len(weergave) > 12:
            gecombineerd.append(
                {
                    "voorbeeld": weergave,
                    "aantal_herhalingen": count,
                    "mogelijk_titels": comp[:6],
                }
            )
        for t, sc in hits:
            if sc >= 0.4:
                by_t[t].add(weergave)

    today = date.today().isoformat()
    md: list[str] = []
    export_dir = resolve_sd_export_dir()
    ex_line = f"`{export_dir}/`" if export_dir else "*(geen SD-map; zet SD in of `SD_EXPORT_DIR`)*"

    md.append(f"# Trigger-kandidaten per hoofd titel ({today})")
    md.append("")
    md.append(
        f"**Dubbele export:** lokaal `data/` en op de SD-kaart: map **{SD_EXPORT_FOLDER_NAME}** op de hoofdmap van de kaart: {ex_line}"
    )
    md.append("")
    md.append(
        "**Voor bewerken in Excel/Numbers:** zie `trigger-kandidaten-review.csv` (puntkomma) — kolom `ok` = `j` als die trigger in de app mag. Daarna: kopieer goede regels naar `triggers-goedgekeurd.json` of vul die JSON direct, run `python3 data/verwerk-triggers-naar-bundle.py` en ververs de webapp (map + `triggers-bundle.js`)."
    )
    md.append("")
    _mp1 = f"`tijd kopie.prproj` wordt gescand (`{len(pnames)}` <Name>); "
    if not KANDIDAAT_PREMIERE_ON:
        _mp1 += "standaard **niet** gebruikt om triggers op te stellen. Zet `KANDIDAAT_BRON_PREMIERE=1` om clip/binnennamen tóch te matchen. "
    else:
        _mp1 += "nu **wel** in de koppel-loop (`KANDIDAAT_BRON_PREMIERE=1`); kort export-achtig behouden weggefilterd. "
    md.append(
        "**Bron (review):** CSV (*Beschrijving*), `tijd tabellen v1 kopie.docx`, korte regels in `Placeholderlijst kopie.docx`. " + _mp1
    )
    md.append("")
    md.append(
        "**Korte notities, alleen namen, zonder “kletsen”:** kunnen ruis geven: “Annelie” wijst niet vanzelf op één hoofd titel. Opeenstaande bezigheden in één tijdsblok met enkel **spaties** ertussen: dit script knipt dat **niet** in losse stukken; daarvoor is handwerk of duidelijkere leestekens in je bron straks beter."
    )
    md.append("")
    md.append(
        f"**Matching (ruw):** niet hoofdlettergevoelig; gedeeltelijke overeenkomst, woord-dekking, `difflib`‑verhouding. "
        f"**Hulplijst,** geen gegarandeerde logica. Keuren met `data/review-triggers-tui.py`."
    )
    md.append("")
    md.append("**Hoe jij kiest:** per `###` streepje voor streepje. Dubbele/verkeerde koppelingen: handmatig schoonmaken.")
    md.append("")
    md.append(
        "**Exportnamen (`.mp4` op één token, of `10:30 … .mov` enz.):** niet als typ‑trigger bedoeld; we filteren zulke reeksen uit de bronnen waar mogelijk; Premiere-clipnamen idem, tenzij je `KANDIDAAT_BRON_PREMIERE=1` zet."
    )
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Mogelijk samenstellingen (2+ titels in één zin, ruwe detectie)")
    md.append("")
    if not gecombineerd:
        md.append("*(geen duidelijke dubbele match — verlaag min_score in script om meer te vinden, of voeg data toe)*")
    else:
        for g in gecombineerd[:200]:
            md.append(f"- {g.get('aantal_herhalingen',1)}× `{g['voorbeeld']}`")
            md.append(f"  - titels: {', '.join(g.get('mogelijk_titels', []))}")
    md.append("")

    md.append("## Per hoofd titel — kandidaten (originele spelling uit je data)")
    md.append("")

    for t in titels:
        cands = sorted(
            by_t.get(t) or set(),
            key=str.lower,
        )
        md.append(f"### {t}")
        if not cands:
            md.append(
                "- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*"
            )
        else:
            for c in cands:
                n = uniek.get(c.lower().strip(), 1)
                md.append(
                    f"- `{c}`"
                    + (f" *(zelfde lower-case zin ×{n} in bron)*" if n > 1 else "")
                )
        md.append("")

    md.append("---")
    md.append("")
    md.append("## Nog niet duidelijk gekoppeld (sample)")
    for o in onzeker[:40]:
        md.append(f"- `{o['voorbeeld']}`" + f" (×{o.get('voorkomt',1)})")
    if len(onzeker) > 40:
        md.append(f"… *en {len(onzeker) - 40} meer*")

    out_md = DATA_DIR / "trigger-kandidaten.md"
    out_json = DATA_DIR / "trigger-kandidaten-meta.json"
    md_text = "\n".join(md) + "\n"
    out_md.write_text(md_text, encoding="utf-8")

    dump = {
        "datum": today,
        "titels_totaal": len(titels),
        "onbekende_tekstfragmenten_totaal": len(onzeker),
        "samengesteld_sample": gecombineerd[:100],
    }
    json_text = json.dumps(dump, ensure_ascii=False, indent=2)
    out_json.write_text(json_text + "\n", encoding="utf-8")

    review_csv = DATA_DIR / "trigger-kandidaten-review.csv"
    with review_csv.open("w", encoding="utf-8", newline="") as rf:
        w = csv.writer(rf, delimiter=";")
        w.writerow(["hoofd_titel", "kandidaat", "ok"])
        for t in titels:
            for c in sorted(by_t.get(t) or set(), key=str.lower):
                w.writerow([t, c, ""])

    if export_dir:
        try:
            export_dir.mkdir(parents=True, exist_ok=True)
            (export_dir / "trigger-kandidaten.md").write_text(md_text, encoding="utf-8")
            (export_dir / "trigger-kandidaten-meta.json").write_text(json_text + "\n", encoding="utf-8")
            (export_dir / "trigger-kandidaten-review.csv").write_text(
                review_csv.read_text(encoding="utf-8"), encoding="utf-8"
            )
        except OSError as e:
            print("Waarschuwing: kopiëren trigger-bestanden naar SD", export_dir, "—", e, file=sys.stderr, flush=True)

    print("Klaar. Geschreven (project):", out_md, out_json, review_csv, sep="\n  ", flush=True)
    if export_dir:
        print("  (SD)  :", export_dir, "(o.a. trigger-kandidaten* + review.csv)", flush=True)
    return 0


if __name__ == "__main__":
    main()
