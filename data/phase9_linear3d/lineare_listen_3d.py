#!/usr/bin/env python3
"""Erzeuge die skalierten LIN-3D-Listen aus docs/extern/LIN3D_codex.md."""

import argparse
from itertools import product
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from phase9_m3_lift import FieldOps, write_reps


def build(q: int) -> list[tuple[int, int, int, int, int, int]]:
    s = isqrt(q)
    if s < 2 or s * s != q:
        raise ValueError(f"q={q} muss das Quadrat einer Primzahlpotenz sein")
    field = FieldOps(q)
    add, sub, mul = field.add, field.sub, field.mul

    def power(base: int, exponent: int) -> int:
        value = 1
        while exponent:
            if exponent % 2:
                value = mul[value][base]
            base = mul[base][base]
            exponent //= 2
        return value

    subfield = [x for x in range(q) if power(x, s) == x]
    theta = 2  # Das erste Feldelement ausserhalb {0, 1}.
    reps = []
    # Die skalierten Paare (d, z) bestehen aus der Achse d = 0 und
    # den Paaren mit d != 0 und z/d im Teilkoerper.
    dz_pairs = [(0, z) for z in range(q)]
    dz_pairs.extend((d, mul[d][t]) for d in range(1, q) for t in subfield)
    for (d, z), a, b in product(dz_pairs, range(q), range(q)):
        c = sub[z][add[a][b]]
        reps.append((add[a][d], add[b][mul[theta][c]], z, a, b, c))
    assert len(reps) == (s + 1) * q**3 - s * q**2
    return sorted(reps)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="Ausgabeordner")
    parser.add_argument("--q", type=int, action="append", help="Ordnung (wiederholbar)")
    args = parser.parse_args()
    for q in args.q or (4, 9, 16, 25):
        try:
            reps = build(q)
        except ValueError as error:
            parser.error(str(error))
        path = args.out / f"R3_q{q}_lin_m{len(reps)}.txt"
        sha = write_reps(path, reps)
        print(f"q={q} m={len(reps)} sha256={sha} -> {path}")


if __name__ == "__main__":
    main()
