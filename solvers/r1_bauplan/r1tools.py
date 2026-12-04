#!/usr/bin/env python3
"""R1-BAUPLAN helpers (04.12.2026).

  r1tools.py rs Q OUT            Reed-Solomon OA(q^3; 3, q+1, q), q prime;
                                 rows (al,be,ga): cols x=0..q-1 -> al x^2+be x+ga, col q -> al
  r1tools.py addcol IN OUT       append column of zeros (to be optimised)
  r1tools.py measure FILE Q      excess profile: delta_ij(a,b)=n_ij(a,b)-q split a=b / a!=b,
                                 triple excess by pattern, repetition length L per row
"""
import sys
from collections import Counter
from itertools import combinations


def read(fn):
    with open(fn) as f:
        return [list(map(int, l.split())) for l in f if l.strip()]


def write(fn, rows):
    with open(fn, "w") as f:
        for r in rows:
            f.write(" ".join(map(str, r)) + "\n")


def rs(q):
    rows = []
    for al in range(q):
        for be in range(q):
            for ga in range(q):
                rows.append([(al * x * x + be * x + ga) % q for x in range(q)] + [al])
    return rows


def measure(rows, q):
    n, k = len(rows), len(rows[0])
    d = n - q ** 3
    out = {"N": n, "k": k, "d": d}
    eq = neq = 0
    neg = 0
    for i, j in combinations(range(k), 2):
        c = Counter((r[i], r[j]) for r in rows)
        for a in range(q):
            for b in range(q):
                e = c.get((a, b), 0) - q
                if e < 0:
                    neg += 1
                if a == b:
                    eq += e
                else:
                    neq += e
    npair = k * (k - 1) // 2
    out["pair_excess_equal"] = eq
    out["pair_excess_diff"] = neq
    out["pair_excess_total"] = eq + neq
    out["per_pair_d"] = (eq + neq) / npair
    out["share_equal"] = eq / (eq + neq) if eq + neq else float("nan")
    out["pairs_below_q"] = neg
    tex = Counter()
    unc = 0
    for J in combinations(range(k), 3):
        c = Counter(tuple(r[x] for x in J) for r in rows)
        for a in range(q):
            for b in range(q):
                for cc in range(q):
                    m = c.get((a, b, cc), 0)
                    if m == 0:
                        unc += 1
                        continue
                    s = len({a, b, cc})
                    pat = {1: "aaa", 2: "aab", 3: "abc"}[s]
                    tex[pat] += m - 1
    out["uncovered"] = unc
    out["triple_excess"] = dict(tex)
    L = Counter(max(Counter(r).values()) for r in rows)
    prof = Counter(tuple(sorted((v for v in Counter(r).values() if v > 1), reverse=True)) for r in rows)
    out["L_max_dist"] = dict(sorted(L.items()))
    out["repeat_profile_top"] = prof.most_common(8)
    return out


def main():
    cmd = sys.argv[1]
    if cmd == "rs":
        write(sys.argv[3], rs(int(sys.argv[2])))
    elif cmd == "addcol":
        write(sys.argv[3], [r + [0] for r in read(sys.argv[2])])
    elif cmd == "measure":
        for key, val in measure(read(sys.argv[2]), int(sys.argv[3])).items():
            print(f"{key}: {val}")


if __name__ == "__main__":
    main()
