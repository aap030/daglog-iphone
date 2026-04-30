#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Interactief door extra triggers (uit trigger-kandidaten-review.csv).
Vraag per regel:  hoofdtitel  -->  trigger  ?
  j = ja, alias opslaan
  n = nee, permanent onthouden (nooit meer dezelfde vraag)
  back = laatste antwoord ongedaan + die vraag opnieuw
  q = stop (alles tussentijds al opgeslagen)

  python3 data/review-triggers-tui.py

Eerst CSV genereren:  python3 data/build-trigger-kandidaten.py
Daarna bundle:         python3 data/verwerk-triggers-naar-bundle.py
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
REVIEW_CSV = HERE / "trigger-kandidaten-review.csv"
APPROVED_PATH = HERE / "triggers-goedgekeurd.json"
REJECTED_PATH = HERE / "triggers-afgekeurd.json"


def load_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def ensure_rejected_template() -> None:
    if REJECTED_PATH.is_file():
        return
    REJECTED_PATH.write_text(
        json.dumps(
            {
                "version": 1,
                "opmerking": "Afgekeurde kandidaten per hoofd titel (niet opnieuw vragen)",
                "perCanonical": {},
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def save_approved(d: dict) -> None:
    d.setdefault("version", 1)
    d.setdefault("opmerking", "Goedgekeurde korte triggers (review + handmatig)")
    d.setdefault("perCanonical", {})
    if not isinstance(d.get("perCanonical"), dict):
        d["perCanonical"] = {}
    APPROVED_PATH.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def save_rejected(d: dict) -> None:
    d.setdefault("version", 1)
    d.setdefault("opmerking", "Afgekeurde kandidaten (niet opnieuw vragen)")
    d.setdefault("perCanonical", {})
    if not isinstance(d.get("perCanonical"), dict):
        d["perCanonical"] = {}
    REJECTED_PATH.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def nrm(s: str) -> str:
    return (s or "").strip().lower()


def in_list_loose(needle: str, lst: list | None) -> bool:
    n = nrm(needle)
    if not n or not lst:
        return False
    for x in lst:
        if nrm(x) == n:
            return True
    return False


def remove_loose(needle: str, lst: list) -> bool:
    n = nrm(needle)
    for j, x in enumerate(list(lst)):
        if nrm(x) == n:
            del lst[j]
            return True
    return False


def read_csv_dedup() -> list[tuple[str, str]]:
    # CSV: hoofd_titel;kandidaat — eerste kolom = vaste titel, tweede = type-voorstel
    with REVIEW_CSV.open("r", encoding="utf-8", newline="") as f:
        r = csv.reader(f, delimiter=";")
        next(r, None)
        out: list[tuple[str, str]] = []
        seen: set[tuple[str, str]] = set()
        for row in r:
            if len(row) < 2:
                continue
            hoofd_titel, kandidaat = (row[0] or "").strip(), (row[1] or "").strip()
            if not hoofd_titel or not kandidaat:
                continue
            k = (nrm(hoofd_titel), nrm(kandidaat))
            if k in seen:
                continue
            seen.add(k)
            out.append((hoofd_titel, kandidaat))
    return out


def already_dec(
    canon: str,
    trig: str,
    approved_pc: dict,
    rejected_pc: dict,
) -> str | None:
    ap = approved_pc.get(canon) or []
    rj = rejected_pc.get(canon) or []
    if in_list_loose(trig, ap):
        return "j"
    if in_list_loose(trig, rj):
        return "n"
    return None


def add_approved(d: dict, canon: str, trig: str) -> None:
    p = d.setdefault("perCanonical", {})
    p.setdefault(canon, [])
    lst = p[canon]
    if not isinstance(lst, list):
        lst = []
        p[canon] = lst
    t = trig.strip()
    if not t:
        return
    if not in_list_loose(t, lst):
        lst.append(t)


def run() -> int:
    if not REVIEW_CSV.is_file():
        print("Geen " + str(REVIEW_CSV), file=sys.stderr)
        print("  Draai:  python3 " + str(HERE / "build-trigger-kandidaten.py"), file=sys.stderr)
        return 1

    ensure_rejected_template()
    rows = read_csv_dedup()
    n_csv = len(rows)
    print("CSV: " + str(REVIEW_CSV), flush=True)
    print("Regels (unieke paren): " + str(n_csv), flush=True)
    if not rows:
        print("CSV is leeg — eerst: python3 " + str(HERE / "build-trigger-kandidaten.py"), flush=True)
        return 1

    a_root = load_json(APPROVED_PATH)
    if "perCanonical" not in a_root or not isinstance(a_root.get("perCanonical"), dict):
        a_root = {
            "version": 1,
            "opmerking": "Goedgekeurde korte triggers",
            "perCanonical": {},
        }
    r_root = load_json(REJECTED_PATH)
    if "perCanonical" not in r_root or not isinstance(r_root.get("perCanonical"), dict):
        r_root = {
            "version": 1,
            "opmerking": "Afgekeurde kandidaten",
            "perCanonical": {},
        }

    apc = a_root["perCanonical"]
    rpc = r_root["perCanonical"]

    queue: list[tuple[str, str]] = []
    n_gelijk = 0
    n_al_ingevuld = 0
    for c, t in rows:
        if nrm(t) == nrm(c):
            n_gelijk += 1
            continue
        if already_dec(c, t, apc, rpc) is not None:
            n_al_ingevuld += 1
            continue
        queue.append((c, t))

    n_total = len(queue)
    if n_total == 0:
        print(
            "Geen open paren. Alles is al beoordeeld, of elke kandidaat is hetzelfde als de hoofdtitel (dan slaan we die regel over).",
            flush=True,
        )
        print(
            "  Overgeslagen: zelfde als titel: "
            + str(n_gelijk)
            + "  |  al in goed- of afkeur-JSON: "
            + str(n_al_ingevuld)
            + "  |  Totaal in CSV: "
            + str(n_csv),
            flush=True,
        )
        print("  " + str(APPROVED_PATH) + "  " + str(REJECTED_PATH), flush=True)
        return 0

    from collections import defaultdict

    by_canon = defaultdict(list)
    for c, t in queue:
        by_canon[c].append(t)
    canons_order: list = []
    seen2 = set()
    for c, t in queue:
        if c not in seen2:
            canons_order.append(c)
            seen2.add(c)
    # platte wachtrij in volgorde: per hoofd titel, triggers in CSV-volgorde
    flat: list[tuple[str, str]] = []
    for c in canons_order:
        for t in by_canon[c]:
            if already_dec(c, t, apc, rpc) is None:
                flat.append((c, t))
    n_total = len(flat)
    if n_total == 0:
        print("Alles (her)berekend: niets te doen.")
        return 0

    # stack: (index in flat, canon, trigger, "j"/"n")
    stack: list[tuple[int, str, str, str]] = []
    idx = 0

    print("Open: ~" + str(n_total) + " paren.  j=ja  n=nee (nooit)  back  q=stop\n")

    def refresh_refs() -> None:
        a_root["perCanonical"] = a_root.get("perCanonical", {})
        r_root["perCanonical"] = r_root.get("perCanonical", {})
        if not isinstance(a_root["perCanonical"], dict):
            a_root["perCanonical"] = {}
        if not isinstance(r_root["perCanonical"], dict):
            r_root["perCanonical"] = {}

    while idx < n_total:
        can, tr = flat[idx]
        refresh_refs()
        if already_dec(can, tr, a_root["perCanonical"], r_root["perCanonical"]):
            idx += 1
            continue
        rem = n_total - idx
        # Eenvoud: hoofdtitel  -->  trigger
        one = can.replace("\n", " ")
        two = tr.replace("\n", " ")
        print()
        print(one + "  -->  " + two + "  ?")
        print("Nog ~" + str(rem) + "  (j=ja, n=nee+onthoud, back, q=stop)\n")

        while True:
            try:
                line = input("j/n/back/q > ").strip()
            except EOFError:
                print(
                    "\nGeen toetsinvoer (einde regel) — draai dit in **Terminal** (niet: Run zonder terminaal). Voorbeeld:\n"
                    f"  cd {REPO!s}\n  python3 data/review-triggers-tui.py",
                    flush=True,
                )
                return 1
            except KeyboardInterrupt:
                print(
                    "\nAfgebroken (Ctrl-C). Opgeslagen: tussentijds al weggeschreven. Opnieuw = zelfde commando.",
                    flush=True,
                )
                return 0
            lo = line.lower()
            if lo in ("j", "ja", "y", "yes"):
                refresh_refs()
                rcp = r_root["perCanonical"]
                if in_list_loose(tr, rcp.get(can, [])):
                    remove_loose(tr, rcp.setdefault(can, []))
                add_approved(a_root, can, tr)
                save_approved(a_root)
                save_rejected(r_root)
                stack.append((idx, can, tr, "j"))
                idx += 1
                break
            if lo in ("n", "nee", "no", "nope"):
                refresh_refs()
                acp = a_root["perCanonical"]
                if in_list_loose(tr, acp.get(can, [])):
                    remove_loose(tr, acp.setdefault(can, []))
                rcp2 = r_root["perCanonical"]
                rcp2.setdefault(can, [])
                if not in_list_loose(tr, rcp2[can]):
                    rcp2[can].append(tr.strip())
                save_approved(a_root)
                save_rejected(r_root)
                stack.append((idx, can, tr, "n"))
                idx += 1
                break
            if lo == "back":
                if not stack:
                    print("  (Geen eerdere beoordeling in deze sessie.)\n")
                    continue
                oidx, c0, t0, w = stack.pop()
                refresh_refs()
                if w == "j":
                    rma = a_root["perCanonical"].setdefault(c0, [])
                    if remove_loose(t0, rma) and (not a_root["perCanonical"].get(c0)):
                        a_root["perCanonical"].pop(c0, None)
                else:
                    rmr = r_root["perCanonical"].setdefault(c0, [])
                    if remove_loose(t0, rmr) and (not r_root["perCanonical"].get(c0)):
                        r_root["perCanonical"].pop(c0, None)
                save_approved(a_root)
                save_rejected(r_root)
                idx = oidx
                print("  → Ongedaan. Dezelfde vraag (of opnieuw kiezen) voor dit par.\n")
                break
            if lo in ("q", "quit", "stop"):
                print("Gestopt.  Opnieuw:  python3 " + str(HERE / "review-triggers-tui.py"))
                print("Bundle:    python3 " + str(HERE / "verwerk-triggers-naar-bundle.py"))
                return 0
            if not lo:
                print("  Typ j (ja), n (nee, onthouden), back, of q. Geen lege regel — dat doet niks.\n")
                continue
            if lo == "help" or lo == "h" or lo == "?":
                print("  j = ja, n = nee, back = ongedaan, q = stop\n")
                continue
            print("  Ongeldig. Typ: j, n, back, q\n")

    print("Klaar. Goedgekeurd:  " + str(APPROVED_PATH))
    print("Afgekeurd:  " + str(REJECTED_PATH))
    print("Bundle:     python3 " + str(HERE / "verwerk-triggers-naar-bundle.py"))
    return 0
if __name__ == "__main__":
    raise SystemExit(run())
