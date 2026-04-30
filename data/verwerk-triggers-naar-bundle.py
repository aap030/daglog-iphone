#!/usr/bin/env python3
"""
Leest data/triggers-goedgekeurd.json en schrijft ../triggers-bundle.js voor de webapp.
Aliassen (key lower-case) -> exacte canonicale bezigheidsstring.
Ook: DAGLOG_TRIGGER_SUGGEST_EXTRA = unieke lijst voor suggesties.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
IN_JSON = HERE / "triggers-goedgekeurd.json"
OUT_JS = REPO / "triggers-bundle.js"


def main() -> int:
    d = json.loads(IN_JSON.read_text(encoding="utf-8"))
    pc = d.get("perCanonical") or {}
    aliases: dict[str, str] = {}
    suggest: set[str] = set()

    for can, alist in pc.items():
        can = str(can).strip()
        if not can:
            continue
        suggest.add(can)
        if not isinstance(alist, list):
            continue
        for a in alist:
            a = str(a).strip()
            if not a:
                continue
            lo = a.lower()
            if lo in aliases and aliases[lo] != can:
                # laat laatste voorkomen winnen, maar waarschuw
                pass
            aliases[lo] = can
            suggest.add(a)

    al_json = json.dumps(aliases, ensure_ascii=False, sort_keys=True)
    su = sorted(suggest, key=str.lower)
    su_json = json.dumps(su, ensure_ascii=False)

    body = f"""(function () {{
  "use strict";
  /* Gegenereerd: verwerk-triggers-naar-bundle.py | bron: data/triggers-goedgekeurd.json */
  window.DAGLOG_TRIGGER_ALIASES = {al_json};
  window.DAGLOG_TRIGGER_SUGGEST_EXTRA = {su_json};
}})();
"""
    OUT_JS.write_text(body, encoding="utf-8")
    print("OK", OUT_JS, "-", len(aliases), "aliassen,", len(su), "suggest-strings", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
