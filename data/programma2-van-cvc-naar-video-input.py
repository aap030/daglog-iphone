#!/usr/bin/env python3
"""
Programma 2 (CVC -> video input):
- leest automatisch nieuwste CVC-dataset op SD
- normaliseert Beschrijving naar hoofdtitel via triggers-goedgekeurd.json
- telt alle blokken met dezelfde hoofdtitel bij elkaar op
- schrijft video-invoer JSON
"""
from __future__ import annotations

import csv
import json
import os
import re
import argparse
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

SD_ROOT = Path(os.environ.get("SD_ROOT", "/Volumes/sdKAARTJ/tijdvideografiek project"))
CVC_DIR = SD_ROOT / "data kopie" / "tijd tabbellen v2 excel cvc "
DATA_DIR = Path(__file__).resolve().parent
TRIGGERS_JSON = DATA_DIR / "triggers-goedgekeurd.json"
FLATTENED_TITLES = DATA_DIR / "time-stamp-hoofdtitels-flattened.txt"
OUT_JSON = DATA_DIR / "video-programma2-input.json"
SEGMENT_MAP_JSON = DATA_DIR / "ongekoppeld-segment-mapping.json"
GENERATED_VIDEO_DIR = DATA_DIR / "gegenereerde-videos"


@dataclass
class Row:
    eindtijd: str
    beschrijving: str
    minuten: float
    premiere_waarde: float | None


def parse_num(s: str) -> float | None:
    t = (s or "").strip().replace(",", ".")
    if not t or t == "-":
        return None
    try:
        return float(t)
    except ValueError:
        return None


def newest_cvc_csv(cvc_dir: Path) -> Path:
    files = sorted(
        (p for p in cvc_dir.glob("*.csv") if not p.name.startswith("._")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not files:
        raise FileNotFoundError(f"Geen CVC csv gevonden in: {cvc_dir}")
    return files[0]


def resolve_input_csv(cvc_dir: Path, name_or_path: str | None) -> Path:
    if not name_or_path:
        return newest_cvc_csv(cvc_dir)
    raw = Path(name_or_path)
    if raw.is_file():
        return raw
    cand = cvc_dir / name_or_path
    if cand.is_file():
        return cand
    # ook fuzzy op bestandsnaam
    matches = [p for p in cvc_dir.glob("*.csv") if name_or_path.lower() in p.name.lower()]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        names = ", ".join(sorted(p.name for p in matches))
        raise FileNotFoundError(f"Meerdere matches voor {name_or_path!r}: {names}")
    raise FileNotFoundError(f"CSV niet gevonden: {name_or_path}")


def date_tag_from_csv_name(name: str) -> str:
    # bv: 23-maart-2026_data_tijdsblokken_133331.csv -> 2026-03-23
    m = re.search(r"(\d{1,2})-(januari|februari|maart|april|mei|juni|juli|augustus|september|oktober|november|december)-(\d{4})", name.lower())
    if not m:
        return datetime.now().strftime("%Y-%m-%d")
    day = int(m.group(1))
    month_name = m.group(2)
    year = int(m.group(3))
    months = {
        "januari": 1,
        "februari": 2,
        "maart": 3,
        "april": 4,
        "mei": 5,
        "juni": 6,
        "juli": 7,
        "augustus": 8,
        "september": 9,
        "oktober": 10,
        "november": 11,
        "december": 12,
    }
    month = months.get(month_name, 1)
    return f"{year:04d}-{month:02d}-{day:02d}"


def resolve_generated_video_dir() -> Path:
    """
    Standaard: map op de root van SD-kaart.
    - SD_ROOT = /Volumes/sdKAARTJ/tijdvideografiek project -> /Volumes/sdKAARTJ/gegenereerde-videos
    Fallback: lokale data/tegenereerde-videos als SD niet beschikbaar is.
    """
    pro = SD_ROOT.resolve()
    if pro.is_dir() and pro.parent.is_dir() and pro.parent.name == "Volumes":
        return pro.parent / "gegenereerde-videos"
    if pro.is_dir() and pro.parent.is_dir():
        return pro.parent / "gegenereerde-videos"
    return GENERATED_VIDEO_DIR


def read_cvc_rows(p: Path) -> list[Row]:
    text = p.read_text(encoding="utf-8", errors="replace")
    if text.startswith("\ufeff"):
        text = text[1:]
    out: list[Row] = []
    r = csv.reader(text.splitlines(), delimiter=";")
    header = next(r, [])
    # verwacht: Eindtijd;Beschrijving;Duratie (min);...;Premiere waarde
    if len(header) < 5:
        raise ValueError(f"Onverwachte kolommen in {p.name}: {header}")
    for row in r:
        if len(row) < 5:
            continue
        eindtijd = (row[0] or "").strip()
        beschrijving = (row[1] or "").strip()
        dur = parse_num(row[2]) or 0.0
        prem = parse_num(row[4])
        if not beschrijving or beschrijving == "-":
            continue
        out.append(Row(eindtijd=eindtijd, beschrijving=beschrijving, minuten=dur, premiere_waarde=prem))
    return out


def load_alias_to_canonical() -> tuple[dict[str, str], set[str]]:
    d = json.loads(TRIGGERS_JSON.read_text(encoding="utf-8"))
    pc = d.get("perCanonical") or {}
    alias_to_can: dict[str, str] = {}
    canon_set: set[str] = set()
    for can, alias_list in pc.items():
        c = str(can).strip()
        if not c:
            continue
        canon_set.add(c)
        alias_to_can[c.lower()] = c  # exact canonical als eigen alias
        if not isinstance(alias_list, list):
            continue
        for a in alias_list:
            t = str(a).strip()
            if not t:
                continue
            alias_to_can[t.lower()] = c
    return alias_to_can, canon_set


def normalize_text(s: str) -> str:
    t = (s or "").strip().lower()
    t = re.sub(r"\s+", " ", t)
    return t


def canonical_core(s: str) -> str:
    # "Aankleden (10)" -> "aankleden"
    t = normalize_text(s)
    t = re.sub(r"\(\d{1,4}\)\s*$", "", t).strip()
    t = re.sub(r"^\(niet in placeholderlijst \.docx\)\s*", "", t).strip()
    return t


def load_flattened_titles() -> list[str]:
    if not FLATTENED_TITLES.is_file():
        return []
    out: list[str] = []
    for line in FLATTENED_TITLES.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        out.append(s)
    return out


def to_canonical(
    beschrijving: str, alias_to_can: dict[str, str], flattened_titles: list[str]
) -> str | None:
    b = normalize_text(beschrijving)
    if not b:
        return None
    if b in alias_to_can:
        return alias_to_can[b]
    # Simpele fallback: match langere aliassen als los woorddeel
    # (langste eerst om "annelie bellen" vóór "annelie" te laten winnen)
    for al in sorted(alias_to_can.keys(), key=len, reverse=True):
        if len(al) < 3:
            continue
        if re.search(rf"(?<!\w){re.escape(al)}(?!\w)", b):
            return alias_to_can[al]
    # Fallback op hoofdtitel-kernen uit flattened lijst
    for t in flattened_titles:
        c = canonical_core(t)
        if len(c) < 3:
            continue
        if b == c:
            return t
    for t in flattened_titles:
        c = canonical_core(t)
        if len(c) < 4:
            continue
        if re.search(rf"(?<!\w){re.escape(c)}(?!\w)", b):
            return t
    return None


def load_segment_map() -> dict[str, dict]:
    if not SEGMENT_MAP_JSON.is_file():
        return {}
    d = json.loads(SEGMENT_MAP_JSON.read_text(encoding="utf-8"))
    items = d.get("items") if isinstance(d, dict) else None
    if not isinstance(items, dict):
        return {}
    out: dict[str, dict] = {}
    for k, v in items.items():
        if isinstance(v, dict):
            out[normalize_text(k)] = v
    return out


def allocations_from_segment_mapping(
    beschrijving: str, mapping_obj: dict
) -> list[tuple[str, float]]:
    """
    Geeft lijst (hoofdtitel, weging) met som weging=1.
    Weging op segment-lengte zodat meerdere delen in 1 beschrijving verdeeld kunnen worden.
    """
    if mapping_obj.get("status") != "mapped":
        return []
    pairs = mapping_obj.get("mappings")
    if not isinstance(pairs, list) or not pairs:
        return []
    weights: list[tuple[str, float]] = []
    total = 0.0
    for p in pairs:
        if not isinstance(p, dict):
            continue
        can = str(p.get("hoofdtitel", "")).strip()
        seg = str(p.get("segment", "")).strip()
        if not can:
            continue
        w = max(1.0, float(len(seg)))
        weights.append((can, w))
        total += w
    if total <= 0:
        return []
    return [(can, w / total) for can, w in weights]


def main() -> int:
    ap = argparse.ArgumentParser(description="Programma 2: CVC -> video input")
    ap.add_argument(
        "--input-csv",
        default="",
        help="Specifieke CVC csv (bestandsnaam, deelnaam of volledig pad). Leeg = nieuwste.",
    )
    ap.add_argument(
        "--output",
        default="",
        help="Output JSON pad (optioneel). Leeg = data/gegenereerde-videos/video-programma2-<datum>.json",
    )
    args = ap.parse_args()

    if not CVC_DIR.is_dir():
        raise SystemExit(f"CVC map niet gevonden: {CVC_DIR}")
    if not TRIGGERS_JSON.is_file():
        raise SystemExit(f"Niet gevonden: {TRIGGERS_JSON}")
    src = resolve_input_csv(CVC_DIR, args.input_csv.strip() or None)
    if args.output.strip():
        out_json = Path(args.output)
    else:
        out_dir = resolve_generated_video_dir()
        out_dir.mkdir(parents=True, exist_ok=True)
        tag = date_tag_from_csv_name(src.name)
        out_json = out_dir / f"video-programma2-{tag}.json"
    rows = read_cvc_rows(src)
    alias_to_can, _canon_set = load_alias_to_canonical()
    flattened_titles = load_flattened_titles()
    segment_map = load_segment_map()

    agg: dict[str, dict] = {}
    unmatched: list[dict] = []
    used_segment_map = 0
    for r in rows:
        key = normalize_text(r.beschrijving)
        alloc = allocations_from_segment_mapping(r.beschrijving, segment_map.get(key, {}))
        if alloc:
            used_segment_map += 1
            for can, part in alloc:
                obj = agg.setdefault(
                    can,
                    {
                        "hoofdtitel": can,
                        "totaal_minuten": 0.0,
                        "blokken": 0,
                        "premiere_waarde_som": 0.0,
                        "voorbeelden": [],
                    },
                )
                obj["totaal_minuten"] += r.minuten * part
                obj["blokken"] += 1
                if r.premiere_waarde is not None:
                    obj["premiere_waarde_som"] += r.premiere_waarde * part
                if len(obj["voorbeelden"]) < 5:
                    obj["voorbeelden"].append(r.beschrijving)
            continue
        can = to_canonical(r.beschrijving, alias_to_can, flattened_titles)
        if not can:
            unmatched.append(
                {
                    "eindtijd": r.eindtijd,
                    "beschrijving": r.beschrijving,
                    "minuten": round(r.minuten, 4),
                    "premiere_waarde": r.premiere_waarde,
                }
            )
            continue
        obj = agg.setdefault(
            can,
            {"hoofdtitel": can, "totaal_minuten": 0.0, "blokken": 0, "premiere_waarde_som": 0.0, "voorbeelden": []},
        )
        obj["totaal_minuten"] += r.minuten
        obj["blokken"] += 1
        if r.premiere_waarde is not None:
            obj["premiere_waarde_som"] += r.premiere_waarde
        if len(obj["voorbeelden"]) < 5:
            obj["voorbeelden"].append(r.beschrijving)

    items = sorted(agg.values(), key=lambda x: (-x["totaal_minuten"], x["hoofdtitel"].lower()))
    for x in items:
        x["totaal_minuten"] = round(x["totaal_minuten"], 4)
        x["premiere_waarde_som"] = round(x["premiere_waarde_som"], 4)

    out = {
        "gemaakt_op": datetime.now().isoformat(timespec="seconds"),
        "bron_csv": str(src),
        "samenvatting": {
            "blokken_totaal": len(rows),
            "hoofdtitels_gematcht": len(items),
            "blokken_via_segmentmapping": used_segment_map,
            "blokken_ongekoppeld": len(unmatched),
        },
        "items": items,
        "ongekoppeld": unmatched,
        "ongekoppeld_sample": unmatched[:80],
    }
    out_json.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK geschreven: {out_json}")
    print(f"Bron: {src.name} | blokken={len(rows)} | matched_titels={len(items)} | ongekoppeld={len(unmatched)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
