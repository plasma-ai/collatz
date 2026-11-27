from checks import require, load_word
'Exact first tests of the PS asymptotic partition repair, not a finite barrier certificate.'
import argparse
from collections import defaultdict
from itertools import product
import json
import math
from pathlib import Path
import random
import time
import gmpy2 as g
from gmpy2 import mpz, mpq
from forms import source, canonical, bounded, val

def literal(word):
    K, E = (len(word), sum(word))
    D = (mpz(1) << E) - mpz(3) ** K
    require(D > 0 and g.gcd(D, 6) == 1, 'exact check: D > 0 and g.gcd(D, 6) == 1')
    S, A = (mpz(0), 0)
    for a in word:
        S = 3 * S + (mpz(1) << A)
        A += a
    nums = [S]
    for a in word:
        t = 3 * nums[-1] + D
        require(t % (1 << a) == 0, 'exact check: t % (1 << a) == 0')
        nums.append(t >> a)
    require(nums.pop() == S, 'exact check: nums.pop() == S')
    require(all((n > 0 and n % 2 for n in nums)), 'exact check: all((n > 0 and n % 2 for n in nums))')
    hs = []
    for n in nums:
        h = n.bit_length() - D.bit_length()
        if n < D << h if h >= 0 else n << -h < D:
            h -= 1
        hs.append(h)
    byh = defaultdict(list)
    for i, h in enumerate(hs):
        byh[h].append(i)
    return dict(w=word, n=nums, D=D, K=K, E=E, h=hs, byh=byh)

def closing_parameters(K, E):
    if K % 2:
        r = E % 6 or 6
        close = [r]
    else:
        r = 2 + (E - 2) % 6
        close = [1, r - 1]
    s = (E - r) // 6
    mc = (K - len(close)) // 2 - s
    md = s - mc
    require(mc > 0 and md > 0, 'exact check: mc > 0 and md > 0')
    require(4 * mc + 2 * md + len(close) == K, 'exact check: 4 * mc + 2 * md + len(close) == K')
    require(6 * (mc + md) + sum(close) == E, 'exact check: 6 * (mc + md) + sum(close) == E')
    require(1 <= min(close) <= max(close) <= 6, 'exact check: 1 <= min(close) <= max(close) <= 6')
    return (mc, md, close)

def collapse(src, vec, labs):
    """Labels in cyclic order, first/last inclusive; returns both affine views."""
    first, last = (labs[0], labs[-1])
    K = src['K']
    ell = (last - first) % K
    R, Q = (mpq(1), mpq(0))
    A, B, S = (mpq(0), mpq(0), 0)
    for off in range(ell + 1):
        i = (first + off) % K
        if i in vec:
            A += vec[i] * R
            B += vec[i] * Q
        if off < ell:
            a = src['w'][i]
            R = 3 * R / (1 << a)
            Q = (3 * Q + 1) / (1 << a)
            S += a
    ar = A / R
    br = B - ar * Q
    integer_a = A * (mpz(1) << S)
    require(integer_a.denominator == 1, 'exact check: integer_a.denominator == 1')
    require(ar * mpz(3) ** ell == integer_a, 'exact check: ar * mpz(3) ** ell == integer_a')
    actual = sum((vec.get(i, 0) * src['n'][i] for i in labs), mpz(0)) / mpq(src['D'])
    require(A * mpq(src['n'][first], src['D']) + B == actual, "exact check: A * mpq(src['n'][first], src['D']) + B == actual")
    require(ar * mpq(src['n'][last], src['D']) + br == actual, "exact check: ar * mpq(src['n'][last], src['D']) + br == actual")
    return dict(A=A, B=B, ar=ar, br=br, a=integer_a.numerator, ell=ell, S=S)

def valuation(q, p):
    return val(q.numerator, p) - val(q.denominator, p)

def content(rows):
    vals2 = [r['ar'] for r in rows] + [sum((r['br'] for r in rows), mpq(0))]
    vals3 = [r['A'] for r in rows] + [sum((r['B'] for r in rows), mpq(0))]
    if not any(vals2):
        return None
    s2 = min((valuation(a, 2) for a in vals2 if a))
    s3 = min((valuation(a, 3) for a in vals3 if a))
    require(min(s2, s3) >= 0, 'exact check: min(s2, s3) >= 0')
    gam = (mpz(1) << s2) * mpz(3) ** s3
    for r in rows:
        if r['a']:
            require(r['a'] % gam == 0, "exact check: r['a'] % gam == 0")
    return (gam, s2, s3)

def partition(labs, K, T):
    labs = sorted(labs)
    cut = next((j for j in range(len(labs)) if (labs[(j + 1) % len(labs)] - labs[j]) % K >= T))
    cyc = labs[cut + 1:] + labs[:cut + 1]
    out = [[cyc[0]]]
    for i in cyc[1:]:
        if (i - out[-1][-1]) % K < T:
            out[-1].append(i)
        else:
            out.append([i])
    require(all(((c[-1] - c[0]) % K <= (len(c) - 1) * T for c in out)), 'exact check: all(((c[-1] - c[0]) % K <= (len(c) - 1) * T for c in out))')
    return out

def ge_pow2(n, d, e):
    return n >= d << e if e >= 0 else n << -e >= d

def wide_test(src, count):
    rng = random.Random(272828)
    weights = [(p, q) for p in range(-3, 4) for q in range(1, 4) if p and math.gcd(p, q) == 1]
    stats = defaultdict(int)
    for _ in range(count):
        labs = rng.sample(range(src['K']), 3)
        tri = canonical(src, labs)
        choices = [(s, t) for t in labs for s in src['byh'][src['h'][t]] if s != t]
        forms = [tri]
        if choices:
            p, q = rng.choice(weights)
            forms.append(bounded(tri, rng.choice(choices), p, q)[0])
        for cs0 in forms:
            cs = {i: c for i, c in cs0.items() if c}
            if not cs:
                continue
            H = max((src['h'][i] for i in cs))
            low = min((src['h'][i] for i in cs))
            if H - low <= 22:
                stats['narrow'] += 1
                continue
            B = max((abs(c) for c in cs.values()))
            Z = sum((c * src['n'][i] for i, c in cs.items()), mpz(0))
            require(ge_pow2(abs(Z), B * src['D'], H - 15 - 5), "exact check: ge_pow2(abs(Z), B * src['D'], H - 15 - 5)")
            T = max(1, H // 100)
            parts = partition(cs, src['K'], T)
            rows = [collapse(src, cs, c) for c in parts]
            gc = content(rows)
            require(gc is not None, 'exact check: gc is not None')
            gam, s2, s3 = gc
            nz = [r for r in rows if r['a']]
            if not nz:
                require(Z % src['D'] == 0, "exact check: Z % src['D'] == 0")
                stats['constant'] += 1
                continue
            ell = min((r['ell'] for r in nz))
            require(gam <= 4 * B * (mpz(1) << 8 * ell), 'exact check: gam <= 4 * B * (mpz(1) << 8 * ell)')
            require(ge_pow2(abs(Z), gam * src['D'], H - 15 - 7 - 8 * ell), "exact check: ge_pow2(abs(Z), gam * src['D'], H - 15 - 7 - 8 * ell)")
            stats['wide'] += 1
            stats['content_nontrivial'] += gam > 1
            stats['max_ell'] = max(stats['max_ell'], ell)
    return dict(stats)

def narrow_test(src, count):
    rng = random.Random(87652)
    peak = 4 * src['mc']
    weights = [(p, q) for p in range(-3, 4) for q in range(1, 4) if p and math.gcd(p, q) == 1]
    stats = defaultdict(int)
    best = 0.0
    for _ in range(count):
        anchor = rng.randrange(10, peak - 10)
        H = src['h'][anchor]
        pool = [i for hh in range(H, H + 21) for i in src['byh'].get(hh, []) if 0 < i < src['K'] - 1]
        if len(pool) < 4:
            continue
        labs = rng.sample(pool, 3)
        cs = canonical(src, labs)
        choices = [(s, t) for t in labs for s in src['byh'][src['h'][t]] if s != t and 0 < s < src['K'] - 1]
        if choices and rng.randrange(2):
            p, q = rng.choice(weights)
            cs = bounded(cs, rng.choice(choices), p, q)[0]
        cs = {i: c for i, c in cs.items() if c}
        climb = sorted((i for i in cs if i < peak))
        descent = sorted((i for i in cs if i >= peak))
        if not climb or not descent:
            continue
        rows = [collapse(src, cs, climb), collapse(src, cs, descent)]
        gc = content(rows)
        stats['two_regions'] += 1
        if not rows[0]['A'] or not rows[1]['A']:
            stats['zero_leading'] += 1
            continue
        a, b = (climb[0], descent[0])
        q = b - a
        S = sum(src['w'][a:b])
        R = mpq(mpz(3) ** q, mpz(1) << S)
        X = mpq(src['n'][a], src['D'])
        Y = mpq(src['n'][b], src['D'])
        affine = Y - R * X
        require(0 < affine <= 512 * (1 + R), 'exact check: 0 < affine <= 512 * (1 + R)')
        best = max(best, float(affine / (1 + R)))
        ratio = -rows[0]['A'] / rows[1]['A']
        if ratio > 0:
            if q > abs(valuation(ratio, 3)):
                require(R != ratio, 'exact check: R != ratio')
                stats['nonzero_by_three_valuation'] += 1
            elif R == ratio:
                stats['exact_homogeneous_zero'] += 1
        require(gc is not None, 'exact check: gc is not None')
    return dict(stats) | dict(max_peak_affine_ratio=best)

def tail_test():
    climb = [[3, 1, 1, 1], [1, 3, 1, 1], [1, 1, 3, 1], [1, 1, 1, 3]]
    descent = [[2, 4], [4, 2]]
    vectors = [(1, -2, 3, -2), (3, -2, 1, -2), (1, -9, 3, 5), (9, -8, -3, 2), (81, -64, -81, 64)]
    groups = {}
    formal_zeros = 0
    for choices in product(range(4), range(4), range(4), range(4), range(2), range(2), range(2)):
        word = sum((climb[c] for c in choices[:4]), []) + sum((descent[c] for c in choices[4:]), []) + [1, 4]
        src = literal(word)
        for v, coefs in enumerate(vectors):
            vec = dict(zip([0, 4, 12, 16], coefs))
            rows = [collapse(src, vec, [0, 4]), collapse(src, vec, [12, 16])]
            gc = content(rows)
            Z = sum((c * src['n'][i] for i, c in vec.items()), mpz(0))
            if gc is None:
                require(Z == 0, 'exact check: Z == 0')
                formal_zeros += 1
                continue
            gam, s2, s3 = gc
            key = (v, choices[0], choices[3])
            st = groups.setdefault(key, dict(vector=v, count=0, tail2=0, tail3=0, s2=s2, s3=s3))
            require((s2, s3) == (st['s2'], st['s3']), "exact check: (s2, s3) == (st['s2'], st['s3'])")
            st['count'] += 1
            st['tail2'] += not Z or val(Z, 2) - s2 >= 12
            st['tail3'] += not Z or val(Z, 3) - s3 >= 4
            units2 = [i for i, r in enumerate(rows) if r['ar'] and valuation(r['ar'], 2) == s2]
            units3 = [i for i, r in enumerate(rows) if r['A'] and valuation(r['A'], 3) == s3]
            st['bound2_den'] = 16 if 0 in units2 else 4 if 1 in units2 else 0
            st['bound3_den'] = 4 if 1 in units3 else 2 if 0 in units3 else 0
    for st in groups.values():
        for p in [2, 3]:
            den = st[f'bound{p}_den']
            require(st[f'tail{p}'] * den <= st['count'] if den else st[f'tail{p}'] == 0, "exact check: st[f'tail{p}'] * den <= st['count'] if den else st[f'tail{p}'] == 0")
    return dict(words=2048, forms=len(vectors), evaluations=2048 * len(vectors), contexts=len(groups), formal_zeros=formal_zeros, tails2=sum((s['tail2'] for s in groups.values())), tails3=sum((s['tail3'] for s in groups.values())), rows=list(groups.values()))
