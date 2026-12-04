# Eigene Nachmessung (Claude): Omega_loc exakt (Ungarische Methode, scipy), Auswertung der im Bericht genannten globalen Benennungen.
import sys, numpy as np
from itertools import combinations
from scipy.optimize import linear_sum_assignment
phis={3:[[0,1,2],[2,0,1],[1,2,0],[2,0,1],[0,1,2]],
5:[[0,1,2,3,4],[2,0,1,4,3],[3,4,0,1,2],[4,2,3,0,1],[1,3,4,2,0],[2,0,1,4,3],[0,1,2,3,4]],
7:[[1,3,6,5,2,4,0],[4,5,6,0,3,2,1],[5,1,3,0,2,4,6],[5,4,3,0,1,2,6],[2,6,3,4,0,1,5],[0,1,3,6,2,5,4],[1,3,6,4,5,0,2],[3,0,2,5,1,6,4],[6,1,2,4,5,3,0]],
9:[[0,1,2,3,4,5,6,7,8],[2,0,1,4,3,6,5,8,7],[3,4,0,1,2,7,8,5,6],[4,2,3,0,1,8,7,6,5],[5,6,7,8,0,1,2,3,4],[7,5,6,2,8,0,1,4,3],[8,3,5,6,7,4,0,1,2],[6,8,4,7,5,2,3,0,1],[1,7,8,5,6,3,4,2,0],[0,1,2,3,4,5,6,7,8],[0,1,2,3,4,5,6,7,8]]}
for q,f in zip((3,5,7,9),sys.argv[1:]):
    A=np.loadtxt(f,dtype=int); k=q+2; A=A[:,:k]; N=len(A); d=N-q**3
    for J in combinations(range(k),3):
        assert len(np.unique(A[:,J[0]]*q*q+A[:,J[1]]*q+A[:,J[2]]))==q**3
    Lmax=0; G=0; mx=[]; sup=[]; M=0
    phi=phis[q]
    for i,j in combinations(range(k),2):
        W=np.zeros((q,q),int); np.add.at(W,(A[:,i],A[:,j]),1); W-=q
        assert W.min()>=0 and W.sum()==d
        r,c=linear_sum_assignment(-W); Lmax+=W[r,c].sum()
        inv=[phi[j].index(x) for x in range(q)]
        G+=sum(W[a][inv[phi[i][a]]] for a in range(q))
        mx.append(W.max()); sup.append((W>0).sum())
    B=k*(k-1)//2*d
    print(f"q={q} N={N} d={d} B={B} Lmax={Lmax} G(phi Bericht)={G} Omega_loc/B={(B-Lmax)/B:.5f} Omega<=/B={(B-G)/B:.5f} maxZelle {min(mx)}..{max(mx)} Traeger {min(sup)}..{max(sup)} M*d={max(mx)*d} 0.75q^2={0.75*q*q}")
