# Lemma B (M3, q = 3): zaehlt alle Punkttraeger A in F_3^3, die alle 81 transversalen Geraden
# (x + y + z = 0, je ein Punkt pro Schicht) treffen und keine volle Schicht enthalten, nach |A|.
# Ausgabe: [(15, 108), (16, 1296), (17, 21951), (18, 92574)]. Claude, 05.12.2026, Laufzeit ca. 1 min.
from itertools import product
from math import comb
P=[(a,b) for a in range(3) for b in range(3)]; idx={p:i for i,p in enumerate(P)}
neg=[idx[((-a)%3,(-b)%3)] for a,b in P]
add=[[idx[((P[i][0]+P[j][0])%3,(P[i][1]+P[j][1])%3)] for j in range(9)] for i in range(9)]
FULL=511; cnt={}
for X in range(FULL):
  xc=[i for i in range(9) if not X>>i&1]
  for Y in range(FULL):
    yc=[j for j in range(9) if not Y>>j&1]
    Zm=0
    for i in xc:
      for j in yc: Zm|=1<<neg[add[i][j]]
    if Zm==FULL: continue
    base=bin(X).count('1')+bin(Y).count('1')+bin(Zm).count('1')
    free=9-bin(Zm).count('1')
    for e in range(0,free):  # e extra points in Z, Z not full
      cnt[base+e]=cnt.get(base+e,0)+comb(free,e)
print(sorted(cnt.items())[:4])
