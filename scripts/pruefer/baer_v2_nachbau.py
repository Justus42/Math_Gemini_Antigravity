# Nachbau Baer-v2 (docs/phase8/BAER_V2_SPEZIFIKATION.md §1-§2) mit eigener Koerperarithmetik ueber F_{p^2}; siehe docs/phase8/BAER_V2_BEWEIS_ALLGEMEIN.md
# Independent implementation of BAER_V2_SPEZIFIKATION §1-§2 over F_{p^2} (p prime), own field code; checks M(R) conditions and count formula.
import sys, itertools
def run(p, F, r):
    n=p; q=p*p
    nr=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1) if p>2 else None
    # F_q = F_p[om]/(om^2 - nr); element = (z1,z2)
    def mul(x,y): return ((x[0]*y[0]+nr*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def sub(x,y): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
    def inv(x):
        d=(x[0]*x[0]-nr*x[1]*x[1])%p; di=pow(d,p-2,p); return ((x[0]*di)%p,(-x[1]*di)%p)
    E=[(a,b) for a in range(p) for b in range(p)]
    om=(0,1)
    K=lambda i,j:(i-1)*n+j
    V=lambda m:q-n+m
    Fuell=V(0) if F>=1 else 0
    s=F-r; R=[]
    for c in E:   # d = 0
        c1,c2=c; t=c1
        if c2!=0:
            iota=c2-1
            L=[V(m) for m in range(F) if m!=iota] if iota<r else [V(m) for m in range(r,F)]
            for l in range(n):
                k=K(c2,(t+l)%n)
                if l<len(L): R.append((c,(0,0),L[l],k)); R.append((c,(0,0),k,L[l]))
                else: R.append((c,(0,0),k,k))
        else:
            if F==0: R.append((c,(0,0),Fuell,Fuell))
            elif s==0:
                prs=[(ma,mb) for ma in range(F) for mb in range(F) if (ma*F+mb)%n==t]
                if prs: R+= [(c,(0,0),V(a),V(b)) for a,b in prs]
                else: R.append((c,(0,0),Fuell,Fuell))
            else:
                if t<F: R+=[(c,(0,0),V(m),V((m+t)%F)) for m in range(F)]
                else: R+=[(c,(0,0),V(m),V(m)) for m in range(r,F)]
    for d in E:
        if d==(0,0): continue
        w=inv(d); w1,w2=w
        for c in E:
            if w2!=0: a=K(w2, mul(sub(c,mul((w2,0),om)),w)[1])
            else:
                i1=w1-1
                if i1<r: a=V(i1)
                else:
                    m=mul(c,w)[1]; a=V(m) if m<r else Fuell
            if w1!=0: b=K(w1, mul(sub(c,mul((w1,0),om)),w)[0])
            else:
                i2=w2-1
                if i2<r: b=V(i2)
                else:
                    m=mul(c,w)[0]; b=V(m) if m<r else Fuell
            R.append((c,d,a,b))
    v=q-n+F
    formula=q*(q-1)+(q-n)*(n+F)-n*r*(n-r)+max(n,F*F+(n-F)*(F-r))
    ok_pts=len({(c,d) for c,d,a,b in R})==q*q
    ok_pairs=len({(a,b) for c,d,a,b in R})==v*v
    # line hitting: lines c = beta - alpha*d
    ok_lines=True
    idx={e:k for k,e in enumerate(E)}
    for side in (2,3):
        sup={}
        for rep in R: sup.setdefault(rep[side],set()).add((rep[0],rep[1]))
        for sset in sup.values():
            hit=set()
            for c,d in sset:
                for al in E:
                    ad=mul(al,d); hit.add((al,((c[0]+ad[0])%p,(c[1]+ad[1])%p)))
            if len(hit)!=q*q: ok_lines=False
        if len(sup)!=v: ok_lines=False
    return len(R),formula,ok_pts,ok_lines,ok_pairs
bad=0
for p in (3,5,7):
    for F in range(p+1):
        for r in range(min(F,p-1)+1):
            res=run(p,F,r)
            if not (res[0]==res[1] and all(res[2:])): bad+=1; print('FAIL',p,F,r,res)
    print('n =',p,': all (F,r) checked, failures so far',bad)
for p in (11,13):
    res=run(p,p,p//2); print('n =',p,'q =',p*p,'v=q r=floor(n/2):',res, 'expected', p**4+2*p**3-2*p*p-p*(p//2)*((p+1)//2))
