from checks import require, load_word
'Exact PS attack probes; original legal families only, no uniform inference.'
import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
import math
from pathlib import Path
import random
import time
import gmpy2 as g
from gmpy2 import mpz

def val(n, p):
    require(n, 'exact check: n')
    return int(g.remove(abs(n), p)[1])

def strip(n):
    n = abs(n)
    if n:
        n = g.remove(n, 2)[0]
        n = g.remove(n, 3)[0]
    return n

def log2(n):
    return float(g.log2(g.mpfr(abs(n))))

def source(seed, K=15601, E=24727, forced=None):
    c0 = E % 6 or 6
    s = (E - c0) // 6
    mc = (K - 1) // 2 - s
    md = s - mc
    require(mc > 0 and md > 0, 'exact check: mc > 0 and md > 0')
    w = load_word(K, E, seed)
    if forced:
        for i, a in forced.items():
            w[int(i)] = a
    require(len(w) == K and sum(w) == E, 'exact check: len(w) == K and sum(w) == E')
    D = (mpz(1) << E) - mpz(3) ** K
    require(D > 0 and g.gcd(D, 6) == 1, 'exact check: D > 0 and g.gcd(D, 6) == 1')
    S = mpz(0)
    A = 0
    for a in w:
        S = 3 * S + (mpz(1) << A)
        A += a
    nums = [S]
    for a in w:
        t = 3 * nums[-1] + D
        require(t % (1 << a) == 0, 'exact check: t % (1 << a) == 0')
        nums.append(t >> a)
    require(nums.pop() == S, 'exact check: nums.pop() == S')
    require(all((x % 2 for x in nums)), 'exact check: all((x % 2 for x in nums))')
    hs = []
    for n in nums:
        h = int(n.bit_length() - D.bit_length())
        if n < D << h if h >= 0 else n << -h < D:
            h -= 1
        hs.append(h)
    byh = defaultdict(list)
    for i, h in enumerate(hs):
        byh[h].append(i)
    return dict(seed=seed, K=K, E=E, mc=mc, md=md, c0=c0, w=w, n=nums, D=D, h=hs, byh=byh)

def canonical(src, labels):
    hs, nums = (src['h'], src['n'])
    hh = max((hs[t] for t in labels))
    labs = sorted(labels, key=lambda t: (nums[t] << hh - hs[t], t))
    ls = [mpz(1) << hh - hs[t] for t in labs]
    cc = [ls[1] - ls[2], ls[2] - ls[0], ls[0] - ls[1]]
    if not any(cc):
        cc = [mpz(1), mpz(-2), mpz(1)]
    gg = g.gcd(g.gcd(cc[0], cc[1]), cc[2])
    require(gg > 0, 'exact check: gg > 0')
    return {t: c // gg for t, c in zip(labs, cc)}

def bounded(tri, pair, p, q):
    require(pair[1] in tri and pair[0] != pair[1], 'exact check: pair[1] in tri and pair[0] != pair[1]')
    require(0 < abs(p) <= 3 and 0 < abs(q) <= 3 and (math.gcd(p, q) == 1), 'exact check: 0 < abs(p) <= 3 and 0 < abs(q) <= 3 and (math.gcd(p, q) == 1)')
    cs = {t: q * c for t, c in tri.items()}
    cs[pair[0]] = cs.get(pair[0], mpz(0)) + p
    cs[pair[1]] = cs.get(pair[1], mpz(0)) - p
    gg = mpz(0)
    for c in cs.values():
        gg = g.gcd(gg, c)
    if gg:
        cs = {t: c // gg for t, c in cs.items()}
    require(sum(cs.values()) == 0, 'exact check: sum(cs.values()) == 0')
    return (cs, int(gg))

def observe(src, cs):
    Z = sum((c * src['n'][i] for i, c in cs.items()), mpz(0))
    active = [(i, c) for i, c in cs.items() if c]
    out = dict(labels=[i for i, c in active], coefficients=[str(c) for i, c in active], heights=[src['h'][i] for i, c in active])
    if not Z:
        return out | dict(zero=True)
    hh = max((src['h'][i] for i, c in active))
    a, b = (val(Z, 2), val(Z, 3))
    nz = strip(Z)
    return out | dict(zero=False, v2=a, v3=b, strict=bool(nz < src['D']), real_margin=log2(Z) - log2(src['D']) - hh, norm_margin=log2(nz) - log2(src['D']), numerator_bits=int(abs(Z).bit_length()))

def sample(src, count):
    rng = random.Random(7321)
    climb = list(range(1, 4 * src['mc'] - 1))
    descent = list(range(4 * src['mc'] + 1, src['K'] - 2))
    pairs = [(p, q) for p in range(-3, 4) for q in range(1, 4) if p and math.gcd(p, q) == 1]
    stats = {k: dict(count=0, zero=0, strict=0, min_real=1e+99, min_norm=1e+99, max_v2=0, max_v3=0) for k in ['triangles', 'bounded']}
    for _ in range(count):
        labs = rng.sample(climb, 2) + rng.sample(descent, 1)
        cs = canonical(src, labs)
        choices = [(s, t) for t in labs for s in src['byh'][src['h'][t]] if s != t]
        for name, vec in [('triangles', cs)]:
            row = observe(src, vec)
            st = stats[name]
            st['count'] += 1
            if row['zero']:
                st['zero'] += 1
                continue
            st['strict'] += row['strict']
            if row['real_margin'] < st['min_real']:
                st['min_real'] = row['real_margin']
                st['real_witness'] = row
            if row['norm_margin'] < st['min_norm']:
                st['min_norm'] = row['norm_margin']
                st['norm_witness'] = row
            st['max_v2'] = max(st['max_v2'], row['v2'])
            st['max_v3'] = max(st['max_v3'], row['v3'])
        if not choices:
            continue
        pair = rng.choice(choices)
        p, q = rng.choice(pairs)
        vec, gg = bounded(cs, pair, p, q)
        row = observe(src, vec) | dict(triangle=labs, pair=pair, p=p, q=q, primitive_gcd=gg)
        st = stats['bounded']
        st['count'] += 1
        if row['zero']:
            st['zero'] += 1
            continue
        st['strict'] += row['strict']
        if row['real_margin'] < st['min_real']:
            st['min_real'] = row['real_margin']
            st['real_witness'] = row
        if row['norm_margin'] < st['min_norm']:
            st['min_norm'] = row['norm_margin']
            st['norm_witness'] = row
        st['max_v2'] = max(st['max_v2'], row['v2'])
        st['max_v3'] = max(st['max_v3'], row['v3'])
    return stats

def all_pairs(src):
    strict = []
    stats = Counter()
    peak = 4 * src['mc']
    for hh, labs in src['byh'].items():
        for i, j in combinations(labs, 2):
            stats['count'] += 1
            z = src['n'][i] - src['n'][j]
            if not z:
                stats['zero'] += 1
                continue
            if strip(z) < src['D']:
                stats['strict'] += 1
                strict.append(dict(i=i, j=j, h=hh, v2=val(z, 2), v3=val(z, 3), norm_margin=log2(strip(z)) - log2(src['D'])))
            if 1 <= i <= peak - 2 and peak + 1 <= j <= src['K'] - 3:
                require(val(z, 3) == 0 and val(z, 2) <= 3, 'exact check: val(z, 3) == 0 and val(z, 2) <= 3')
                stats['interior_cross'] += 1
    return dict(stats=dict(stats), strict=strict)

def bottom_triangles(src, height=40, stop_strict=False):
    labels = [i for i, h in enumerate(src['h']) if h < height]
    stats = dict(labels=len(labels), count=0, zero=0, strict=0, min_norm=1e+99)
    witnesses = []
    for labs in combinations(labels, 3):
        cs = canonical(src, labs)
        z = sum((c * src['n'][i] for i, c in cs.items()), mpz(0))
        stats['count'] += 1
        if not z:
            stats['zero'] += 1
            continue
        nz = strip(z)
        margin = log2(nz) - log2(src['D'])
        if margin < stats['min_norm']:
            stats['min_norm'] = margin
            stats['min_witness'] = observe(src, cs)
        if nz < src['D']:
            stats['strict'] += 1
            if len(witnesses) < 10:
                witnesses.append(observe(src, cs))
            if stop_strict:
                break
    return dict(stats=stats, witnesses=witnesses)
