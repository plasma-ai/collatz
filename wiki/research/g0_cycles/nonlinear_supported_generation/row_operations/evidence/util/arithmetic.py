"""Exact row arithmetic, integer lattices and finite supported graphs."""
import math
from collections import Counter
from functools import lru_cache
from pathlib import Path
from tools import Checker

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / 'output'


def require(condition, context):
    if not CHECK.check(str(context), bool(condition)):
        raise ValueError(context)


@lru_cache(maxsize=None)
def factor(n):
    if n < 1:
        raise ValueError(('positive factorization input', n))
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0)+1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        result[n] = result.get(n, 0)+1
    return result


def step(x, q, d):
    t = q*x+d
    require(t > 0 and t % 2 == 0, (x, q, d))
    a = (t & -t).bit_length()-1
    return t >> a, a


def cycle_at(x, q, d, cap=10**12, limit=10000):
    path, pos = [], {}
    while 0 < x < cap and q*x+d > 0 and len(path) < limit:
        if x in pos:
            c = path[pos[x]:]
            i = c.index(min(c))
            return c[i:]+c[:i]
        pos[x] = len(path)
        path.append(x)
        x = step(x, q, d)[0]
    return None


def smooth(x, primes):
    if x < 1:
        return False
    for p in primes:
        while x % p == 0:
            x //= p
    return x == 1


def lattice(gens):
    """Integer echelon basis with explicit generator certificates."""
    primes = sorted({p for x in gens for p in factor(x)})
    idx = {p: i for i, p in enumerate(primes)}
    rows = []
    for j, x in enumerate(gens):
        v = [factor(x).get(p, 0) for p in primes]
        coeff = [int(i == j) for i in range(len(gens))]
        rows.append((v, coeff))
    basis = []
    for col in range(len(primes)):
        piv = [r for r in rows if r[0][col]]
        rest = [r for r in rows if not r[0][col]]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[0][col]))
            va, ca = piv[0]
            new = [piv[0]]
            for vr, cr in piv[1:]:
                quotient = vr[col] // va[col]
                vv = [u-quotient*v for u, v in zip(vr, va)]
                cc = [u-quotient*v for u, v in zip(cr, ca)]
                (new if vv[col] else rest).append((vv, cc))
            piv = new
        if piv:
            vr, cr = piv[0]
            if vr[col] < 0:
                vr, cr = [-v for v in vr], [-v for v in cr]
            basis.append((col, vr, cr))
        rows = rest

    def solve(x):
        f = factor(x)
        if any(p not in idx for p in f):
            return None
        v = [f.get(p, 0) for p in primes]
        c = [0]*len(gens)
        for col, vr, cr in basis:
            if v[col] % vr[col]:
                return None
            quotient = v[col] // vr[col]
            v = [u-quotient*w for u, w in zip(v, vr)]
            c = [u+quotient*w for u, w in zip(c, cr)]
        if any(v):
            return None
        num = math.prod(g**e for g, e in zip(gens, c) if e > 0)
        den = math.prod(g**(-e) for g, e in zip(gens, c) if e < 0)
        require(num == x*den, (gens, x, c))
        return c

    return solve


def all_divisors(n):
    divs = [1]
    for p, e in factor(n).items():
        divs = [d*p**k for d in divs for k in range(e+1)]
    return divs


def divisors_test(c, q, d):
    inventory = {v for x in c for v in all_divisors(x)}
    edges = {x: step(x, q, d)[0] for x in inventory if q*x+d > 0}
    edges = {x: y for x, y in edges.items() if y in inventory}
    seen, cycles = set(), []
    for x in edges:
        pos, path = {}, []
        while x in edges and x not in seen and x not in pos:
            pos[x] = len(path)
            path.append(x)
            x = edges[x]
        if x in pos:
            cyc = path[pos[x]:]
            j = cyc.index(min(cyc))
            cycles.append(cyc[j:]+cyc[:j])
        seen.update(path)
    return {"vertices": len(inventory), "edges": len(edges),
            "cycles": sorted(cycles),
            "proper_lower": [z for z in sorted(cycles) if 1 < min(z) < min(c)]}


def quotient_test(c, q, d, support_states=None):
    tops = [q*x+d for x in c]
    S = sorted({p for x in (c if support_states is None else support_states)
                for p in factor(x)})
    known = set(c)
    rows = {}
    count = Counter()
    for i, top in enumerate(tops):
        for j in range(i, len(c)):
            product = top*tops[j]
            for k in range(len(c)):
                if k == i or k == j:
                    continue
                count["triples"] += 1
                t, r = divmod(product, tops[k])
                if r or t % 2 or (t-d) % q:
                    continue
                x = (t-d)//q
                if x < 1 or x % 2 == 0:
                    continue
                count["literal"] += 1
                if not smooth(x, S):
                    continue
                count["paid_instances"] += 1
                if x not in known:
                    rows.setdefault(x, (i, j, k))
    cases = []
    outcomes = Counter()
    for x, f in rows.items():
        path, pos, y = [], {}, x
        outcome = "limit"
        for _ in range(2000):
            if y in known:
                outcome = "source"
                break
            if y in pos:
                target = path[pos[y]:]
                outcome = "lower" if min(target) < min(c) else "higher"
                break
            if not smooth(y, S) or q*y+d <= 0:
                outcome = "left"
                break
            pos[y] = len(path)
            path.append(y)
            y = step(y, q, d)[0]
        outcomes[outcome] += 1
        if outcome in ("lower", "higher") or x < min(c):
            cases.append({"x": x, "indices": f, "outcome": outcome,
                          "path": path, "at": y})
    return {"counts": dict(count), "new_paid_rows": len(rows),
            "outcomes": dict(outcomes), "cases": cases,
            "rows": [{"x": x, "indices": indices}
                     for x, indices in sorted(rows.items())]}
