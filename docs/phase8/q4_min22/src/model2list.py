#!/usr/bin/env python3
"""Reads CaDiCaL output (v-lines) and prints the representatives with x = 1. Usage: model2list.py q solver.out"""
import sys
q = int(sys.argv[1]); pos = set()
for l in open(sys.argv[2]):
    if l.startswith("v "): pos.update(int(t) for t in l.split()[1:] if int(t) > 0)
for v in sorted(p for p in pos if p <= q ** 4):
    v -= 1; b = v % q; v //= q; a = v % q; v //= q; d = v % q; c = v // q
    print(c, d, a, b)
