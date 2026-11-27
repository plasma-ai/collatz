"""Exact tests of two-cluster margins and fixed-sum block randomization.

The tests retain original coefficients and literal closed rational sources.
All large-source samples are probes, not global exclusion certificates.
"""
from checks import require, SPARSE_WORD, load
from collections import Counter
from array import array
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, log2
from pathlib import Path
import json
import random
from local_forms import fl2, norm, source, strip, val
DIRS = [(p, q) for p in range(1, 4) for q in range(-3, 4) if q and gcd(p, q) == 1]

def canon(labels, ns, hs):
    H = max((hs[i] for i in labels))
    ls = {i: 1 << H - hs[i] for i in labels}
    order = sorted(labels, key=lambda i: ls[i] * ns[i])
    a, b, c = (ls[i] for i in order)
    cs = (b - c, c - a, a - b) if len(set(ls.values())) > 1 else (1, -2, 1)
    g = gcd(*cs)
    return {i: c // g for i, c in zip(order, cs) if c}

def primitive(c):
    c = {i: v for i, v in c.items() if v}
    if not c:
        return c
    g = gcd(*c.values())
    return {i: v // g for i, v in c.items()}

def contents(c, starts, w):
    a2 = []
    a3 = []
    b2 = F(0)
    b3 = F(0)
    for i in starts:
        a = w[i]
        u = c.get(i, 0)
        v = c.get(i + 1, 0)
        a2.append(F((1 << a) * u + 3 * v, 3))
        b2 -= F(u, 3)
        a3.append(F((1 << a) * u + 3 * v, 1 << a))
        b3 += F(v, 1 << a)
    forms = {2: (a2, b2), 3: (a3, b3)}
    if all((t == 0 for t in a2)) and b2 == 0:
        return (None, forms)
    s2 = min((val(t, 2) for t in a2 + [b2] if t))
    s3 = min((val(t, 3) for t in a3 + [b3] if t))
    require(s2 >= 0 and s3 >= 0, 's2 >= 0 and s3 >= 0')
    return ((s2, s3), forms)

def merged_contents(c, w):
    lo, hi = (min(c), max(c))
    forms = {}
    for p in (2, 3):
        A = B = F(0)
        aa = F(1)
        bb = F(0)
        if p == 3:
            for i in range(lo, hi + 1):
                A += c.get(i, 0) * aa
                B += c.get(i, 0) * bb
                aa, bb = (3 * aa / (1 << w[i]), (3 * bb + 1) / (1 << w[i]))
        else:
            for i in range(hi, lo - 1, -1):
                A += c.get(i, 0) * aa
                B += c.get(i, 0) * bb
                if i > lo:
                    aa, bb = ((1 << w[i - 1]) * aa / 3, ((1 << w[i - 1]) * bb - 1) / 3)
        forms[p] = (A, B)
    if forms[2] == (0, 0):
        return (None, forms)
    return (tuple((min((val(z, p) for z in forms[p] if z)) for p in (2, 3))), forms)

def block_word(M, bits, K, E):
    tail = K - 2 * M
    require(tail in (1, 2), 'tail in (1, 2)')
    w = [a for b in bits for a in ((1, 2) if not b else (2, 1))]
    if tail == 2:
        w.append(1)
    w.append(E - sum(w))
    require(w[-1] > 2, 'w[-1] > 2')
    return w

def flip_green_test():
    M = 8
    K = 17
    E = 27
    alpha = F(9, 8)
    rho = F(3 ** K, 1 << E)
    states = []
    for bits in product((0, 1), repeat=M):
        xs = source(block_word(M, bits, K, E))
        require(min(xs) > 1, 'min(xs) > 1')
        states.append(xs)
    base = states[0]
    coeffs = []
    for r in range(M):
        row = []
        for i in range(M + 1):
            v = alpha ** (i - 1 - r) / (4 * (1 - rho))
            if i <= r:
                v *= rho
            row.append(v)
        coeffs.append(row)
    checks = 0
    for bits, xs in zip(product((0, 1), repeat=M), states):
        for i in range(M + 1):
            require(xs[2 * i] == base[2 * i] + sum((bits[r] * coeffs[r][i] for r in range(M))), 'xs[2 * i] == base[2 * i] + sum((bits[r] * coeffs[r][i] for r in range(M)))')
            checks += 1
    for i in range(K):
        if i % 2 == 0:
            require(max((xs[i] for xs in states)) <= F(7, 5) * min((xs[i] for xs in states)), 'max((xs[i] for xs in states)) <= F(7, 5) * min((xs[i] for xs in states))')
    forms = [{0: 1, 2: -1}, {0: 1, 2: -2, 6: 1}, {0: 3, 2: -2, 10: -3, 12: 2}]
    identities = []
    for c in forms:
        z0 = sum((v * base[i] for i, v in c.items()))
        ds = [sum((v * coeffs[r][i // 2] for i, v in c.items())) for r in range(M)]
        for bits, xs in zip(product((0, 1), repeat=M), states):
            require(sum((v * xs[i] for i, v in c.items())) == z0 + sum((bits[r] * ds[r] for r in range(M))), 'sum((v * xs[i] for i, v in c.items())) == z0 + sum((bits[r] * ds[r] for r in range(M)))')
        identities.append(dict(coefficients=c, zero_responses=sum((d == 0 for d in ds))))
    return dict(M=M, K=K, E=E, sources=len(states), endpoint_identities=checks, forms=identities)

def block_atoms_test():
    M = 8
    K = 17
    E = 27
    counts2 = Counter()
    counts3 = Counter()
    for bits in product((0, 1), repeat=M):
        xs = source(block_word(M, bits, K, E))
        x = xs[0]
        for m in range(1, M + 1):
            n2 = 1 << 3 * m
            n3 = 3 ** (2 * m)
            counts2[m, x.numerator * pow(x.denominator, -1, n2) % n2] += 1
            y = xs[2 * M]
            counts3[m, y.numerator * pow(y.denominator, -1, n3) % n3] += 1
    for (m, r), n in counts2.items():
        require(n <= 1 << M - m, 'n <= 1 << M - m')
    for (m, r), n in counts3.items():
        require(n <= 1 << M - m, 'n <= 1 << M - m')
    return dict(M=M, max_2_atoms={m: max((n for (j, r), n in counts2.items() if j == m)) for m in range(1, M + 1)}, max_3_atoms={m: max((n for (j, r), n in counts3.items() if j == m)) for m in range(1, M + 1)})

def sample(w, seed, packets, tag, high_only=False):
    K = len(w)
    S = E = 0
    for a in w:
        S = 3 * S + (1 << E)
        E += a
    D = (1 << E) - 3 ** K
    g = gcd(S, D)
    n0, d = (S // g, D // g)
    require(D > 0 and d > 1 and (gcd(d, 6) == 1), 'D > 0 and d > 1 and (gcd(d, 6) == 1)')
    hs = array('i')
    n = n0
    byheight = []
    for i, a in enumerate(w):
        require(n > d and n & 1, 'n > d and n & 1')
        h = n.bit_length() - d.bit_length()
        if n < d << h:
            h -= 1
        hs.append(h)
        while len(byheight) <= h:
            byheight.append(array('I'))
        byheight[h].append(i)
        v = 3 * n + d
        require(v & -v == 1 << a, 'v & -v == 1 << a')
        n = v >> a
    require(n == n0, 'n == n0')
    rng = random.Random(seed)
    pairs = set()
    pool = range(K - 1) if not high_only else array('I', (i for i in range(K - 1) if min(hs[i], hs[i + 1]) >= 12001))
    while len(pairs) < packets:
        i, j = sorted(rng.sample(pool, 2))
        if j - i > 4:
            pairs.add((i, j))
    for _ in range(packets):
        i = rng.choice(pool)
        opts = [j for h in range(max(0, hs[i] - 2), min(len(byheight), hs[i] + 3)) for j in byheight[h] if j < K - 1 and abs(i - j) > 4]
        if opts:
            pairs.add(tuple(sorted((i, rng.choice(opts)))))
    need = {v + t for ij in pairs for v in ij for t in (0, 1)}
    ns = {}
    n = n0
    for i, a in enumerate(w):
        if i in need:
            ns[i] = n
        n = 3 * n + d >> a
    require(n == n0, 'n == n0')
    out = dict(tag=tag, K=K, E=E, packets=len(pairs), canonical=0, bounded=0, zero_vectors=0, formal_zeros=0, evaluated_zeros=0, constants=0, nonconstant=0, strict=0, worst=None, worst_loss=None, height_separated_worst_loss=None, strict_examples=[])
    out.update(one_leg_high_theorem=0, one_leg_high_constants=0, top_gap_dominance=0)
    if 'block' in tag:
        counts = Counter(hs[:2 * ((K - 1) // 2)])
        require(max(counts.values()) <= 30, 'max(counts.values()) <= 30')
        out['max_free_leg_height_occupancy'] = max(counts.values())

    def measure(c, ij, kind, description):
        out[kind] += 1
        if not c:
            out['zero_vectors'] += 1
            return
        sc, forms = contents(c, ij, w)
        V = sum((v * ns[i] for i, v in c.items()))
        for p in (2, 3):
            aa, bb = forms[p]
            ends = [i + (p == 2) for i in ij]
            den = 1
            for t in aa + [bb]:
                den = den * t.denominator // gcd(den, t.denominator)
            require(sum(((a * den).numerator * ns[i] for a, i in zip(aa, ends))) + (bb * den).numerator * d == V * den, 'sum(((a * den).numerator * ns[i] for a, i in zip(aa, ends))) + (bb * den).numerator * d == V * den')
        if sc is None:
            require(V == 0, 'V == 0')
            out['formal_zeros'] += 1
            return
        if not V:
            out['evaluated_zeros'] += 1
            return
        if all((a == 0 for a in forms[2][0])):
            out['constants'] += 1
            require(forms[2][1].denominator == 1, 'forms[2][1].denominator == 1')
            return
        out['nonconstant'] += 1
        stripped = strip(V)
        if stripped < d:
            out['strict'] += 1
            if len(out['strict_examples']) < 5:
                out['strict_examples'].append(dict(labels=list(c), coefficients=[str(v) for v in c.values()], norm=str(F(stripped, d)) if d.bit_length() < 2000 else '<exact witness reproducible>', presentation=description))
        s2, s3 = sc
        h = max((hs[i] for i in c))
        if 'block' in tag and min((hs[i] for i in c)) >= 12001:
            if h - min((hs[i] for i in c)) <= 192:
                require(max(c) - min(c) <= 2343, 'max(c) - min(c) <= 2343')
                sc0, ff = merged_contents(c, w)
                require(sc0 is not None, 'sc0 is not None')
                if not ff[2][0]:
                    require(ff[2][1].denominator == 1 and strip(V) >= d, 'ff[2][1].denominator == 1 and strip(V) >= d')
                    out['one_leg_high_constants'] += 1
                else:
                    ss2, ss3 = sc0
                    require(abs(V) >= d * (1 << h - 12000 + ss2) * 3 ** ss3, 'abs(V) >= d * (1 << h - 12000 + ss2) * 3 ** ss3')
                    out['one_leg_high_theorem'] += 1
            else:
                require(abs(V) >= d * (1 << h - 12000 + s2) * 3 ** s3, 'abs(V) >= d * (1 << h - 12000 + s2) * 3 ** s3')
                out['one_leg_high_theorem'] += 1
        vv = abs(V)
        dd = d * (1 << s2) * 3 ** s3
        rr = vv.bit_length() - dd.bit_length()
        if rr >= 0:
            if vv < dd << rr:
                rr -= 1
        elif vv << -rr < dd:
            rr -= 1
        loss = h - rr
        separated = abs(hs[ij[1]] - hs[ij[0]]) > 12
        if separated and (out['height_separated_worst_loss'] is None or loss > out['height_separated_worst_loss']):
            out['height_separated_worst_loss'] = loss
        if out['worst_loss'] is None or loss > out['worst_loss']:
            out['worst_loss'] = loss
            out['worst'] = dict(starts=ij, labels=list(c), coefficients=[str(v) if abs(v).bit_length() < 1000 else {'bits': abs(v).bit_length(), 'sign': 1 if v > 0 else -1} for v in c.values()], heights=[hs[i] for i in c], internal_word=[w[i] for i in ij], s2=s2, s3=s3, effective_real_floor=rr, presentation=description)
    for ij in sorted(pairs):
        labels = [i + t for i in ij for t in (0, 1)]
        triangles = {tri: canon(tri, ns, hs) for tri in combinations(labels, 3)}
        for tri, c in triangles.items():
            hh = sorted((hs[i] for i in tri))
            if len(set(hh)) == 3 and hh[2] - hh[1] >= 5:
                top = max(tri, key=lambda i: hs[i])
                V = sum((v * ns[i] for i, v in c.items()))
                require(8 * abs(V) >= abs(c[top]) * ns[top], '8 * abs(V) >= abs(c[top]) * ns[top]')
                out['top_gap_dominance'] += 1
            measure(c, ij, 'canonical', dict(triangle=tri))
        same = [(i, j) for i, j in combinations(labels, 2) if hs[i] == hs[j]]
        if same:
            t, s = rng.choice(same)
            tri = rng.choice([tri for tri in triangles if t in tri])
            for p, q in DIRS:
                c = {i: q * v for i, v in triangles[tri].items()}
                c[t] = c.get(t, 0) + p
                c[s] = c.get(s, 0) - p
                v0 = primitive(c)
                hh = sorted((hs[i] for i in tri))
                if len(set(hh)) == 3 and hh[2] - hh[1] >= 5:
                    top = max(tri, key=lambda i: hs[i])
                    V = sum((v * ns[i] for i, v in v0.items()))
                    require(96 * abs(V) >= abs(q * triangles[tri][top]) * ns[top], '96 * abs(V) >= abs(q * triangles[tri][top]) * ns[top]')
                    out['top_gap_dominance'] += 1
                measure(v0, ij, 'bounded', dict(triangle=tri, pair=[t, s], p=p, q=q))
    return out
