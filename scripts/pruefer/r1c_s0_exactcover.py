# Eigenes Programm (Claude): Exact Cover der nichtkonstanten Tripelobjekte, q=3,k=5 und Kontrolle k=4.
# Andere Bauart als Anhang A: Mengen statt Bitmasken, keine Symmetriereduktion, Verzweigung am kleinsten ungedeckten Objekt mit wenigsten Kandidaten.
import sys
from itertools import product, combinations
sys.setrecursionlimit(10000)
def run(q,k,want_one=False):
    J=list(combinations(range(k),3))
    words=[w for w in product(range(q),repeat=k) if len(set(w))>1]
    objs={w:frozenset((j,tuple(w[t] for t in j)) for j in J if len({w[t] for t in j})>1) for w in words}
    cover={}
    for w,o in objs.items():
        for x in o: cover.setdefault(x,[]).append(w)
    allobj=set(cover); assert len(allobj)==len(J)*(q**3-q)
    nodes=0; sols=0; found=None
    def dfs(rem,chosen):
        nonlocal nodes,sols,found
        nodes+=1
        if not rem:
            sols+=1; found=list(chosen); return
        best=None
        for x in rem:
            c=[w for w in cover[x] if objs[w]<=rem]
            if best is None or len(c)<len(best[1]): best=(x,c)
            if len(c)==0: return
        for w in best[1]:
            chosen.append(w); dfs(rem-objs[w],chosen); chosen.pop()
            if want_one and sols: return
    dfs(frozenset(allobj),[])
    return len(words),len(allobj),nodes,sols,found
print('q=3,k=5:',run(3,5)[:4])
r=run(3,4,True); print('q=3,k=4 (Positivkontrolle):',r[:4])
# Pruefe die 33-Zeilen-Liste des Berichts (k=4, m=(4,1,1))
L="0000:3 0001:1 0002:1 0010:1 0020:1 0100:1 0112:1 0121:1 0200:1 0211:1 0222:1 1000:1 1012:1 1021:1 1102:1 1111:2 1120:1 1201:1 1210:1 1222:1 2000:1 2011:1 2022:1 2101:1 2110:1 2122:1 2202:1 2212:1 2220:1 2221:1".split()
rows=[]
for e in L:
    w,c=e.split(':'); rows+= [tuple(map(int,w))]*int(c)
from collections import Counter
ok=True; m=(4,1,1)
for j in combinations(range(4),3):
    cnt=Counter(tuple(r[t] for t in j) for r in rows)
    for u in product(range(3),repeat=3):
        exp=1+m[u[0]] if len(set(u))==1 else 1
        ok&= cnt[u]==exp
print('Liste k=4: N=',len(rows),'D(3,(4,1,1)) erfuellt:',ok)
