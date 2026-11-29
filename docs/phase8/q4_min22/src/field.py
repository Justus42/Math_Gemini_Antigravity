"""GF(q) tables for q in {3, 4, 5, 7}. GF(4): elements 0,1,2,3 = 0,1,x,x+1 with x^2 = x+1."""
def tables(q):
    if q in (2, 3, 5, 7):
        return [[(a + b) % q for b in range(q)] for a in range(q)], [[(a * b) % q for b in range(q)] for a in range(q)]
    if q == 4:
        add = [[a ^ b for b in range(4)] for a in range(4)]
        mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
        return add, mul
    raise SystemExit("q not supported")
