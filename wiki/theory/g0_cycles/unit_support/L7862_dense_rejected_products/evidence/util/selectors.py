"""Enumerate every integer twist in each exact rational interval."""

from fractions import Fraction as F
import math
from sympy import factorint
from .common import CONTROLS, ratio, evaluate, eligible, require, support


def first_true(pred):
    if pred(0):
        hi = 0
        lo = -1
        while pred(lo):
            hi = lo
            lo *= 2
    else:
        lo = 0
        hi = 1
        while not pred(hi):
            lo = hi
            hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    require(not pred(hi - 1) and pred(hi), 'exact interval boundary')
    return hi


def slab(r, tau):
    require(tau != 1, 'constant twist')
    sg = 1 if tau > 1 else -1
    z = tau**sg
    lo = first_true(lambda q: r * z**q > 1)
    hi = first_true(lambda q: r * z**q > 2) - 1
    return sorted(sg * q for q in range(lo, hi + 1))


def run():
    out = {}
    for name in ['M5', 'M17', 'F13', 'F17', 'F1', 'BAL65']:
        m, c, states = CONTROLS[name]
        k = len(states)
        rs = [ratio(n, m, c)[0] for n in states]
        orig = {r.denominator for r in rs}
        S = support(rs)
        vals = []
        for r in rs:
            fn, fd = factorint(r.numerator), factorint(r.denominator)
            vals.append([fn.get(p, 0) - fd.get(p, 0) for p in S])
        H = set()
        for a in range(k):
            H.add(tuple(int(i == a) for i in range(k)))
            for b in range(a, k):
                for d in range(k):
                    if d in (a, b):
                        continue
                    h = [0] * k
                    h[a] += 1
                    h[b] += 1
                    h[d] -= 1
                    H.add(tuple(h))
        tested = passed = accepted = 0
        new = {}
        qranges = []
        near = []
        prod = math.prod(rs)
        for h0 in sorted(H):
            r0 = evaluate(rs, h0)
            for j in range(k):
                tau = prod / rs[j] ** k
                qs = slab(r0, tau)
                if qs:
                    qranges.append((min(qs), max(qs)))
                for q in qs:
                    if q == 0:
                        continue
                    tested += 1
                    h = [h0[i] + q - q * k * (i == j) for i in range(k)]
                    v = [
                        sum(h[i] * vals[i][a] for i in range(k)) for a in range(len(S))
                    ]
                    keep = True
                    for a, p in enumerate(S):
                        if v[a] < 0:
                            Pmod = 1
                            for b, p2 in enumerate(S):
                                if v[b] > 0:
                                    Pmod = Pmod * pow(p2, int(v[b]), p) % p
                            if Pmod != 1:
                                keep = False
                                break
                    if not keep:
                        continue
                    passed += 1
                    P = math.prod(p ** int(a) for p, a in zip(S, v) if a > 0)
                    Q = math.prod(p ** int(-a) for p, a in zip(S, v) if a < 0)
                    require(Q < P <= 2 * Q, 'exact slab candidate')
                    if P - Q == 1:
                        accepted += 1
                        row = eligible(Q, m, c)
                        if row and Q not in orig:
                            new.setdefault(Q, dict(h0=h0, j=j, q=q, row=row))
        out[name] = dict(
            candidates=tested,
            passed_mod_filter=passed,
            accepted=accepted,
            new_eligible=new,
            min_q=min(a for a, b in qranges),
            max_q=max(b for a, b in qranges),
        )
        print(name, out[name], flush=True)
    return out
