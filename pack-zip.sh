#!/bin/sh
# Maakt daglog-iphone.zip met alle bestanden die op de iPhone in één map moeten staan.
set -e
cd "$(dirname "$0")"
OUT="daglog-iphone.zip"
rm -f "$OUT"
zip -9 -X "$OUT" \
  index.html \
  daglog-standalone.html \
  style.css \
  app.js \
  triggers-bundle.js \
  manifest.json \
  app-icon-180.png \
  docs/IOS12-SAFARI.md \
  docs/INSTALLEREN.md \
  docs/STAP-VOOR-STAP.md \
  docs/WORKFLOW-SERVER-EN-BACK-UP.md \
  docs/OPENEN-ELKE-PLEK.md \
  docs/APP-OP-IPHONE-BESTANDEN.md \
  docs/TESTEN-BUITEN-HUIS.md
echo "Aangemaakt: $(pwd)/$OUT"
ls -la "$OUT"
