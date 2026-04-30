#!/usr/bin/env python3
"""
Bouwt hoofdtitels-overzicht uit:
- data kopie/Placeholderlijst kopie.docx (plain text via textutil)
- alle videobestandsnamen onder time stamp vertaalvideos op SD-kaart
  (map `beginprocesresultaat` enz. in die boom worden genegeerd)

Aanroep: python3 build-hoofdtitels-overzicht.py
Pad naar SD-kaart staat in SD_ROOT (of env SD_ROOT).
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from collections import OrderedDict
from datetime import date
from pathlib import Path

# Standaard: huidige machine; overschrijf met env SD_ROOT
SD_ROOT = os.environ.get(
    "SD_ROOT", "/Volumes/sdKAARTJ/tijdvideografiek project"
)
# Map op de **root van de SD-kaart** (naast `tijdvideografiek project`). Overschrijf met env SD_EXPORT_DIR.
SD_EXPORT_FOLDER_NAME = "gegenereerde-hoofdtitels"
DOCX = Path(SD_ROOT) / "data kopie" / "Placeholderlijst kopie.docx"
VIDEO_BASE = Path(SD_ROOT) / "time stamp vertaalvideos"
OUT_DIR = Path(__file__).resolve().parent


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


def docx_to_text(p: Path) -> str:
    r = subprocess.run(
        ["textutil", "-convert", "txt", "-stdout", str(p)],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0 or not r.stdout.strip():
        return ""
    return r.stdout


def parse_placeholder_dict(raw: str) -> dict[int, str]:
    """
    Eén regel per item: 8. Seks / 10 Aankleden / 141met foo → 141, met …
    Output per nummer: omschrijving (8) i.p.v. 8. omschrijving.
    """
    out: dict[int, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or re.match(r"^placeholder\s*lijst", line, re.I):
            continue
        m = re.match(r"^(\d{1,3})(?:[.\s,]|\b)\s*(.+)$", line) or re.match(
            r"^(\d{1,3})([A-Za-z].*)$", line
        )
        if not m:
            m = re.match(r"^(\d{1,3})\b\s*(.*)$", line)
        if not m:
            continue
        n = int(m.group(1))
        rest = m.group(2) if len(m.groups()) >= 2 else ""
        rest = re.sub(r"\s+", " ", rest.strip().rstrip(",").rstrip(".").strip())
        if not rest:
            continue
        # Nummer achter de omschrijving: beter alfabetisch terugzoeken (Aankleden (10) i.p.v. 10. Aankleden)
        out[n] = f"{rest} ({n})"
    return out


VIDEO_EXTS = (".mp4", ".m4v", ".mov", ".mpg", ".mpeg", ".webm", ".MP4", ".M4V", ".MOV", ".Webm")

# Oude Premier-work / kopieën die niet in de titellijs horen (case-insensitive op mapnaam)
VIDEO_IGNORE_DIR_NAMES = frozenset(
    {
        "beginprocesresultaat",
    }
)
_VIDEO_IGNORE_LOWER = frozenset(n.lower() for n in VIDEO_IGNORE_DIR_NAMES)


def _path_has_ignored_subdir(p: Path) -> bool:
    return any(part.lower() in _VIDEO_IGNORE_LOWER for part in p.parts)


def strip_trailing_video_exts(filename: str) -> str:
    """
    Soms: `101.mp4.mov` (export-artefact). Eén logische 'stem' = langste zonder
    aaneengeschakelde video-extensies.
    """
    s = filename
    while True:
        lo = s.lower()
        cut = None
        for e in sorted(VIDEO_EXTS, key=len, reverse=True):
            if lo.endswith(e.lower()):
                cut = e
                break
        if cut is None:
            return s
        s = s[: -len(cut)]
        if not s:
            return s


def list_video_paths(base: Path) -> list[Path]:
    exts = {e.lower() for e in VIDEO_EXTS}
    r: list[Path] = []
    if not base.is_dir():
        return r
    for p in base.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        if p.name.startswith("._"):
            continue
        if _path_has_ignored_subdir(p):
            continue
        r.append(p)
    return sorted(r, key=lambda x: (str(x).lower()))


def _pure_numeric_titel(
    n: int, ph: dict[int, str], ph_max: int
) -> tuple[str, bool]:
    """
    (label voor tabellen, meenemen in sectie 3 + flattened).
    boven de hoogste .docx-regel: lege, vooraf gemaakte placeholders — niet in de titellijst.
    """
    if n in ph:
        return ph[n], True
    if ph and n > ph_max:
        return (
            f"— *gereserveerd, nog geen titel* (#{n}; boven huidig lijstmaximum {ph_max}) —",
            False,
        )
    return f"(niet in Placeholderlijst .docx) ({n})", True


def canonical_from_basename(name: str, ph: dict[int, str], ph_max: int) -> tuple[str, bool]:
    """
    bestandsnaam (zonder of met dubbele extensies) -> (titel, wel in sect. 3 + flattened).
    Niet-lijst pure nummers boven lijstmaximum: *gereserveerd*, in_list False.
    """
    stem = strip_trailing_video_exts(name)
    # bv. 112..mp4 -> stem "112."
    mdot = re.match(r"^(\d+)\.$", stem)
    if mdot:
        n = int(mdot.group(1))
        if n in ph:
            return ph[n], True
        return _pure_numeric_titel(n, ph, ph_max)

    if re.fullmatch(r"\d+$", stem):
        n = int(stem)
        return _pure_numeric_titel(n, ph, ph_max)

    m = re.search(r"[\s,]+(\d{1,3})$", stem)
    if m and len(stem) > 2:
        n = int(m.group(1))
        if n in ph:
            return ph[n], True

    m = re.search(r"([A-Za-zà-ÿ'])(\d{1,3})$", stem)
    if m:
        n = int(m.group(2))
        if n in ph and 1 <= n <= 400:
            return ph[n], True

    m = re.search(r"(\d{1,3})$", stem)
    if m and not re.fullmatch(r"\d{1,3}$", stem):
        n = int(m.group(1))
        if 8 <= n <= 300 and n in ph:
            if len(stem) == len(m.group(1)) + 1:
                pass
            else:
                return ph[n], True
    return stem, True


def run() -> int:
    if not Path(SD_ROOT).is_dir():
        msg = (
            f"Fout: map bestaat niet: {SD_ROOT}\n"
            f"Zet de SD-kaart in of stel in: "
            f'export SD_ROOT="/Volumes/sdKAARTJ/tijdvideografiek project"\n'
            f"Controleer met: ls /Volumes/"
        )
        print(msg, flush=True)
        print(msg, file=sys.stderr, flush=True)
        return 1

    print("Start: hoofdtitels-overzicht (leest SD, videos scannen)…", flush=True)
    raw = docx_to_text(DOCX) if DOCX.is_file() else ""
    ph = parse_placeholder_dict(raw)
    ph_max = max(ph.keys(), default=0)
    videos = list_video_paths(VIDEO_BASE)

    from_ph = sorted(ph.values(), key=lambda t: t.lower())
    from_files: list[tuple[Path, str, str, bool]] = []
    for p in videos:
        rel = p.relative_to(VIDEO_BASE)
        stem = p.stem
        can, in_titelwolk = canonical_from_basename(p.name, ph, ph_max)
        from_files.append((rel, stem, can, in_titelwolk))

    # Unieke hoofd titels (voorkeur: canonical string, case-preserve)
    u = OrderedDict()
    for t in from_ph:
        u[t] = "placeholder_lijst"
    for _rel, _stem, can, in_titelwolk in from_files:
        if in_titelwolk and can not in u:
            u[can] = "bestandnaam_tijd_stempel"

    out_md = OUT_DIR / "time-stamp-hoofdtitels-overzicht.md"
    today = date.today().isoformat()

    export_dir = resolve_sd_export_dir()
    export_line = f"`{export_dir}/`" if export_dir else "*(SD-export: map root niet te schrijven of onbekend; zet `SD_EXPORT_DIR`)*"

    lines: list[str] = []
    lines.append(f"# Time stamp: hoofd titels (samenstelling {today})")
    lines.append("")
    lines.append(
        f"**Dubbele export:** project: `{OUT_DIR}/` | SD-kaart, hoofdmap, map **{SD_EXPORT_FOLDER_NAME}**: {export_line}"
    )
    lines.append("")
    lines.append("**Bronnen (alleen deze, geen Word/Excel-teksten verder bewerkt):**")
    lines.append(f"- `Placeholderlijst kopie.docx` (tekstueel uitgelezen) → {len(ph)} nummers met omschrijving.")
    lines.append(
        f"- Mappen: `{VIDEO_BASE}` — **{len(videos)}** videobestand(en) (`.mp4` / `.mov` / `.m4v`); geen `._`-bestanden."
    )
    lines.append("")
    lines.append("Korte uitleg: nummers enkel in de bestandsnaam (`8.mp4`) worden als titel de regel uit de **placeholderlijst** (in dit overzicht: omschrijving eerst, placeholdernummer laatst, bv. `Seks (8)`). Namen eindigend op een koppelnummer (`… 200`, `slapen36`) proberen hetzelfde; overige blijven staan op **bestandsnaam (zonder extensie)**.")
    lines.append(
        f"**Zonder titel in de lijst:** bestanden die alleen een cijfer zijn **hoger** dan het actuele maximum in de Placeholderlijst (**{ph_max}**), zijn lege, vooraf geëxporteerde plekken; zij komen **niet** in de gecombineerde titellijst tot de regel in de .docx staat."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 1. Officiële placeholder-lijst (8–260 volgens huidig .docx)")
    lines.append("")
    for n in sorted(ph.keys()):
        lines.append(f"- {ph[n]}")
    if not ph:
        lines.append("- *(geen regels geparseerd; controleer .docx en `textutil`)*")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 2. Videobestandsnamen → afgeleide titel (per submap)")
    by_parent: dict[str, list[str]] = {}
    for rel, _stem, can, _in_wolk in from_files:
        key = str(rel.parent) if str(rel.parent) != "." else "(map root)"
        by_parent.setdefault(key, []).append(
            f"| `{rel.name}` | {can} |"
        )
    for parent in sorted(by_parent.keys()):
        lines.append(f"### {parent}")
        lines.append("")
        lines.append("| Bestand | Afgeleide hoofd titel |")
        lines.append("|--------|------------------------|")
        for row in sorted(by_parent[parent]):
            lines.append(row)
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## 3. Gecombineerd: unieke hoofd titels (alfabetisch, ca.)")
    lines.append("")
    lines.append("Totaal ongeveer unieke regels: **" + str(len(u)) + "** (kleine verschil in spelling/label blijft aparte regel).")
    lines.append("")
    for t in sorted(u.keys(), key=lambda s: s.lower()):
        if u[t] == "placeholder_lijst":
            lines.append(f"- {t}")
    # voeg file-only entries toe
    for t in sorted(
        [k for k, v in u.items() if v == "bestandnaam_tijd_stempel"],
        key=lambda s: s.lower(),
    ):
        lines.append(f"- {t}")
    # dedup: file-only staan al in boven sectie; we already merged

    md_text = "\n".join(lines) + "\n"
    out_md.write_text(md_text, encoding="utf-8")

    # Klein plat bestand: alleen titels (één per regel)
    out_txt = OUT_DIR / "time-stamp-hoofdtitels-flattened.txt"
    txt_top = f"# {today} unieke afgeleide titels, alfabetisch\n# Zie time-stamp-hoofdtitels-overzicht.md\n# SD: {SD_EXPORT_FOLDER_NAME}/\n\n"
    txt_io = [txt_top]
    for t in sorted(u.keys(), key=lambda s: s.lower()):
        txt_io.append(t + "\n")
    txt_text = "".join(txt_io)
    out_txt.write_text(txt_text, encoding="utf-8")

    if export_dir:
        try:
            export_dir.mkdir(parents=True, exist_ok=True)
            (export_dir / "time-stamp-hoofdtitels-overzicht.md").write_text(
                md_text, encoding="utf-8"
            )
            (export_dir / "time-stamp-hoofdtitels-flattened.txt").write_text(
                txt_text, encoding="utf-8"
            )
        except OSError as e:
            print("Waarschuwing: kopiëren naar SD", export_dir, "—", e, file=sys.stderr)

    print("Klaar. Geschreven (project):", out_md, out_txt, sep="\n  ", end="", flush=True)
    if export_dir:
        print("\n  (SD) :", export_dir, sep="", flush=True)
    else:
        print(flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
