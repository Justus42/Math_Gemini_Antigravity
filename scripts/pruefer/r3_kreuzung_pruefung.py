# Claude 04.12.2026: unabhaengige Pruefung der Schritte von (D9) an echten Arrays mit k = t + 2
# und Grenzwertkontrolle von (D10). Eigene Implementierung (numpy), andere Zaehlweise als Anhang A.
import sys, numpy as np
from fractions import Fraction as F
from math import comb, isqrt
def psi(u):
    z=u.numerator//u.denominator; return F(z*(z-1),2)+z*(u-z)
for f in sys.argv[1:]:
    _,N0,t,k,q=f.rsplit('/',1)[1][:-4].split('_'); t,k,q=int(t),int(k),int(q); n=k
    A=np.unique(np.loadtxt(f,dtype=np.int64).reshape(-1,k),axis=0); N=len(A); B=q**t; d=N-B
    w=q**np.arange(n)[::-1]; code=A@w
    inA=np.zeros(q**n,bool); inA[code]=True
    # Geraden: Projektion ohne Spalte i
    occ=[]
    allw=np.arange(q**n)
    digits=(allw[:,None]//w[None,:])%q
    D=np.zeros(q**n,np.int64)
    for i in range(n):
        key=lambda X: (X//(w[i]*q))*w[i]+X%w[i]
        lines=np.zeros(q**(n-1),bool); lines[key(code)]=True
        D+=lines[key(allw)]
    # Flaechen direkt: C ueber a_F b_F - m_F
    Cf=0; ok=True
    for i in range(n):
        for j in range(i+1,n):
            rest=[l for l in range(n) if l not in (i,j)]
            fk=sum(digits[code][:,l]*q**p for p,l in enumerate(rest))  # Flaechenkennung je A-Zeile
            ai=digits[code][:,i]; aj=digits[code][:,j]
            m=np.bincount(fk,minlength=B); ok&= m.min()>=1
            a=np.array([len(set(ai[fk==x])) for x in range(B)]) if B<=3000 else None
            if a is None: ok=None; break
            b=np.array([len(set(aj[fk==x])) for x in range(B)])
            Cf+=int((a*b-m).sum())
    out=~inA; T=int(D[out].sum()); Cw=int((D[out]*(D[out]-1)//2).sum()); V=int(out.sum())
    J=comb(n,2); T0=n*((q-1)*B-d)
    print(f"{f.rsplit('/',1)[1]}: N(entdoppelt)={N} d={d} CA={ok} T={T}>=T0={T0}:{T>=T0} T=q*sumB_i-nN:{T==int(D.sum())-n*N} C(Woerter)={Cw} C(Flaechen)={Cf} gleich:{Cw==Cf} C<=qJd={q*J*d}:{Cw<=q*J*d} C>=V*psi(T/V):{Cw>=V*psi(F(T,V))}")
# Grenzwert (D10): eigene Rechnung mit Gleitkomma, t gross
for q in (3,5,7,25,101):
    g=2*(q-1)/(q*(q+1)+2+((q*(q+1)+2)**2-4*(q+1))**0.5)
    print(f"q={q}: g(q)={g:.6f}, q*g={q*g:.4f}, (q-1)/(q+1)/q={(q-1)/(q+1)/q:.6f}")
