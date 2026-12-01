#!/usr/bin/env bash
# P8-PILOT Schritt 4: Release-Anhang ohne Anmeldung mit dem Werkzeug von ca-tools holen und den
# SHA-256 der kanonischen Form vergleichen (prueft Weiterleitung github.com -> Asset-Host und Zip-Mitglied).
#   scripts/p8pilot/check_release.sh PFAD/ca-tools
# Exit 0 = Hash gleich. Ohne Token: GH_TOKEN/GITHUB_TOKEN werden geleert.
CAT=$1
LOC='https://github.com/Justus42/covering-arrays-theory/releases/download/p8-pilot-2026-12/CA_1359872_5_18_16.zip::CA_1359872_5_18_16.txt'
SHA=78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837
OUT=$(mktemp -d)/CA_1359872_5_18_16.txt
env -u GH_TOKEN -u GITHUB_TOKEN python3 -I "$CAT/tools/external_array.py" --fetch "$LOC" "$SHA" "$OUT"; e=$?
echo "external_array --fetch exit $e"
[ -f "$OUT" ] && sha256sum "$OUT"
exit $e
