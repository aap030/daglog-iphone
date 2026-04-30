#!/usr/bin/env python3
"""
Review ongekoppelde beschrijvingen en koppel segmenten aan hoofdtitels.

Input:
  data/video-programma2-input.json (ongekoppeld_sample)
  data/time-stamp-hoofdtitels-flattened.txt

Output:
  data/ongekoppeld-segment-mapping.json

Gebruik:
  python3 data/review-ongekoppeld-segmenten.py

Per regel invoer:
  segment => Hoofdtitel | segment2 => Andere Hoofdtitel
Voorbeeld:
  isa kletsen => kletsen ISA en mezen (146) | poolen => minipool annelie (226) | eten => eten (11)

Commands:
  n      = overslaan
  back   = vorige keuze ongedaan
  q      = stoppen
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
IN_JSON = HERE / "video-programma2-input.json"
TITLES = HERE / "time-stamp-hoofdtitels-flattened.txt"
OUT_JSON = HERE / "ongekoppeld-segment-mapping.json"


@dataclass
class Item:
    beschrijving: str
    minuten: float
    eindtijd: str


def nrm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def load_titles() -> list[str]:
    out: list[str] = []
    for line in TITLES.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        out.append(s)
    return out


def load_unmatched() -> list[Item]:
    d = json.loads(IN_JSON.read_text(encoding="utf-8"))
    raw = d.get("ongekoppeld") or d.get("ongekoppeld_sample") or []
    out: list[Item] = []
    seen: set[str] = set()
    for r in raw:
        b = str((r or {}).get("beschrijving", "")).strip()
        e = str((r or {}).get("eindtijd", "")).strip()
        m = (r or {}).get("minuten", 0) or 0
        # Filter samenvattingsregels/kolomkoppen en lege/alleen getal.
        if not b or nrm(b) in {"totaal duur (min)", "beschrijving", "activiteit"}:
            continue
        if re.fullmatch(r"\d+([.,]\d+)?", b):
            continue
        key = nrm(b)
        if key in seen:
            continue
        seen.add(key)
        out.append(Item(beschrijving=b, minuten=float(m), eindtijd=e))
    return out


def load_map() -> dict[str, Any]:
    if not OUT_JSON.is_file():
        return {"version": 1, "items": {}}
    d = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    if not isinstance(d, dict):
        return {"version": 1, "items": {}}
    if "items" not in d or not isinstance(d["items"], dict):
        d["items"] = {}
    d.setdefault("version", 1)
    return d


def save_map(d: dict[str, Any]) -> None:
    OUT_JSON.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_mapping_line(line: str) -> list[tuple[str, str]]:
    parts = [p.strip() for p in line.split("|") if p.strip()]
    out: list[tuple[str, str]] = []
    for p in parts:
        if "=>" not in p:
            raise ValueError("Gebruik per stuk: segment => Hoofdtitel")
        a, b = p.split("=>", 1)
        seg = a.strip()
        can = b.strip()
        if not seg or not can:
            raise ValueError("Leeg segment of lege hoofdtitel")
        out.append((seg, can))
    if not out:
        raise ValueError("Geen mapping gevonden")
    return out


def score_title(beschrijving: str, title: str) -> float:
    b = nrm(beschrijving)
    t = nrm(title)
    tcore = re.sub(r"\(\d{1,4}\)\s*$", "", t).strip()
    sc = 0.0
    if tcore and tcore in b:
        sc += 1.0
    # woord overlap
    bw = set(re.findall(r"[a-zà-ÿ]{3,}", b))
    tw = set(re.findall(r"[a-zà-ÿ]{3,}", tcore))
    if bw and tw:
        sc += len(bw & tw) / max(1, len(tw))
    return sc


def suggest_titles(beschrijving: str, titles: list[str], n: int = 6) -> list[str]:
    scored = [(score_title(beschrijving, t), t) for t in titles]
    scored.sort(key=lambda x: (-x[0], x[1].lower()))
    return [t for sc, t in scored if sc > 0][:n]


def run() -> int:
    if not IN_JSON.is_file():
        print("Geen", IN_JSON)
        print("Eerst: python3 data/programma2-van-cvc-naar-video-input.py")
        return 1
    titles = load_titles()
    title_set = {nrm(t): t for t in titles}
    items = load_unmatched()
    state = load_map()
    mapped = state["items"]

    queue = [it for it in items if nrm(it.beschrijving) not in mapped]
    if not queue:
        print("Geen open ongekoppelde regels. Bestand:", OUT_JSON)
        return 0

    print(f"Open ongekoppeld: {len(queue)}  (n=skip, back/b=terug, q=stop)\n")
    idx = 0
    stack: list[tuple[int, str]] = []  # (idx, key)
    while idx < len(queue):
        it = queue[idx]
        key = nrm(it.beschrijving)
        if key in mapped:
            idx += 1
            continue
        print("-" * 70)
        print(f"Beschrijving: {it.beschrijving!r}   (eindtijd={it.eindtijd}, min={it.minuten:g})")
        print("Invoer:")
        print("  - (hele regel) => Hoofdtitel")
        print("  - segment => Hoofdtitel")
        try:
            line = input("map > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nStop. Alles tot nu toe is opgeslagen.")
            return 0
        lo = line.lower()
        if lo == "q":
            print("Stop. Bestand:", OUT_JSON)
            return 0
        if lo == "n":
            mapped[key] = {"beschrijving": it.beschrijving, "status": "skip", "mappings": []}
            save_map(state)
            stack.append((idx, key))
            idx += 1
            continue
        if lo in {"back", "b"}:
            if not stack:
                print("(geen vorige)")
                continue
            pidx, pkey = stack.pop()
            mapped.pop(pkey, None)
            save_map(state)
            idx = pidx
            print("Vorige keuze ongedaan.")
            continue
        if not line:
            print("Leeg. Typ mapping of n/back/q.")
            continue
        try:
            pairs = parse_mapping_line(line)
        except ValueError as e:
            print("Fout:", e)
            continue
        normalized_pairs: list[dict[str, str]] = []
        ok = True
        for seg, can in pairs:
            can_key = nrm(can)
            if can_key not in title_set:
                print(f"Onbekende hoofdtitel: {can!r}")
                ok = False
                break
            normalized_pairs.append({"segment": seg, "hoofdtitel": title_set[can_key]})
        if not ok:
            print("Tip: kopieer exact uit de hoofdtitellijst.")
            continue
        mapped[key] = {
            "beschrijving": it.beschrijving,
            "status": "mapped",
            "mappings": normalized_pairs,
        }
        save_map(state)
        stack.append((idx, key))
        idx += 1

    print("\nKlaar. Mapping opgeslagen in:", OUT_JSON)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
