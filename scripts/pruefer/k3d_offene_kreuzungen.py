# Claude 04.12.2026: eigene Zaehlung von O = sum_w C(D,2)(n-D) und L = qJd - C an echten Arrays (numpy), Pruefung von (K3D-1).
import sys, numpy as np
from math import comb
for f in sys.argv[1:]:
    _,N0,t,k,q=f.rsplit('/',1)[1][:-4].split('_'); t,k,q=int(t),int(k),int(q); n=k
    A=np.unique(np.loadtxt(f,dtype=np.int64).reshape(-1,k),axis=0); N=len(A); B=q**t; d=N-B; J=comb(n,2)
    w=q**np.arange(n)[::-1]; code=A@w; allw=np.arange(q**n)
    inA=np.zeros(q**n,bool); inA[code]=True; D=np.zeros(q**n,np.int64)
    for i in range(n):
        key=lambda X:(X//(w[i]*q))*w[i]+X%w[i]
        occ=np.zeros(q**(n-1),bool); occ[key(code)]=True; D+=occ[key(allw)]
    Dz=D[~inA]; C=int((Dz*(Dz-1)//2).sum()); O=int((Dz*(Dz-1)//2*(n-Dz)).sum()); L=q*J*d-C
    print(f"{f.rsplit('/',1)[1]}: C={C} O={O} L={L} K3D-1 {'gilt' if O<=120*(n-2)*L else 'VERLETZT'}{' (q=2, nicht anwendbar)' if q==2 else ''}")
