# Aus docs/extern/openrouter/ASTRA_C2_2026-12-02.md §5 (Astra, 02.12.2026), unverändert. Aufruf: python3 astra_q9_parameter.py
def parameter_bei_hoechstens_21():
    q, s, e = 9, 3, 21
    D = q*s - e
    for a in range(2, q+1):             # k_A; D > s
        for b in range(a, q+1):         # k_B
            for x in range(1, a+1):     # h_A
                for y in range(1, b+1): # h_B
                    U, V = a-x, b-y
                    if q*max(U,V) > e:
                        continue
                    for t in range(max(0,x+y-q), min(x,y)+1):
                        F = U+V+t
                        S = min(a*b,F+U*V) if t else 0
                        P = a*b-S
                        for da in range(s*a-D+1):
                            if q*(x-1) > e+da:
                                continue
                            ma = max(0, q-a-(s*a-D-da))
                            for db in range(s*b-D+1):
                                if q*(y-1) > e+db:
                                    continue
                                if P > da+db or q*F-S-min(da,db) > e:
                                    continue
                                mb = max(0, q-b-(s*b-D-db))
                                ja = min(da, da+db-P)
                                jb = min(db, da+db-P)
                                cap = e+q*(x+y-t)
                                if q*a+s*(y*ma-jb) > cap:
                                    continue
                                if q*b+s*(x*mb-ja) > cap:
                                    continue
                                yield a,b,x,y,t,da,db

assert list(parameter_bei_hoechstens_21()) == []
