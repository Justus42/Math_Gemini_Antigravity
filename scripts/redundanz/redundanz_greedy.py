#!/usr/bin/env python3
"""Gierige Zeilenstreichung mit Neubelegung freier Eintraege (Auftrag B, Schritt 2).

Eigenes Programm, nur numpy. Messung, kein Rekordversuch.

Phase A (je Lauf): Zeilen in Zufallsreihenfolge; eine Zeile wird gestrichen, wenn jedes ihrer
  Tupel (je Spaltentripel) noch mindestens ein zweites Mal vorkommt.
Phase B (je Lauf, danach): fuer jede lebende Zeile r (Zufallsreihenfolge) werden ihre genau einmal
  getroffenen Tupel einzeln durch Umbelegen eines freien Eintrags einer anderen Zeile s abgedeckt.
  Frei heisst: jedes Tupel von s, das den Eintrag enthaelt, kommt sonst noch einmal vor, und
  keines davon haengt allein an r. Gelingt das fuer alle Tupel von r, wird r gestrichen; sonst
  werden die Aenderungen dieses Versuchs zurueckgenommen. Wiederholt, bis eine ganze Runde ohne
  Streichung bleibt.

Abdeckung bleibt nach jedem Schritt vollstaendig (Invariante, am Ende per Zaehlung geprueft und
extern mit verifiers/ nachgezaehlt).

  redundanz_greedy.py --array CA_972_3_11_9.txt --v 9 --q 9 --runs 100 --cpu-limit 1680 \
      --seed 20261130 --out-dir OUT
"""
import argparse
import itertools
import json
import os
import random
import time

import numpy as np


class State:
    def __init__(self, a, v):
        self.a = a.copy()
        self.n, self.k = a.shape
        self.v = v
        self.trip = list(itertools.combinations(range(self.k), 3))
        self.by_col = [[ti for ti, t in enumerate(self.trip) if c in t] for c in range(self.k)]
        self.codes = np.empty((self.n, len(self.trip)), dtype=np.int64)
        for ti in range(len(self.trip)):
            self.recode_col(ti)
        self.cnt = np.stack([np.bincount(self.codes[:, ti], minlength=v ** 3) for ti in range(len(self.trip))])
        self.alive = np.ones(self.n, dtype=bool)
        self.changes = 0

    def recode_col(self, ti, rows=None):
        i, j, l = self.trip[ti]
        v = self.v
        if rows is None:
            self.codes[:, ti] = self.a[:, i] * v * v + self.a[:, j] * v + self.a[:, l]
        else:
            self.codes[rows, ti] = self.a[rows, i] * v * v + self.a[rows, j] * v + self.a[rows, l]

    def code(self, ti, s, c, val):
        i, j, l = self.trip[ti]
        row = self.a[s]
        x = val if c == i else row[i]
        y = val if c == j else row[j]
        z = val if c == l else row[l]
        return int(x * self.v * self.v + y * self.v + z)

    def deletable(self, r):
        return bool((self.cnt[np.arange(len(self.trip)), self.codes[r]] >= 2).all())

    def delete(self, r):
        self.cnt[np.arange(len(self.trip)), self.codes[r]] -= 1
        self.alive[r] = False

    def set_entry(self, s, c, val):
        tis = self.by_col[c]
        old = self.codes[s, tis].copy()
        self.cnt[tis, old] -= 1
        self.a[s, c] = val
        for ti in tis:
            self.recode_col(ti, [s])
        self.cnt[tis, self.codes[s, tis]] += 1
        self.changes += 1
        return old

    def free_for(self, s, c, r):
        """Eintrag (s, c) darf umbelegt werden, ohne Abdeckung zu verlieren und ohne r zu brauchen."""
        tis = self.by_col[c]
        old = self.codes[s, tis]
        cn = self.cnt[tis, old]
        need = np.where(old == self.codes[r, tis], 3, 2)
        return bool((cn >= need).all())

    def try_remove(self, r, rng):
        log = []
        uniq = np.flatnonzero(self.cnt[np.arange(len(self.trip)), self.codes[r]] == 1)
        alive_idx = np.flatnonzero(self.alive)
        for ti in uniq.tolist():
            if self.cnt[ti, self.codes[r, ti]] >= 2:
                continue  # durch eine fruehere Umbelegung schon gedeckt
            i, j, l = self.trip[ti]
            tgt = {i: self.a[r, i], j: self.a[r, j], l: self.a[r, l]}
            done = False
            cols = [i, j, l]
            rng.shuffle(cols)
            for f in cols:
                o1, o2 = [c for c in (i, j, l) if c != f]
                m = alive_idx[(self.a[alive_idx, o1] == tgt[o1]) & (self.a[alive_idx, o2] == tgt[o2])]
                m = m[m != r]
                m = m.tolist()
                rng.shuffle(m)
                for s in m:
                    if self.free_for(s, f, r):
                        log.append((s, f, int(self.a[s, f])))
                        self.set_entry(s, f, int(tgt[f]))
                        done = True
                        break
                if done:
                    break
            if not done:
                for s, f, val in reversed(log):
                    self.set_entry(s, f, val)
                self.changes -= 2 * len(log)
                return False
        assert self.deletable(r)
        self.delete(r)
        return True

    def covered(self):
        cnt = np.stack([np.bincount(self.codes[self.alive, ti], minlength=self.v ** 3)
                        for ti in range(len(self.trip))])
        return bool((cnt >= 1).all()) and bool((cnt == self.cnt).all())


def run(a0, v, q, seed, phase_b, deadline):
    rng = random.Random(seed)
    st = State(a0, v)
    order = list(range(st.n))
    rng.shuffle(order)
    for r in order:
        if st.deletable(r):
            st.delete(r)
    n_a = int(st.alive.sum())
    del_a = np.flatnonzero(~st.alive).tolist()
    if not phase_b:
        return st, n_a, del_a, None
    rounds = 0
    while time.process_time() < deadline:
        rounds += 1
        order = np.flatnonzero(st.alive).tolist()
        rng.shuffle(order)
        gained = 0
        for r in order:
            if time.process_time() >= deadline:
                break
            if st.try_remove(r, rng):
                gained += 1
        if gained == 0:
            break
    return st, n_a, del_a, rounds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--array", required=True)
    ap.add_argument("--v", type=int, required=True)
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--runs", type=int, default=100)
    ap.add_argument("--cpu-limit", type=float, default=1680.0)
    ap.add_argument("--seed", type=int, default=20261130)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    a0 = np.loadtxt(args.array, dtype=np.int64, ndmin=2)
    t0 = time.process_time()
    deadline = t0 + args.cpu_limit
    res_a, res_b = [], []
    best = None
    # Phase A allein, 100 Laeufe
    for i in range(args.runs):
        st, n_a, del_a, _ = run(a0, args.v, args.q, args.seed + i, False, deadline)
        res_a.append({"seed": args.seed + i, "N": n_a, "deleted": del_a})
    # Phase A + B, so viele Laeufe wie das CPU-Budget zulaesst (hoechstens --runs)
    for i in range(args.runs):
        if time.process_time() >= deadline:
            break
        st, n_a, del_a, rounds = run(a0, args.v, args.q, args.seed + 1000 + i, True, deadline)
        n_b = int(st.alive.sum())
        ok = st.covered()
        deleted = np.flatnonzero(~st.alive).tolist()
        res_b.append({"seed": args.seed + 1000 + i, "N_after_A": n_a, "N": n_b, "rounds": rounds,
                      "changes": st.changes, "covered": ok, "deleted": deleted,
                      "cpu_end": round(time.process_time() - t0, 1)})
        print(f"run {i} seed {args.seed + 1000 + i}: N={n_b} changes={st.changes} covered={ok} "
              f"cpu={time.process_time() - t0:.0f}s", flush=True)
        if ok and (best is None or n_b < best[0]):
            best = (n_b, st.a[st.alive].copy(), args.seed + 1000 + i)
    if best is not None:
        n_b, arr, seed = best
        path = os.path.join(args.out_dir, f"best_N{n_b}_seed{seed}.txt")
        np.savetxt(path, arr, fmt="%d", delimiter=" ")
    with open(os.path.join(args.out_dir, "runs.json"), "w") as fh:
        json.dump({"phase_a": res_a, "phase_ab": res_b, "cpu_total": time.process_time() - t0}, fh)
    print(json.dumps({"phase_a_N": sorted(set(r["N"] for r in res_a)),
                      "phase_ab_N": [r["N"] for r in res_b],
                      "cpu_total": round(time.process_time() - t0, 1)}))


if __name__ == "__main__":
    main()
