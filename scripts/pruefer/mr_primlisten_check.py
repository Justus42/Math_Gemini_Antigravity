# Zu docs/phase8/NOTIZ_4_GEGENLESEN_FABLE.md Punkt 7. Nur Primzahl-q, v = q. Aufruf: python3 mr_primlisten_check.py data/phase7/R_q5_m34.txt ...
import sys,re,os
# independent check of the three M(R) conditions for prime q (c,d,a,b as integers mod q), v=q
def check(path,q):
    R=[]
    for ln in open(path):
        ln=ln.split('#')[0].strip()
        if ln: R.append(tuple(map(int,ln.split())))
    pts={(c,d) for c,d,a,b in R}
    ok1=len(pts)==q*q
    pairs={(a,b) for c,d,a,b in R}
    ok3=len(pairs)==q*q and all(0<=a<q and 0<=b<q for a,b in pairs)
    ok2=True
    for side in (2,3):
        for s in range(q):
            S={(r[0],r[1]) for r in R if r[side]==s}
            hit={(al,(c+al*d)%q) for c,d in S for al in range(q)}
            if len(hit)!=q*q: ok2=False
    return len(R),ok1,ok2,ok3
for path in sys.argv[1:]:
    q=int(re.search(r"R_q(\d+)",os.path.basename(path)).group(1))
    print(os.path.basename(path),q,check(path,q))
