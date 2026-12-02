#!/usr/bin/env python3
# Aufruf aus einem Ordner mit lin3.txt (L_3 der Liste R_q9_lin_m105): python3 strukturiert_t3.py ZUEGE SEED
# Strukturierte neue Spalte bei t = 3: z = a0 + h(r) je Vertreter r (Block aus 9 Zeilen), SA über h.
import sys, random, math, itertools
sys.path.insert(0,'/home/claude/covering-arrays-theory/scripts')
from gen_general_tqv import GeneralGF
q=9; F=GeneralGF(q); add=F.add
A=[list(map(int,l.split())) for l in open('lin3.txt')]; N,k=len(A),len(A[0]); B=N//q
S=list(itertools.combinations(range(k),2)); VT=q*q
pat=[[A[r][i]*q+A[r][j] for (i,j) in S] for r in range(N)]
rnd=random.Random(int(sys.argv[2])); h=[rnd.randrange(q) for _ in range(B)]
cnt=[[0]*(q*VT) for _ in S]
def z(r,hh): return add[r%q][hh]
for r in range(N):
    for j in range(len(S)): cnt[j][z(r,h[r//q])*VT+pat[r][j]]+=1
miss=sum(c.count(0) for c in cnt); best=miss; moves=int(sys.argv[1])
for it in range(moves):
    T=1.5*(1-it/moves)+1e-3; b=rnd.randrange(B); u=h[b]; w=rnd.randrange(q-1); w+= (w>=u)
    rows=range(b*q,b*q+q); d=0; ch=[]
    for r in rows:
        zu,zw=z(r,u),z(r,w)
        for j in range(len(S)):
            ch.append((j,zu*VT+pat[r][j],zw*VT+pat[r][j]))
    # Wirkung exakt über temporäre Anwendung
    for j,o,n in ch: cnt[j][o]-=1
    for j,o,n in ch:
        if cnt[j][o]==0: d+=1
    for j,o,n in ch: cnt[j][o]+=1
    # (vereinfachte Delta-Berechnung: erst entfernen, dann hinzufügen)
    for j,o,n in ch: cnt[j][o]-=1
    lost=sum(1 for j,o,n in set(ch) if cnt[j][o]==0)
    for j,o,n in ch: cnt[j][n]+=1
    gained=sum(1 for j,o,n in set(ch) if cnt[j][n]==1)
    newmiss=sum(c.count(0) for c in cnt) if False else None
    d=lost-gained
    if d<=0 or rnd.random()<math.exp(-d/T):
        h[b]=w; miss+=d; best=min(best,miss)
    else:
        for j,o,n in ch: cnt[j][n]-=1; cnt[j][o]+=1
print('strukturiert: fehlende Tupel best',best,'aktuell',miss,'echt',sum(c.count(0) for c in cnt))
