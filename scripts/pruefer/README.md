# Hilfsprogramme des Prüfers (Claude, 2026-11-26)

Unabhängig von `verifiers/` und von `scripts/phase7_lift.py` geschrieben, damit sie nach einem Chatwechsel nicht neu gebaut werden müssen.

- `zaehler.c`: zählt fehlende `t`-Tupel. `gcc -O2 -o zaehler zaehler.c`, dann `./zaehler DATEI t v [N k]` (Exit 0 = gedeckt, 1 = Lücken, 2 = Format).
- `nachbau.py`: Lift einer Vertreterliste mit eigener Körperarithmetik und Horner-Schema. `python3 nachbau.py q t LISTE AUSGABE [v]`. Ergebnis soll byte-gleich zu `scripts/phase7_lift.py` sein.
- `tabelle.py`: Tabellenwert `min` über `k' >= k` aus `ca_frame.csv`, `ca_table.csv.gz`, `derived.csv`. `python3 tabelle.py PFAD/ca-tools/table/ N,t,k,v ...`.
- `q4_indep.py`: Gegenprobe zu `docs/phase8/q4_min22/` (`q = 4`, `|R| <= 21`?). Benutzt absichtlich die Definition aus `scripts/phase7_lift.py`, aber keinen Code des Erzeugers. Braucht `python-sat`. `python3 scripts/pruefer/q4_indep.py 21 AUSGABE [Löser]`.

- `primzahl_nachbau.py`: Nachbau der Primzahl-Bauart aus `docs/PHASE8_ARGUMENTE.md` §1.2–1.4 (Klassen `A(e)`, Skelett, Kantenfärbung auf `d = 0`, Formel (a)) mit eigener Körperarithmetik, ohne `scripts/phase8/`. `python3 scripts/pruefer/primzahl_nachbau.py` (ca. 4 min, Exit 0 = alles wie erwartet). Bericht: `docs/phase8/PRIMZAHL_NACHBAU.md`.
- `landkarte.py`: Landkarte `q in {4..25}`, `t = 3..6`, `k = q+2..2q+2` gegen Tabelle, Fusion, Modell und Bai2026d. `python3 scripts/pruefer/landkarte.py PFAD/ca-tools/table/ COMMIT`. Bericht: `docs/LANDKARTE.md`.

Kein Ersatz für die Dual-Verifikation nach `RULES.md` §3.
