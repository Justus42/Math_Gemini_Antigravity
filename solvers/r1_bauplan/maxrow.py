import sys, numpy as np
from itertools import combinations
q=7
rows=[list(map(int,l.split())) for l in open(sys.argv[1])][:343]
mode=sys.argv[2]  # 'neq' or 'all'
pairs=list(combinations(range(8),2))
M=np.zeros((len(pairs),q,q,q),dtype=np.int8)  # missing indicator [pair,a,b,c]
for p,(i,j) in enumerate(pairs):
    cls={}
    for r in rows: cls.setdefault((r[i],r[j]),set()).add(r[8])
    for (a,b),s in cls.items():
        if mode=='neq' and a==b: continue
        for c in range(q):
            if c not in s: M[p,a,b,c]=1
print('missing total',int(M.sum()))
idx=np.indices((q,)*8).reshape(8,-1)
best=0; hist=np.zeros(29,dtype=np.int64)
for c in range(q):
    s=np.zeros(idx.shape[1],dtype=np.int16)
    for p,(i,j) in enumerate(pairs):
        s+=M[p,idx[i],idx[j],c]
    best=max(best,int(s.max())); hist+=np.bincount(s,minlength=29)[:29]
print('max missing triples hit by one row:',best)
print('rows by hit count:',{k:int(v) for k,v in enumerate(hist) if v})
