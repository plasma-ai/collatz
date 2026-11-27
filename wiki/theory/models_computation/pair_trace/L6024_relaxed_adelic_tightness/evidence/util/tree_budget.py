"""Exact rational rederivation of AB's union bound; no imported cycle table."""
from collections import Counter
from fractions import Fraction

def tree_budget(limit=1000000):
    cache = {2: (0, 0)}
    cycles = set()
    def visit(start):
        path = []
        seen = {}
        x = start
        while x not in cache:
            if x in seen:
                cycle = tuple(path[seen[x]:])
                cycles.add(tuple(sorted(cycle)))
                cache[x] = None
                break
            if len(path) >= 100000:
                raise RuntimeError((start, x))
            seen[x] = len(path)
            path.append(x)
            x = x//2 if x%2 == 0 else (3*x-1)//2
        value = cache[x]
        for y in reversed(path):
            if value is not None:
                o, e = value
                value = (o+(y%2), e+(1-y%2))
            cache[y] = value
        return cache[start]
    bins = Counter()
    by_s = Counter()
    count = 0
    for m in range(3, limit+1, 2):
        val = visit(m)
        if val is None:
            continue
        count += 1
        s, e = val
        # delta=(-1)^(s+1), k=s+e, hence (-1)^k*delta=(-1)^(e+1).
        r = (-m + (-1)**(e+1)) % 3
        if r:
            bins[e, r] += 1
            by_s[s, e, r] += 1
        # Check the pointwise inequality used for the infinite tail.
        if m * 3**s > 2**e * (3**s + 2**s):
            raise RuntimeError("tail comparison failed")
    H = sum((Fraction(3 if r == 1 else 12, 20*4**e)*c
             for (e, r), c in bins.items()), Fraction(0))
    tail = Fraction(5, 6*(limit-1))
    bound = H+tail
    if not bound < Fraction(626, 12500):  # 0.05008
        raise RuntimeError("claimed AB constant failed")
    out = dict(limit=limit, tree_count=count, H=str(H), tail=str(tail),
               bound=str(bound), decimal=float(bound), cycles=sorted(cycles),
               by_s={s: str(sum((Fraction(3 if r==1 else 12, 20*4**e)*c
                        for (ss,e,r),c in by_s.items() if ss==s),Fraction(0)))
                     for s in range(1,5)})
    return out
