#!/bin/sh
# Jalankan semua uji. Butuh: python3, playwright (pip install playwright && playwright install chromium), node.
# Uji browser memakai penyimpanan tiruan (?mock=1), tidak menyentuh Firebase asli.
cd "$(dirname "$0")/.." || exit 1
node tests/test_kin.js || exit 1
python3 -m http.server 8765 >/dev/null 2>&1 & SRV=$!
sleep 1
for t in tests/test_*.py; do echo "== $t"; timeout 300 python3 "$t" 2>&1 | tail -3; done
kill $SRV
