"""Exact sparse rational-character algebra and rational rank."""
from collections import defaultdict
from fractions import Fraction as Q

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def v2(x):
    require(x > 0, 'positive shifted domain')
    return (x & -x).bit_length() - 1

def orbit(n, a, c, N):
    xs = [n]
    for _ in range(N):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs

def clean(p):
    return {m: z for m, z in p.items() if z}

def mul(p, q):
    out = defaultdict(Q)
    for (t, r), z in p.items():
        for (u, s), w in q.items():
            out[t + u, r * s] += z * w
    return clean(out)

def norm(p):
    return sum((z * z for z in p.values()), Q(0))

def corr(p):
    out = defaultdict(Q)
    for (t, r), z in p.items():
        for (u, s), w in p.items():
            out[t - u, r / s] += z * w
    return clean(out)

class Rank:

    def __init__(self):
        self.basis = {}

    def add(self, vector):
        row = {p: Q(e) for p, e in vector.items() if e}
        for p in sorted(self.basis):
            if p in row:
                q = row[p]
                for f, e in self.basis[p].items():
                    row[f] = row.get(f, Q(0)) - q * e
                    if row[f] == 0:
                        del row[f]
        if not row:
            return False
        p = min(row)
        q = row[p]
        self.basis[p] = {f: e / q for f, e in row.items()}
        return True
