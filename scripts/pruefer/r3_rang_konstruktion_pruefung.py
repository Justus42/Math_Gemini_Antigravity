# Claude 04.12.2026: eigene Pruefung von O4a (Ueberdeckung fuer JEDE Wahl der T_i) an kleinen Primkoerpern,
# einschliesslich entarteter Abbildungen (Null, Rang 1, gleiche Abbildungen), und Vergleich der Groesse mit O4b.
import random, itertools, numpy as np
from fractions import Fraction
from math import prod
def rank_mod(M,s):
    M=[r[:] for r in M]; r=0; rows=len(M); cols=len(M[0]) if M else 0
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i][c]%s),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; inv=pow(M[r][c],-1,s); M[r]=[x*inv%s for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]%s:
                a=M[i][c]; M[i]=[(x-a*y)%s for x,y in zip(M[i],M[r])]
        r+=1
    return r
def build(s,n,maps):
    q=s+1; U=[(1,a) for a in range(s)]+[(0,1)]
    vec=[[tuple((T[0][k]*u[0]+T[1][k]*u[1])%s for k in range(n+1)) for u in U] for T in maps]
    A=[w for w in itertools.product(range(q),repeat=n) if rank_mod([list(vec[i][a]) for i,a in enumerate(w)],s)<n]
    return A
def covers(A,q,n):
    S=set(A)
    for i,j in itertools.combinations(range(n),2):
        rest=[k for k in range(n) if k not in (i,j)]
        if len({tuple(w[k] for k in rest) for w in S})!=q**(n-2): return False
    return True
rng=random.Random(42); fails=0; tests=0
for s,n in ((2,3),(2,4),(2,5),(3,3),(3,4),(5,3),(5,4)):
    q=s+1; sizes=[]
    for trial in range(40):
        def rmap(kind):
            if kind==0: return ([0]*(n+1),[0]*(n+1))
            a=[rng.randrange(s) for _ in range(n+1)]
            if kind==1: c=rng.randrange(s); return (a,[c*x%s for x in a])
            return (a,[rng.randrange(s) for _ in range(n+1)])
        kinds=[rng.choice([0,1,2,2,2]) for _ in range(n)] if trial%2 else [2]*n
        maps=[rmap(k) for k in kinds]
        if trial%5==4: maps=[maps[0]]*n
        A=build(s,n,maps); tests+=1
        if not covers(A,q,n): fails+=1
        if trial%2==0 and trial%5!=4: sizes.append(len(A))
    exp=q**n*(1-prod(Fraction(s**h-1,s**h) for h in range(2,n+2)))
    print(f"s={s} n={n}: Mittel |A| (zufaellige T) {np.mean(sizes):.1f}, Erwartung O4b {float(exp):.1f}")
print("Ueberdeckung: Tests",tests,"Fehler",fails)
