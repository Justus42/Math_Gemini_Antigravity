#!/usr/bin/env python3
"""Gegenprobe zu docs/phase8/q4_min22/NOTIZ.md: Modell M(R), q = 4, v = 4, gibt es eine Liste mit |R| <= m?

Geschrieben vom Pruefer (Claude Fable 5.2, zweite Instanz), ohne Code aus docs/phase8/q4_min22/src/.
- Definition von M(R) direkt aus scripts/phase7_lift.py (m_rows, uncovered_pairs, GeneralGF).
- 240 Abdeckungsklauseln aus dieser Definition, "hoechstens m" und viermal "hoechstens 5" als Totalizer
  (pysat), nicht als Sinz-Zaehler.
- Die 32 Faelle aX_bEF nach NOTIZ.md Abschnitt 4: a-Symbole 0, 1 und b-Symbole 0, 1 mit je hoechstens
  5 Vertretern; a-Symbol 0 belegt d = 0, a-Symbol 1 belegt d = X (X in {0, 1}); b-Symbol 0 belegt d = E,
  b-Symbol 1 belegt d = F (E, F in 0..3).
- Ausgabe je Fall: SAT (mit |R| und Zahl ungedeckter Paare nach dem Pruefer des Repos) oder UNSAT.
  UNSAT ist hier eine Loeseraussage ohne Zertifikat.

Abhaengigkeit: python-sat (pip install python-sat), getestet mit 1.9.dev25, Python 3, 2 Kerne.
Aufruf von der Wurzel des Repos:
    python3 scripts/pruefer/q4_indep.py 21 /tmp/q4_m21.txt              # erwartet: 32 Zeilen UNSAT
    python3 scripts/pruefer/q4_indep.py 22 /tmp/q4_m22.txt              # erwartet: 29 SAT (unc=0), 3 UNSAT
    python3 scripts/pruefer/q4_indep.py 21 /tmp/q4_m21_g.txt glucose4   # zweiter Loeser
Loeser: drittes Argument, Vorgabe cadical195 (CaDiCaL 1.9.5). Fertige Faelle in der Ausgabedatei werden
uebersprungen. Exit 0, wenn m = 21 und alle 32 Faelle UNSAT sind, oder m != 21; sonst Exit 1."""
import itertools
import multiprocessing as mp
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import phase7_lift as PL  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Solver  # noqa: E402

Q = 4
FIELD = PL.GeneralGF(Q)
REPS = list(itertools.product(range(Q), repeat=4))  # (c, d, a, b)
VAR = {r: i + 1 for i, r in enumerate(REPS)}
ROWS = dict(zip(REPS, PL.m_rows(REPS, Q, FIELD)))  # Zeilen von M(R) nach der Definition des Repos


def base_clauses():
    cl = []
    for i, j in itertools.combinations(range(Q + 2), 2):
        for s in range(Q):
            for t in range(Q):
                cl.append([VAR[r] for r in REPS if ROWS[r][i] == s and ROWS[r][j] == t])
    assert len(cl) == 15 * 16 and all(cl)
    return cl


def solve_case(job):
    (X, E, F), m, out, solver = job
    cl = base_clauses()
    top = len(REPS)

    def atmost(lits, k):
        nonlocal top
        enc = CardEnc.atmost(lits=lits, bound=k, top_id=top, encoding=EncType.totalizer)
        top = max(top, enc.nv)
        cl.extend(enc.clauses)

    atmost(list(VAR.values()), m)
    for pos in (2, 3):  # a-Seite, b-Seite
        for sym in (0, 1):
            atmost([VAR[r] for r in REPS if r[pos] == sym], 5)

    def full(pos, sym, d):  # Symbol sym belegt jeden Punkt der Waagerechten d
        for c in range(Q):
            cl.append([VAR[r] for r in REPS if r[0] == c and r[1] == d and r[pos] == sym])

    full(2, 0, 0)
    full(2, 1, X)
    full(3, 0, E)
    full(3, 1, F)
    t0 = time.time()
    with Solver(name=solver, bootstrap_with=cl) as S:
        sat = S.solve()
        info = ""
        if sat:
            mod = set(v for v in S.get_model() if 0 < v <= len(REPS))
            R = [r for r in REPS if VAR[r] in mod]
            info = f" |R|={len(R)} unc={PL.uncovered_pairs(PL.m_rows(R, Q, FIELD), Q)}"
    line = f"a{X}_b{E}{F} m={m} {'SAT' if sat else 'UNSAT'}{info} {solver} {time.time() - t0:.1f}s"
    with open(out, "a") as fh:
        fh.write(line + "\n")
    return line


def main():
    m, out = int(sys.argv[1]), sys.argv[2]
    solver = sys.argv[3] if len(sys.argv) > 3 else "cadical195"
    done = set()
    if os.path.exists(out):
        done = {ln.split()[0] for ln in open(out)}
    jobs = [((X, E, F), m, out, solver) for X in (0, 1) for E in range(Q) for F in range(Q)
            if f"a{X}_b{E}{F}" not in done]
    with mp.Pool(2) as pool:
        for line in pool.imap_unordered(solve_case, jobs):
            print(line, flush=True)
    res = [ln.split()[2] for ln in open(out)]
    print(f"m={m}: {res.count('UNSAT')} UNSAT, {res.count('SAT')} SAT, {len(res)} Faelle")
    if m == 21 and not (len(res) == 32 and res.count("UNSAT") == 32):
        sys.exit(1)


if __name__ == "__main__":
    main()
