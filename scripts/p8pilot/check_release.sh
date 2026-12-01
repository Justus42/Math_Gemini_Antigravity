#!/usr/bin/env bash
# P8-PILOT Schritt 4: Release-Anhang ohne Anmeldung mit den Funktionen von ca-tools
# (tools/external_array.py: download, canonicalize_stream) holen und den SHA-256 der kanonischen
# Form vergleichen. `--fetch` geht erst, wenn das Array in table/EXTERNAL.csv steht (liest dort v).
#   scripts/p8pilot/check_release.sh PFAD/ca-tools
# Exit 0 = Hash gleich. GH_TOKEN/GITHUB_TOKEN werden geleert.
CAT=$1
env -u GH_TOKEN -u GITHUB_TOKEN python3 -I - "$CAT/tools" <<'PY'
import os, sys, tempfile, time
sys.path.insert(0, sys.argv[1])
import external_array as ea
LOC = "https://github.com/Justus42/covering-arrays-theory/releases/download/p8-pilot-2026-12/CA_1359872_5_18_16.zip::CA_1359872_5_18_16.txt"
WANT = "78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837"
t0 = time.time()
with tempfile.TemporaryDirectory(prefix="caext-") as tmp:
    raw = ea.download(LOC, tmp)
    n, k, sha, _ = ea.canonicalize_stream(raw, 16, os.path.join(tmp, "out.txt"))
print("N=%d k=%d sha256=%s %s (%.1f s)" % (n, k, sha, "GLEICH" if sha == WANT else "VERSCHIEDEN", time.time() - t0))
sys.exit(0 if sha == WANT and (n, k) == (1359872, 18) else 1)
PY
