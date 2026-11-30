#!/usr/bin/env python3
"""Diagnose (3,11,9): freie Eintraege, je Zeile erreichbare eindeutige Tupel, Blockstruktur.
Aufruf: diag_972.py CA_972_3_11_9.txt data/phase8_baer_v3/R_q9_v9_baer3_m108.txt"""
import sys,numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redundanz_greedy import State
a=np.loadtxt(sys.argv[1],dtype=np.int64)
st=State(a,9); T=len(st.trip)
free=np.zeros(a.shape,bool)
for s in range(st.n):
  for c in range(st.k):
    tis=st.by_col[c]; free[s,c]=(st.cnt[tis,st.codes[s,tis]]>=2).all()
print('free entries',free.sum(),'rows with free',free.any(1).sum(), 'per col',free.sum(0))
# per row: unique tuples coverable by one free flip (ignoring r-protection)
best=[]
for r in range(st.n):
  uq=np.flatnonzero(st.cnt[np.arange(T),st.codes[r]]==1); ok=0
  for ti in uq:
    i,j,l=st.trip[ti]; hit=False
    for f in (i,j,l):
      o1,o2=[c for c in (i,j,l) if c!=f]
      m=np.flatnonzero((a[:,o1]==a[r,o1])&(a[:,o2]==a[r,o2])); m=m[m!=r]
      if free[m,f].any(): hit=True;break
    ok+=hit
  best.append((len(uq),ok))
b=np.array(best); print('uniq min',b[:,0].min(),'coverable frac max',(b[:,1]/b[:,0]).max(),'rows fully coverable',(b[:,1]==b[:,0]).sum())
i=np.argmin(b[:,0]); print('row',i,'rep',i//9,b[i])
R=[tuple(map(int,l.split())) for l in open(sys.argv[2]) if l.split('#')[0].strip()]
fr=np.argwhere(free); print('free (row,col,rep,offset):',[(int(r),int(c),int(r)//9,int(r)%9) for r,c in fr]); print('reps of free:',[R[r//9] for r,c in fr][:9])
u=b[:,0].reshape(108,9)
print('rows with uniq<50:',[(int(x),int(x)//9,int(b[x,0])) for x in np.flatnonzero(b[:,0]<50)])
print('per-rep min uniq hist',np.bincount(u.min(1))[np.bincount(u.min(1))>0], np.unique(u.min(1)))
print('rep 0', R[0])
print('block-uniform', (u.min(1)==u.max(1)).all(), 'nonuniform blocks', int((u.min(1)!=u.max(1)).sum()))
