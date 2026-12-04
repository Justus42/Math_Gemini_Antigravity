# Claude 04.12.2026, Status C: B2-Summenform (R2_R3_KOPPLUNG.md (5.1), ohne Restterm) bei t0 >= q,
# fortgesetzt mit dem Symbolschnitt Delta(t,t+2,q) >= q * Delta(t-1,t+1,q).
# Ausgabe: bestes t0 und die Schranke Delta(t0)/q^t0, also Delta(t,t+2,q) >= Wert * q^t fuer alle t >= t0.
from fractions import Fraction as F
from math import comb
for q in (2,3,4,5,7,9,11,25,101):
    best=None
    for t in range(q, 8*q+8):
        n=t+1; s=q-1; J=comb(n,2); D=q**t*s*(n-q)
        x=-(-D//(q*t+q*J-n*s))
        d=F(x,q**t)
        if best is None or d>best[1]: best=(t,d)
    t,d=best
    print(f"q={q}: t0={t}, Delta/q^t >= {float(d):.5f}, q*Wert = {float(q*d):.4f}")
