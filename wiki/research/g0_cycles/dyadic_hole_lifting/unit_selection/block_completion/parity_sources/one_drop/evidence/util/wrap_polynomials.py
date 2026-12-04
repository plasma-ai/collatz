"""Exact first test: common factors of the two affine coefficients across the drop.

Replace 2^k by a formal Q, keeping the realized relative height offsets.
The whole affine constant is retained. This is a finite recipe test only.
"""
from obligations import require
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from source import g, literal, uod_word, val

def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p

def add(p, q):
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))])

def mul(p, q):
    if not p or not q:
        return []
    ans = [g.mpq(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            ans[i + j] += a * b
    return trim(ans)

def gcdpoly(p, q):
    p, q = (trim(p), trim(q))
    while q:
        rem = p[:]
        while len(rem) >= len(q):
            d = len(rem) - len(q)
            a = rem[-1] / q[-1]
            rem = add(rem, [g.mpq(0)] * d + [-a * b for b in q])
        p, q = (q, rem)
    return [x / p[-1] for x in p] if p else []

def quotient(p, q):
    p = trim(p)
    q = trim(q)
    result = [g.mpq(0)] * max(0, len(p) - len(q) + 1)
    while len(p) >= len(q):
        d = len(p) - len(q)
        a = p[-1] / q[-1]
        result[d] = a
        p = add(p, [g.mpq(0)] * d + [-a * b for b in q])
    require(not p, 'exact obligation: not p')
    return trim(result)

def power2(q):
    if not q:
        return True
    a, b = (abs(q.numerator), q.denominator)
    return bool(a & a - 1 == 0 and b & b - 1 == 0)

def run(seed):
    word, mc, k = uod_word(seed)
    src = literal(word)
    K = len(word)
    radius = 24
    labs = list(range(K - radius, K)) + list(range(radius))
    H = max((src['h'][t] for t in labs))
    maps = {}
    weights = {}
    P = g.mpq(1)
    C = g.mpq(0)
    for t in range(K - radius, K):
        maps[t] = ([0, P], [0, C])
        weights[t] = [g.mpq(2) ** (H - src['h'][t])]
        if t < K - 1:
            P = 3 * P / (1 << word[t])
            C = (3 * C + 1) / (1 << word[t])
    pp = 3 * P
    bb = 3 * C + 1
    aa = g.mpq(0)
    for t in range(radius):
        maps[t] = ([pp], [bb, aa])
        weights[t] = [0, g.mpq(2) ** (H - src['h'][t] - k)]
        pp = 3 * pp / (1 << word[t])
        bb = 3 * bb / (1 << word[t])
        aa = (3 * aa + 1) / (1 << word[t])
    stats = Counter()
    rawstats = Counter()
    root_counts = Counter()
    other = []
    examples = []
    for tri in combinations(labs, 3):
        if all((t >= K - radius for t in tri)) or all((t < radius for t in tri)):
            continue
        ll = [weights[t] for t in tri]
        cs = [add(ll[1], [-a for a in ll[2]]), add(ll[2], [-a for a in ll[0]]), add(ll[0], [-a for a in ll[1]])]
        if not any(cs):
            continue
        R = []
        C = []
        for t, cc in zip(tri, cs):
            R = add(R, mul(cc, maps[t][0]))
            C = add(C, mul(cc, maps[t][1]))
        Q = g.mpz(1) << k

        def evaluate(p):
            v = g.mpq(0)
            for c in reversed(p):
                v = v * Q + c
            return v
        actual = sum((evaluate(c) * g.mpq(src['n'][t], src['D']) for t, c in zip(tri, cs)))
        require(evaluate(R) * g.mpq(src['n'][K - radius], src['D']) + evaluate(C) == Q * actual, "exact obligation: evaluate(R) * g.mpq(src['n'][K - radius], src['D']) + evaluate(C) == Q * actual")
        G = gcdpoly(R, C)
        rawstats[f'gcd_degree_{len(G) - 1}'] += 1
        content = []
        for cc in cs:
            content = gcdpoly(content, cc)
        require(content, 'exact obligation: content')
        R = quotient(R, content)
        C = quotient(C, content)
        G = gcdpoly(R, C)
        stats[f'gcd_degree_{len(G) - 1}'] += 1
        if len(G) == 2:
            root = -G[0] / G[1]
            root_counts[str(root)] += 1
            if not power2(root) and root and (val(root.numerator, 3) == val(root.denominator, 3)):
                if len(other) < 12:
                    other.append(dict(labels=tri, heights=[src['h'][t] for t in tri], root=str(root), R=list(map(str, R)), C=list(map(str, C))))
        elif len(G) > 2:
            if len(other) < 12:
                other.append(dict(labels=tri, heights=[src['h'][t] for t in tri], gcd=list(map(str, G)), R=list(map(str, R)), C=list(map(str, C))))
        if len(G) > 1 and len(examples) < 5:
            examples.append(dict(labels=tri, heights=[src['h'][t] for t in tri], gcd=list(map(str, G))))
    out = dict(seed=seed, radius=radius, rawstats=dict(rawstats), stats=dict(stats), linear_roots=dict(root_counts), non_dyadic_unit_or_quadratic=other, examples=examples)
    print(json.dumps(out), flush=True)
    return out
out = {'sources': [run(s) for s in (1, 2472)]}
(Path(__file__).resolve().parents[1] / 'output' / 'wrap_polynomials.json').write_text(json.dumps(out, indent=2))
