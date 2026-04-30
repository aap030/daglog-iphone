#!/bin/sh
# Regenereert daglog-standalone.html van index.html + style.css + app.js
set -e
cd "$(dirname "$0")"
python3 <<'PY'
import re
from pathlib import Path
root = Path(".")
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "style.css").read_text(encoding="utf-8")
tjs = (root / "triggers-bundle.js").read_text(encoding="utf-8") if (root / "triggers-bundle.js").is_file() else ""
js = (root / "app.js").read_text(encoding="utf-8")
html = re.sub(r'\s*<link rel="stylesheet" href="style\.css" />', '', html, count=1)
html = re.sub(r'\s*<link rel="manifest" href="manifest\.json" />', '', html, count=1)
html = re.sub(r'\s*<script src="triggers-bundle\.js"></script>\s*', '', html, count=1)
html = re.sub(r'\s*<script src="app\.js"></script>\s*', '', html, count=1)
ix = html.rfind("</body>")
if ix == -1:
    raise SystemExit("no </body>")
inject = "\n<style>\n" + css + "\n</style>\n<script>\n" + tjs + "\n" + js + "\n</script>\n"
out = html[:ix] + inject + html[ix:]
out = out.replace(
    "<title>Daglog</title>",
    "<title>Daglog</title>\n  <!-- Alles-in-één voor iOS Bestanden; geen app.js/style.css ernaast nodig. -->\n  <!-- Zelfde logica als index+app.js+style; aparte localStorage-oorsprong t.o.v. de drie bestanden-versie. -->",
    1,
)
(root / "daglog-standalone.html").write_text(out, encoding="utf-8")
print("OK daglog-standalone.html", len(out), "bytes")
PY
