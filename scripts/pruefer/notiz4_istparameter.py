# Zu docs/phase8/NOTIZ_4_GEGENLESEN_FABLE.md Punkt 6. Aufruf: python3 notiz4_istparameter.py data/*/R_*.txt
# Test of the proof inequalities of Notiz 4 at the ACTUAL parameters of each v=q list (not the minimum over all parameters)
import sys,re,os,glob,math,random
def load(path):
    R=[]
    for ln in open(path):
        ln=ln.split('#')[0].strip()
        if ln: R.append(tuple(map(int,ln.split())))
    return R
def cdiv2(x): return -((-x)//2)
def isprime(n): return n>2 and all(n%d for d in range(2,int(n**.5)+1))
def fulls(R,q,side):
    by={}
    for r in R: by.setdefault(r[side],{}).setdefault(r[1],set()).add(r[0])
    return {s:[d for d,cs in dd.items() if len(cs)==q] for s,dd in by.items()}
def c1(p,ha,hb,U,V,t):
    bl=(3*p+1)//2; uA=ha-U; uB=hb-V; F=U+V+t; S=0 if t==0 else min(ha*hb,U*V+F)
    e=[p*ha+(p-ha)*bl,p*hb+(p-hb)*bl,cdiv2(p*p+p*F+p*ha-S+(p-ha)*bl),cdiv2(p*p+p*F+p*hb-S+(p-hb)*bl),
       cdiv2(p*(ha+hb)+(2*p-ha-hb)*bl+ha*hb-S),p*p+p*max(U,V),
       cdiv2(p*(ha+hb)+(p-hb)*bl+ha*hb-S+(p-ha)*(p+uB-1)),cdiv2(p*(ha+hb)+(p-ha)*bl+ha*hb-S+(p-hb)*(p+uA-1))]
    return max(e)
def c2(q,n,kA,kB,hA,hB):
    c1X=(q-kA)*n; c2X=max((q-kB)*n+(hA-1)*kB,(hA-1)*q); eX=max(c1X,cdiv2(c1X+c2X))
    c1Y=(q-kB)*n; c2Y=max((q-kA)*n+(hB-1)*kA,(hB-1)*q); eY=max(c1Y,cdiv2(c1Y+c2Y))
    return q*q+max(eX,eY,(kA-hA)*q,(kB-hB)*q)
random.seed(1); bad=0; tot=0; tight=[]
for path in sys.argv[1:]:
    fn=os.path.basename(path); m=re.search(r"R_q(\d+)(?:_v(\d+))?",fn); q=int(m.group(1)); v=int(m.group(2)) if m.group(2) else q
    if v!=q: continue
    R=load(path); n=math.isqrt(q)
    FA=fulls(R,q,2); FB=fulls(R,q,3)
    HA=[s for s in range(q) if FA.get(s)]; HB=[s for s in range(q) if FB.get(s)]
    worst=None
    for trial in range(200):
        dA={a:random.choice(FA[a]) for a in HA}; dB={b:random.choice(FB[b]) for b in HB}
        DA=set(dA.values()); DB=set(dB.values())
        par=[(len(HA),len(DA)),(len(HB),len(DB))]; t11=len(DA&DB)
        if par[0][0]>par[1][0]: par=par[::-1]
        (ha,ua),(hb,ub)=par
        if isprime(q): val=c1(q,ha,hb,ha-ua,hb-ub,t11); kind='C1'
        elif n*n==q: val=c2(q,n,ha,hb,ua,ub); kind='C2'
        else: kind=None; break
        tot+=1
        if val>len(R): bad+=1; print('VIOLATION',fn,len(R),val,par,t11)
        worst=max(worst or 0,val)
    if kind: print(f"{kind} {fn:42s} |R|={len(R):5d} max LB at actual params={worst:5d} slack={len(R)-worst:4d}  hA={len(HA)} hB={len(HB)}")
print('trials',tot,'violations',bad)
