#!/usr/bin/env python3
"""
Eenmalig: canonieke titelvorm omschrijving (N) i.p.v. N. omschrijving.

- data/triggers-goedgekeurd.json, triggers-afgekeurd.json: perCanonical-sleutels
- optioneel: time-stamp-hoofdtitels-flattened.txt (regel-voor-regel)

Nieuwe data komt al goed uit build-hoofdtitels-overzicht.py; dit helpt bestaande bestanden.

Aanroep (alles, met .bak backup):
  python3 data/migreer-titels-nummer-achteraan.py
Alleen json:
  python3 data/migreer-titels-nummer-achteraan.py --only-json
Alleen flattened:
  python3 data/migreer-titels-nummer-achteraan.py --only-flattened
Droog:
  python3 data/migreer-titels-nummer-achteraan.py --dry-run
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# 10. Aankleden  /  1. (niet in Placeholderlijst .docx)
PAT = re.compile(r"^(\d{1,4})\.\s*(.+)$", re.DOTALL)


def migrate_string(s: str) -> str:
    s = (s or "").strip()
    m = PAT.match(s)
    if not m:
        return s
    n, rest = m.group(1), m.group(2).strip()
    return f"{rest} ({n})"


def merge_lists(a: list, b: list) -> list:
    out = list(a)
    for x in b:
        if x not in out:
            out.append(x)
    return out


def migrate_per_canonical(
    pc: dict,
) -> tuple[dict, int]:
    """Sleutels (en eventueel list-items die exact de oude sleutel zijn) migreren."""
    n_changed = 0
    newpc: dict = {}
    for k, v in pc.items():
        k_old = k
        nk = migrate_string(k)
        if nk != k_old:
            n_changed += 1
        if not isinstance(v, list):
            if nk in newpc:
                raise ValueError("dubbele migratie-sleutel: " + repr(nk))
            newpc[nk] = v
            continue
        v2: list = []
        for x in v:
            xs = str(x).strip()
            if xs == k_old.strip():
                v2.append(nk)
            else:
                mx = migrate_string(xs)
                v2.append(mx if mx != xs else x)
        if nk in newpc:
            if isinstance(newpc[nk], list) and isinstance(v2, list):
                newpc[nk] = merge_lists(newpc[nk], v2)
            else:
                newpc[nk] = v2
        else:
            newpc[nk] = v2
    return newpc, n_changed


def migrate_json(path: Path, dry: bool) -> int:
    if not path.is_file():
        return 0
    raw = path.read_text(encoding="utf-8")
    d = json.loads(raw)
    pc = d.get("perCanonical")
    if not isinstance(pc, dict) or not pc:
        return 0
    newpc, n = migrate_per_canonical(pc)
    d["perCanonical"] = newpc
    if dry:
        print("  DRY", path.name, "— zou", n, "sleutel(s) wijzigen")
        return n
    bak = path.with_suffix(path.suffix + ".bak")
    shutil.copy2(path, bak)
    path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("  OK", path.name, "—", n, "sleutel(s) gemigreerd, backup:", bak.name)
    return n


def migrate_flattened(path: Path, dry: bool) -> int:
    if not path.is_file():
        return 0
    lines = path.read_text(encoding="utf-8").splitlines()
    # Header = alles vóór de eerste niet-lege, niet-#-regel (zelfde idee als build: titels sorteerbaar)
    first_title = 0
    for i, line in enumerate(lines):
        s = line.strip()
        if s and not s.startswith("#"):
            first_title = i
            break
    head = lines[:first_title]
    body = lines[first_title:]
    titles: list[str] = []
    n = 0
    for line in body:
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        new_s = migrate_string(s)
        if new_s != s:
            n += 1
        titles.append(new_s)
    titles.sort(key=str.lower)
    out = head + titles
    if dry:
        print("  DRY", path.name, "— zou", n, "titel(s) hernoemen + alfabetisch sorteren")
        return n
    bak = path.with_suffix(path.suffix + ".bak")
    shutil.copy2(path, bak)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("  OK", path.name, "—", n, "titel(s) bewerkt, alfabetisch, backup:", bak.name)
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only-json", action="store_true")
    ap.add_argument("--only-flattened", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    dry = args.dry_run
    do_json = not args.only_flattened
    do_flat = not args.only_json
    if args.only_json and args.only_flattened:
        print("Kies niet beide --only-*", file=sys.stderr)
        return 2
    print("Migreer: N. beschrijving  ->  beschrijving (N)", flush=True)
    tot = 0
    if do_json:
        tot += migrate_json(HERE / "triggers-goedgekeurd.json", dry)
        tot += migrate_json(HERE / "triggers-afgekeurd.json", dry)
    if do_flat:
        tot += migrate_flattened(HERE / "time-stamp-hoofdtitels-flattened.txt", dry)
    if not dry:
        print("Klaar. Controleer .bak en run daarna: python3 data/verwerk-triggers-naar-bundle.py", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
