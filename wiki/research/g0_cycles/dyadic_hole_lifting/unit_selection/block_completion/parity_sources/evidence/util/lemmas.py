from checks import require, load_word
'First tests of repaired PS atom, real-margin and response statements.'
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import random
import gmpy2 as g
import forms as p

def phase_bound(K, E):
    with g.context(g.get_context(), precision=256, round=g.RoundDown):
        lo = g.mpq(g.log2(g.mpfr(3)))
    with g.context(g.get_context(), precision=256, round=g.RoundUp):
        hi = g.mpq(g.log2(g.mpfr(3)))
    delta = g.mpq(1)
    arg = None
    for q in range(1, K):
        a, b = (q * lo, q * hi)
        n = g.floor(a)
        require(n == g.floor(b), 'exact check: n == g.floor(b)')
        lower = min(a - n, n + 1 - b)
        if lower < delta:
            delta = lower
            arg = q
    upper_lambda = E - K * lo
    eta = delta - upper_lambda
    require(eta > 0, 'exact check: eta > 0')
    r = 1
    while g.mpq(1, 1 << r) >= eta:
        r += 1
    return dict(K=K, E=E, eta_lower=float(eta), r=r, delta_arg=arg, lo_numerator=str(lo.numerator), lo_denominator=str(lo.denominator), hi_numerator=str(hi.numerator), hi_denominator=str(hi.denominator))

def wide_margin(src, count=20000):
    rng = random.Random(83041)
    stats = Counter()
    min_margin = 1e+99
    for _ in range(count):
        tri_labs = rng.sample(range(src['K']), 3)
        c = p.canonical(src, tri_labs)
        candidates = [(s, t) for t in tri_labs for s in src['byh'][src['h'][t]] if s != t]
        vecs = [c]
        if candidates:
            pair = rng.choice(candidates)
            pp, qq = rng.choice([(1, 1), (-1, 1), (2, 1), (-2, 1), (3, 2), (-3, 2), (2, 3), (-2, 3)])
            vec, gg = p.bounded(c, pair, pp, qq)
            if len({src['h'][t] for t in tri_labs}) == 3:
                require(gg == 1, 'exact check: gg == 1')
            vecs.append(vec)
        for vec in vecs:
            active = [i for i, cc in vec.items() if cc]
            if not active:
                stats['zero_vector'] += 1
                continue
            hi = max((src['h'][i] for i in active))
            low = min((src['h'][i] for i in active))
            if hi - low <= 22:
                stats['narrow'] += 1
                continue
            stats['wide'] += 1
            Z = sum((cc * src['n'][i] for i, cc in vec.items()), g.mpz(0))
            require(Z, 'exact check: Z')
            require(abs(Z) * (1 << 17) >= src['D'] << hi, "exact check: abs(Z) * (1 << 17) >= src['D'] << hi")
            min_margin = min(min_margin, p.log2(Z) - p.log2(src['D']) - hi)
    return dict(stats=stats, min_real_margin=min_margin)

def atom_counterexample():
    seen = []
    for bits in product([0, 1], repeat=3):
        forced = {}
        for j, b in enumerate(bits):
            for k, a in enumerate([2, 4] if b else [4, 2]):
                forced[8 + 2 * j + k] = a
        s = p.source(1, 15, 31, forced)
        modulus = 1 << 18
        residue = int(s['n'][8] * g.invert(s['D'], modulus) % modulus)
        seen.append([bits, residue])
    require(len({v for b, v in seen}) == 8, 'exact check: len({v for b, v in seen}) == 8')
    return dict(K=15, E=31, label=8, rows=seen, atom='1/8', invalid_bound='1/16')

def states(w):
    S = E = 0
    for a in w:
        S = 3 * S + (1 << E)
        E += a
    D = (1 << E) - 3 ** len(w)
    x = F(S, D)
    xs = [x]
    for a in w:
        x = (3 * x + 1) / (1 << a)
        xs.append(x)
    require(xs.pop() == xs[0], 'exact check: xs.pop() == xs[0]')
    return xs

def response():
    climbs = [(3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3)]
    descents = [(2, 4), (4, 2)]
    multipliers = [F(81, 64), F(81, 64), F(9, 64), F(3, 4)]
    P = [F(1)]
    for a in multipliers:
        P.append(P[-1] * a)
    rho = P[-1]
    checks = 0
    for c0, c1, d in product(range(4), range(4), range(2)):
        config = [c0, c1, d]
        blocks = [climbs[c0], climbs[c1], descents[d], (2,)]
        x = states(sum((list(b) for b in blocks), []))
        endpoints = [x[i] for i in [0, 4, 8, 10]]
        for r in range(3):
            new = config[:]
            new[r] = (new[r] + 1) % (4 if r < 2 else 2)
            nb = [climbs[new[0]], climbs[new[1]], descents[new[2]], (2,)]
            nx = states(sum((list(b) for b in nb), []))
            ne = [nx[i] for i in [0, 4, 8, 10]]

            def beta(w):
                x = F(0)
                for a in w:
                    x = (3 * x + 1) / (1 << a)
                return x
            db = beta(nb[r]) - beta(blocks[r])
            for i in range(4):
                expected = db * P[i] / ((1 - rho) * P[r + 1]) * (1 if r < i else rho)
                require(ne[i] - endpoints[i] == expected, 'exact check: ne[i] - endpoints[i] == expected')
                checks += 1
    require(F(81, 64) ** 7 > F(9, 2) and F(64, 9) > 3, 'exact check: F(81, 64) ** 7 > F(9, 2) and F(64, 9) > 3')
    return dict(sources=32, identities=checks, climb_stride=7, descent_stride=1, climb_binary_differences=[60, 90])

def coefficient_witness(src):
    c = p.canonical(src, [100, 200, 300])
    row = p.observe(src, c)
    require(p.val(c[300], 2) == 9 and row['v2'] == 1, "exact check: p.val(c[300], 2) == 9 and row['v2'] == 1")
    small = row | dict(long_gap_after=300, long_gap_rows=src['K'] - 200, coefficient_v2=9)
    c = p.canonical(src, [100, 200, 7000])
    row = p.observe(src, c)
    Z = sum((cc * src['n'][i] for i, cc in c.items()), g.mpz(0))
    require(p.val(c[7000], 2) == 578 and row['v2'] == 1, "exact check: p.val(c[7000], 2) == 578 and row['v2'] == 1")
    require(abs(Z) < src['D'] << 1200, "exact check: abs(Z) < src['D'] << 1200")
    require(c[200] % 2 and c[100] % 3, 'exact check: c[200] % 2 and c[100] % 3')
    big = row | dict(long_gap_after=7000, long_gap_rows=src['K'] - 6900, coefficient_v2=578, gamma=1, real_log_upper=1200, low_cluster=[100, 200], unit_cluster_future_gap=6800)
    return dict(content_transfer=small, largest_gap_bound=big)

def controls():
    out = []
    for q, c, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        x = start
        orbit = []
        while x not in orbit:
            orbit.append(x)
            y = q * x + c
            require(y > 0, 'exact check: y > 0')
            a = (y & -y).bit_length() - 1
            x = y >> a
        require(x == start, 'exact check: x == start')
        norms = [int(p.strip(g.mpz(a - b))) for i, a in enumerate(orbit) for b in orbit[i + 1:] if a != b]
        require(all((n >= 1 and n % 2 for n in norms)), 'exact check: all((n >= 1 and n % 2 for n in norms))')
        require(all((abs(a - b) >= 2 for i, a in enumerate(norms) for b in norms[i + 1:] if a != b)), 'exact check: all((abs(a - b) >= 2 for i, a in enumerate(norms) for b in norms[i + 1:] if a != b))')
        out.append(dict(q=q, c=c, orbit=orbit))
    return out
