#!/usr/bin/env python3
"""
Mijnt bronnen: CSV’s (Beschrijving), tijd tabellen v1 .docx, Placeholderlijst .docx, optioneel .prproj <Name> tags.
Koppelt handschriftachtige varianten aan de platte lijst hoofd titels (time-stamp-hoofdtitels-flattened.txt).
Output: trigger-kandidaten.md + trigger-kandidaten-ruw.json
"""
from __future__ import annotations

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
    if not Path(SD_ROOT).is_dir():
        print(
            f"Let op: SD-bron ontbreekt of pad klopt niet: {SD_ROOT!s}",
            file=sys.stderr,
        )
        print(
            "  → Controleer: SD inlezen, daarna: ls /Volumes/  (volumenaam exact).",
            file=sys.stderr,
        )
        print(
            "  → Script gaat verder zonder die mappen; output is dan dunner.",
            file=sys.stderr,
        )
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
    for csvp in verzamel_csvs():
        for br in parse_csv_beschrijvingen(csvp):
            bron.append(br)
            alle.append(br.regel)
    t1 = docx_to_text(DOC_V1)
    for s in verzamel_v1_zinnen(t1):
        bron.append(BronRegel("v1", "", s))
        alle.append(s)
    t2 = docx_to_text(PLACEHOLDER)
    for line in t2.splitlines():
        s = line.strip()
        if "placeholder" in s.lower() and len(s) < 20:
            continue
        m = re.match(r"^(\d{1,3})\.?\s*(.*)$", s, re.DOTALL)
        if m and 3 <= len(s) < 500:
            if m.group(2).strip():
                bron.append(BronRegel("placeholder", "", s))
                alle.append(s)
    pnames = prproj_namen(PR_PROJ)
    for t in pnames:
        if re.search(r"\.(mp4|mov|m4v)$", t, re.I):
            bron.append(BronRegel("premiere_name", "template voorbeeld", t))
        alle.append(t)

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
    md.append(f"# Trigger-kandidaten per hoofd titel ({today})")
    md.append("")
    md.append("**Bron:** CSV (kolom *Beschrijving*), `tijd tabellen v1 kopie.docx`, korte regels in `Placeholderlijst kopie.docx`, en clip-/bin-namen in `voorbeelden/het premier bestand/tijd kopie.prproj`.")
    md.append("")
    md.append(
        f"**Matching (ruw):** niet hoofdlettergevoelig; gedeeltelijke overeenkomst, woord-dekking, `difflib`-verhouding. "
        f"Dit is een **hulplijst om handmatig** te keuren, niet gegarandeerde triggers."
    )
    md.append("")
    md.append("**Hoe jij kiest (volgende stap):** loop per `###` (hoofd titel) door de streepjes. Goed = later als trigger opnemen; weg = laten. Dubbele zinnen onder verschillende titels hoort handmatig te worden opgeschoond (ruis, samenstellingen, typfouten).")
    md.append("")
    md.append("**Premiere:** in dit voorbeeldproject zitten vooral *bestands*namen (`1.mp4`, `scrollen.mp4`); fysiek **schalen/over elkaar in nests** in de tijdlijn is niet automatisch in deze run uitgelezen—dat vraagt per dag een aparte projectexport of scripter met sequence-structuur.")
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
    out_md.write_text("\n".join(md) + "\n", encoding="utf-8")

    dump = {
        "datum": today,
        "titels_totaal": len(titels),
        "onbekende_tekstfragmenten_totaal": len(onzeker),
        "samengesteld_sample": gecombineerd[:100],
    }
    (DATA_DIR / "trigger-kandidaten-meta.json").write_text(
        json.dumps(dump, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print("Geschreven:", out_md, DATA_DIR / "trigger-kandidaten-meta.json", sep="\n  ")
    return 0


if __name__ == "__main__":
    main()
