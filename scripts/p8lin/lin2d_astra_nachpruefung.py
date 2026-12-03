"""Integer-only checks for the LIN-2D two-colour model; no solver needed."""

def q9_parameters(e):
    q, s = 9, 3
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


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for part in range(1, n-k+2):
        for rest in compositions(n-part, k-1):
            yield (part, *rest)


def pair_test(q, s, e, a, x, A, b, y, B):
    def passes(C, ell):
        return q*b+s*(q-b-B//2-C) <= e+q*(y+ell)
    if not passes(min(2*(s-1), (2*A)//a), min(2,x)):
        return False
    return a == x or passes(A//((a-x+1)//2), 1)


def preliminary(s):
    q=s*s
    D=s+1
    e=q*s-D
    for a in range(2, 3*s):
        A=s*a-D  # total extras budget on side A, not a multiplicity list
        for b in range(a, 3*s):
            B=s*b-D
            for x in range(max(1,a-s+1), min(a,2*s)+1):
                if q*(x-1)>e+A:
                    continue
                for y in range(max(1,b-s+1), min(b,2*s)+1):
                    if q*(y-1)>e+B:
                        continue
                    u=(q-a-s)*y
                    v=(q-b-s)*x
                    if s*u>s*(B+2*A)+e or s*v>s*(A+2*B)+e:
                        continue
                    if s*(u+v)>2*e+2*s*(A+B):
                        continue
                    if not pair_test(q,s,e,a,x,A,b,y,B):
                        continue
                    if not pair_test(q,s,e,b,y,B,a,x,A):
                        continue
                    L=e+2*q-s*(2*q-(s+1)*(a+b)+2*D)
                    if L<0:
                        continue
                    if x>=2 and y>=2 and s*(a*b-a*(L//q)-b)>L:
                        continue
                    yield a,b,x,y,L


def multiplicities(s, profiles):
    q=s*s
    D=s+1
    for a,b,x,y,L in profiles:
        for t in range(max(0,x+y-q), min(x,y)+1):
            if x==y==t==1:
                continue  # common single height: excluded by Astra (10)
            for A in compositions(a,x):
                for B in compositions(b,y):
                    P=a*b-sum(A[j]*B[j] for j in range(t))
                    if P>s*(a+b)-2*D or s*(P-b)>L:
                        continue
                    valid=True
                    for j in range(x):
                        for l in range(y):
                            if j==l and j<t:
                                continue
                            m=min(A[j], B[l])
                            cross=(B[j] if j<t else 0)+(A[l] if l<t else 0)
                            if m*q*cross+s*P*(m-1)>m*L:
                                valid=False
                                break
                        if not valid:
                            break
                    if valid:
                        yield a,b,x,y,t,A,B


if __name__ == '__main__':
    counts=[sum(1 for _ in q9_parameters(e)) for e in (21,22,23,26)]
    print('q=9, counts at e=21,22,23,26:', counts)
    assert counts==[0,0,65,7844]
    for s,expected in zip((16,17,19,23,25,27,29,31),(4,1,0,0,0,0,0,0)):
        profiles=list(preliminary(s))
        surviving=list(multiplicities(s,profiles))
        print(f's={s}: preliminary={len(profiles)}, final={len(surviving)}')
        assert len(profiles)==expected and not surviving

