#!/usr/bin/env python3
"""Auftrag P8-KORR: Duplikatzeilen in den 30 Phase-8-Zellen (Pakete 1-3) zaehlen.

Schritt `count`: je Zelle das Array mit dem cmd aus docs/phase8/submission_prep/pkg*/claims.csv
neu erzeugen (scripts/phase7_lift.py), SHA-256 gegen pkg*/SHA256SUMS, dann
`awk '!s[$0]++'`, Zahl der entfernten Zeilen gegen die Vorhersage. Ergebnis: JSON.

Aufruf (aus dem Repo-Wurzelverzeichnis):
  python3 scripts/p8korr/p8_korrektur.py count WORKDIR > counts.json
"""
import csv
import hashlib
import json
import os
import re
import resource
import shlex
import subprocess
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PRED = {  # (t, k, v): erwartete Duplikate; alle anderen 0
    (4, 29, 24): 27, (4, 29, 25): 20, (5, 18, 14): 2,
    (4, 27, 21): 4, (4, 27, 22): 3, (4, 27, 23): 2, (4, 27, 24): 2,
    (3, 27, 20): 5, (3, 27, 21): 4, (3, 27, 22): 3, (3, 27, 23): 2, (3, 27, 24): 2,
    (4, 18, 14): 2, (4, 18, 15): 3, (4, 27, 20): 5, (4, 25, 22): 9,
}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def find_data(name):
    for root, _, files in os.walk(os.path.join(REPO, "data")):
        if name in files:
            return os.path.join(root, name)
    sys.exit(f"Liste nicht gefunden: {name}")


def cells():
    out = []
    for p in (1, 2, 3):
        d = os.path.join(REPO, "docs/phase8/submission_prep", f"pkg{p}")
        sums = {}
        for line in open(os.path.join(d, "SHA256SUMS")):
            h, f = line.split()
            sums[f] = h
        for r in csv.DictReader(open(os.path.join(d, "claims.csv"))):
            cmd = re.search(r"cmd: (.*)$", r["source_detail"]).group(1)
            out.append({"pkg": p, "t": int(r["t"]), "k": int(r["k"]), "v": int(r["v"]),
                        "N": int(r["N"]), "file": r["file"], "cmd": cmd, "sha_pkg": sums[r["file"]]})
    return out


def cpu_children():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return u.ru_utime + u.ru_stime


def count(work):
    os.makedirs(work, exist_ok=True)
    for f in ("phase7_lift.py", "gen_general_tqv.py"):
        subprocess.run(["cp", os.path.join(REPO, "scripts", f), work], check=True)
    res = []
    for c in cells():
        argv = shlex.split(c["cmd"])
        i = argv.index("--reps")
        argv[i + 1] = find_data(argv[i + 1])
        c0, w0 = cpu_children(), time.time()
        subprocess.run(argv, cwd=work, check=True, stdout=subprocess.DEVNULL)
        arr = os.path.join(work, c["file"])
        s = sha(arr)
        ded = os.path.join(work, "dedup_" + c["file"])
        with open(ded, "w") as fh:
            subprocess.run(["awk", "!s[$0]++", arr], stdout=fh, check=True)
        n_ded = sum(1 for _ in open(ded))
        dup = c["N"] - n_ded
        pred = PRED.get((c["t"], c["k"], c["v"]), 0)
        key = (c["t"], c["k"], c["v"])
        new = None
        if dup > 0:
            new = os.path.join(work, f"CA_{n_ded}_{c['t']}_{c['k']}_{c['v']}.txt")
            os.replace(ded, new)
        else:
            os.remove(ded)
        res.append({**c, "sha_rebuilt": s, "sha_ok": s == c["sha_pkg"], "dup": dup, "pred": pred,
                    "match": dup == pred, "N_dedup": n_ded,
                    "dedup_file": os.path.basename(new) if new else None,
                    "sha_dedup": sha(new) if new else None,
                    "bytes_dedup": os.path.getsize(new) if new else None,
                    "cpu_s": round(cpu_children() - c0, 2), "wall_s": round(time.time() - w0, 2)})
        if dup == 0 or not new:
            os.remove(arr)
        print(f"{key} N={c['N']} sha_ok={s == c['sha_pkg']} dup={dup} pred={pred}", file=sys.stderr, flush=True)
    return res


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "count":
        sys.exit(__doc__)
    json.dump(count(sys.argv[2]), sys.stdout, indent=1)
    print()
