#!/usr/bin/env python3
"""Erzeugt data/INDEX.csv, das Register aller Vertreterlisten unter data/ (nur Standardbibliothek).

Die Datei wird nur von diesem Skript geschrieben, nie von Hand.

  python3 scripts/make_list_index.py            # data/INDEX.csv schreiben
  python3 scripts/make_list_index.py --check    # nur vergleichen; Exit 1 bei Abweichung

Spalten: q, v, Bauart, m, Datei, sha256, bester_Stand

- Erfasst werden alle Dateien data/*/R_*.txt (Modell M(R), Tupel c d a b) und data/*/R3_*.txt
  (Modell M_3(R_3), Tupel c0 c1 c2 a b c). Die binaeren Startmatrizen in data/ccl_binary/
  (PR #88, anderes Format) sind nicht erfasst.
- q und v stammen aus dem Dateinamen (R_q<q>[_v<v>]..., R3_q<q>...); ohne _v gilt v = q.
- m ist die Zahl der Zeilen ohne Kommentar ('#') und ohne Leerzeilen.
- Bauart ergibt sich aus dem Ordner und dem Dateinamen (Tabelle BAUART unten); das erste Wort
  ist das Modell (M(R) oder M3).
- sha256 ist die Pruefsumme der Datei. Hat der Ordner eine SHA256SUMS mit einem Eintrag fuer die
  Datei, muss sie gleich sein, sonst bricht das Skript ab (Exit 2). Ordner ohne SHA256SUMS
  (derzeit data/phase7/) werden auf stderr genannt.
- bester_Stand = ja, wenn m unter allen erfassten Listen mit gleichem Modell, gleichem q, gleichem v
  und gleichem Geltungsbereich in t (M3 'tspec' gilt nur fuer das im Namen genannte t, alle anderen
  fuer alle t) minimal ist; Gleichstand ergibt mehrfach ja. Vergleich nur innerhalb des Repos, ohne
  Dominanz ueber andere v und ohne Abgleich mit ca-tools.
"""
import argparse
import csv
import glob
import hashlib
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "INDEX.csv")

BAUART = {
    "phase7": "M(R) Phase 7",
    "phase8": "M(R) Klassen ohne volle Gerade, Loeserliste",
    "phase8_repro": "M(R) Regel-Liste, Nachbau aus Beschreibung",
    "phase8_baer": "M(R) Baer-Gitter v1",
    "phase8_baer_repro": "M(R) Baer-Gitter v1, Nachbau",
    "phase8_baer_v2": "M(R) Baer-Gitter v2",
    "phase8_baer_v3": "M(R) Baer-Gitter v3",
    "phase8_q16_hybrid": "M(R) Spur-Baer-Hybrid",
    "phase9_explore": "M(R) Spur-Gitter",
    "phase9_m3": "M3",
}


def bauart(folder, fname, first_comment):
    if folder not in BAUART:
        sys.exit(f"unbekannter Ordner {folder}: BAUART in {__file__} ergaenzen")
    b = BAUART[folder]
    if folder == "phase7" and "CP-SAT" in first_comment:
        b += ", CP-SAT"
    if folder == "phase9_m3":
        mt = re.search(r"_t(\d+)_tspec_", fname)
        if mt:
            b += f" tspec t={mt.group(1)}"
        elif "_fullbg3_" in fname:
            b += " full-bg3"
            if "_opt_paws_" in fname:
                b += ", k-Block + PAWS"
            elif "_det_" in fname:
                b += ", deterministisch"
            else:
                b += ", Loeserliste"
        else:
            sys.exit(f"unbekannte M3-Liste {fname}")
    return b


def read_sums(folder_path):
    path = os.path.join(folder_path, "SHA256SUMS")
    if not os.path.isfile(path):
        return None
    sums = {}
    with open(path) as fh:
        for line in fh:
            parts = line.split()
            if len(parts) == 2:
                sums[os.path.basename(parts[1].lstrip("*"))] = parts[0]
    return sums


def collect():
    rows = []
    for folder_path in sorted(glob.glob(os.path.join(ROOT, "data", "*"))):
        if not os.path.isdir(folder_path):
            continue
        folder = os.path.basename(folder_path)
        files = sorted(glob.glob(os.path.join(folder_path, "R_*.txt")) +
                       glob.glob(os.path.join(folder_path, "R3_*.txt")))
        if not files:
            continue
        sums = read_sums(folder_path)
        if sums is None:
            print(f"Hinweis: data/{folder}/ hat keine SHA256SUMS, sha256 nicht abgeglichen", file=sys.stderr)
        for path in files:
            fname = os.path.basename(path)
            mq = re.match(r"R3?_q(\d+)(?:_v(\d+))?", fname)
            if not mq:
                sys.exit(f"Dateiname nicht lesbar: {fname}")
            q = int(mq.group(1))
            v = int(mq.group(2)) if mq.group(2) else q
            raw = open(path, "rb").read()
            sha = hashlib.sha256(raw).hexdigest()
            if sums is not None:
                if fname not in sums:
                    sys.exit(f"data/{folder}/{fname} fehlt in SHA256SUMS")
                if sums[fname] != sha:
                    print(f"SHA-256 weicht ab: data/{folder}/{fname}", file=sys.stderr)
                    sys.exit(2)
            text = raw.decode("utf-8")
            first_comment = ""
            m = 0
            for line in text.splitlines():
                s = line.strip()
                if s.startswith("#"):
                    first_comment = first_comment or s
                    continue
                if s.split("#")[0].strip():
                    m += 1
            rows.append({"q": q, "v": v, "Bauart": bauart(folder, fname, first_comment), "m": m,
                         "Datei": f"data/{folder}/{fname}", "sha256": sha})
    return rows


def mark_best(rows):
    def key(r):
        model = r["Bauart"].split()[0]
        mt = re.search(r"tspec t=(\d+)", r["Bauart"])
        return (model, r["q"], r["v"], mt.group(1) if mt else "alle")
    best = {}
    for r in rows:
        k = key(r)
        best[k] = min(best.get(k, r["m"]), r["m"])
    for r in rows:
        r["bester_Stand"] = "ja" if r["m"] == best[key(r)] else "nein"


def render(rows):
    rows.sort(key=lambda r: (r["Bauart"].split()[0], r["q"], r["v"], r["m"], r["Datei"]))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["q", "v", "Bauart", "m", "Datei", "sha256", "bester_Stand"],
                       lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="data/INDEX.csv nur vergleichen")
    args = ap.parse_args()
    rows = collect()
    mark_best(rows)
    out = render(rows)
    if args.check:
        cur = open(OUT).read() if os.path.isfile(OUT) else ""
        if cur != out:
            print("data/INDEX.csv ist nicht aktuell: python3 scripts/make_list_index.py", file=sys.stderr)
            return 1
        print(f"data/INDEX.csv aktuell ({len(rows)} Listen)")
        return 0
    with open(OUT, "w", newline="") as fh:
        fh.write(out)
    print(f"data/INDEX.csv geschrieben ({len(rows)} Listen)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
