#!/usr/bin/env python3
"""Exact and certified checks of the steps in the proof of L13502.

The claim bounds, for every budget k, the number of depths d at which two
windows within k deviations of constant words and an integer of the
boundary interval violate the boundary inequality, and draws the
consequence for the words of the logarithmic-depth family. Its proof rests
on a published theorem (Evertse and Ferretti 2013, Theorem 3.1), which
this run does not rerun, and on elementary steps, which it checks. Integer
and rational arithmetic is exact; real comparisons use ball arithmetic
(python-flint arb, 256 bits) and count only when they are certain.

Checks, by part (the proof page's sections are named in brackets):

A. Rows built from words with fitted partial matches [sections 1 to 6].
   First the elementary facts at depths 6..40, 64, 65, 1024, 1025: the
   multiplier window, the fixed points of the constant choices and their
   valuations, the join valuation d for all four template pairs, the hop
   composition and the concatenation of tolls. Then rows: windows u, v of a
   free length, an integer Z fitted by the Chinese remainder theorem to a
   matching suffix of u and prefix of v, the truncation of section 2, and
   for every pair of templates and several thresholds: the integrality of
   Y and W, the pieces of the precision bound (T2), the bounds on Y, the
   transfer identity (T4), the valuations, odd cofactors and order (T5), the
   comparability (T6) in exact form, the grouping and divisibility (Q1), the
   group cofactor bound (Q2), the exact three-place product against its
   bound (P1), the size bounds, the height bound H |T_C| >= U and the
   three variation sums before division by log2 H. Exhaustive at depths
   8 and 11 with windows of length 3 (all words, all matched lengths);
   random at depths 6..15 with length up to 6 and at depths 1024, 1025,
   1500 with length up to 3.
B. The grouping at the true scale of exponents [sections 3, 4 and 9]:
   M = 2^(d-6), L = ceil(2M/d), d = 1024..1122, budgets k up to 64,
   deviations uniform, clustered, at the window edges and at geometric
   scales, truncations l, r in 0..L. Order of the valuations, (T6) with a
   rational upper bound for log2 3, the grouping at lambda =
   M/(1024(k+1)), the span bound of (Q1), the gaps between groups, the
   number of groups and s < 10M; then, for two depths in one residue class
   modulo g_k = 15 + ceil(log2(k+1)) with equal group counts, the strict
   order of every column difference that section 9 uses. Control: for
   depths closer than g_k the order fails for some pairs.
C. Determinants on chains of scaled-down levels [section 9]: rows
   (T_C1, ..., T_C(m-1), U + sum T_C) with genuine partial matches built
   by the Chinese remainder theorem, m = 2, 3, 4, where the threshold of
   each level is the valuation range of the level before it. The
   reverse diagonal is the unique permutation of least 2-adic valuation
   (all permutations enumerated), the determinant is nonzero and its
   valuation is that sum. Control: with the threshold not tied to the
   earlier level, the reverse diagonal stops being the unique minimum in
   some chains.
D. Constants [sections 1, 2, 5 to 8, 10 to 14 and 16]: the profile count
   below 2^(30m) and the count of Theorem 3.1 below 2^(50m) for
   m = 2..6000 (2..600 with --quick), one displayed inequality of the
   source at these parameters (not a check of its proof), the total
   against 2^(160(k+2)), the margins of sections 1, 2, 5 and 11 and the
   disjoint windows of section 11 at depths 1024..1100, 2000 and 5000,
   the thresholds of sections 12 and 13, the numbers of the remark of
   section 14 and those of the fallback of section 16.
E. The example of section 15: the windows on a grid of free lengths
   (positions, gaps, distance to constant words), and the arithmetic of
   its budgets at the true depths.
F. Words of the family followed by an integer for 36 hops [sections 11
   and 14]: the hop law from the shortcut map, the boundary identities at
   d = 8, 9, 10 with exact valuations, Z = Gamma (N + eta) with
   0 <= eta < 2, and the exact identity of the unit vector of section 14.

What the run does not check: no triple that violates the boundary
inequality is produced at any depth (the claim is an upper bound and none
is expected); the determinants are computed at scaled-down levels with
dimension at most 4, and at the true scale only the exponents are
checked; the published theorem is not rerun. These finite checks
accompany the proof and do not replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13502_depth_change_deviation_count/evidence/main.py

Runtime: about half a minute full, about five seconds with --quick.
"""

from __future__ import annotations

import itertools
import random
import sys
from bisect import bisect_left
from fractions import Fraction
from math import comb, gcd, isqrt, prod

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

SEED = 13502
# rational bounds for log2 3, certified in part D
ALPHA_LO = Fraction(15849625007211561, 10**16)
ALPHA_HI = Fraction(15849625007211563, 10**16)
# random rows of part A, rows of part B, chains of part C
FULL_ROWS, QUICK_ROWS = 1200, 200
FULL_BIG_ROWS, QUICK_BIG_ROWS = 200, 40
FULL_SCALE, QUICK_SCALE = 1500, 200
FULL_CHAINS = {2: 40, 3: 40, 4: 20}
QUICK_CHAINS = {2: 8, 3: 8, 4: 3}
FULL_CONTROL = {3: 30, 4: 15}
QUICK_CONTROL = {3: 8, 4: 4}
# range of m in the numeric checks of part D
FULL_M, QUICK_M = 6000, 600


def val(n: int, p: int) -> int:
    """Return the p-adic valuation of a nonzero integer."""
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    powers = [p]
    while n % (powers[-1] * powers[-1]) == 0:
        powers.append(powers[-1] * powers[-1])
    count = 0
    for i in range(len(powers) - 1, -1, -1):
        while n % powers[i] == 0:
            n //= powers[i]
            count += 1 << i
    return count


def valf(x: Fraction, p: int) -> int:
    """Return the p-adic valuation of a nonzero rational."""
    return val(x.numerator, p) - val(x.denominator, p)


def a_of(f: int) -> int:
    """Return a_f = floor(f log2 3) - 2."""
    return (3**f).bit_length() - 3


def steps(word: list[int], f: int) -> list[int]:
    """Return s_0, ..., s_n of a word at depth f."""
    a = a_of(f)
    out = [0]
    for bit in word:
        out.append(out[-1] + a + bit)
    return out


def toll(word: list[int], f: int) -> int:
    """Return A_f(word) = C_f sum_i 3^(f(n-1-i)) 2^(s_i), from its definition."""
    s = steps(word, f)
    n = len(word)
    return (3**f - 2**f) * sum(3 ** (f * (n - 1 - i)) * 2 ** s[i] for i in range(n))


def fixed_point(f: int, c: int) -> Fraction:
    """Return rho_(f,c) = -C_f / (D_f - 2^(a_f + c))."""
    return Fraction(-(3**f - 2**f), 3**f - 2 ** (a_of(f) + c))


def crt(r1: int, m1: int, r2: int, m2: int) -> int:
    """Return the least nonnegative x with x = r1 mod m1 and x = r2 mod m2."""
    t = ((r2 - r1) * pow(m1, -1, m2)) % m2 if m2 > 1 else 0
    return (r1 + m1 * t) % (m1 * m2)


def fit(d: int, suffix: list[int], prefix: list[int], mult: int) -> int:
    """Return a positive integer matching suffix at depth d and prefix at depth d+1."""
    e = d + 1
    m3 = 3 ** (d * len(suffix))
    m2 = 2 ** steps(prefix, e)[-1]
    z3 = (
        (toll(suffix, d) * pow(2 ** steps(suffix, d)[-1], -1, m3)) % m3 if m3 > 1 else 0
    )
    z2 = (-toll(prefix, e) * pow(3 ** (e * len(prefix)), -1, m2)) % m2 if m2 > 1 else 0
    z = crt(z3, m3, z2, m2) + mult * m3 * m2
    return z if z > 0 else m3 * m2


def truncate(d: int, u: list[int], v: list[int], z: int) -> dict:
    """Return the truncation of section 2 of a witness (u, v, z)."""
    e = d + 1
    width = len(u)
    su, sv = steps(u, d), steps(v, e)
    x3 = 2 ** su[-1] * z - toll(u, d)
    m3 = d * width if x3 == 0 else min(d * width, val(x3, 3))  # V_- = alpha m3
    x2 = 3 ** (e * width) * z + toll(v, e)
    vplus = sv[-1] if x2 == 0 else min(sv[-1], val(x2, 2))
    ell = m3 // d
    r = max(j for j in range(width + 1) if sv[j] <= vplus)
    return {
        'l': ell,
        'r': r,
        'm3': m3,
        'vplus': vplus,
        'sv': sv,
        'uu': u[width - ell :],
        'vv': v[:r],
    }


def transfer(d: int, uu: list[int], vv: list[int], z: int, cm: int, cp: int) -> dict:
    """Return the source coordinate and the corrections of section 3."""
    e = d + 1
    ell, r = len(uu), len(vv)
    ad, ae = a_of(d), a_of(e)
    su, sv = steps(uu, d), steps(vv, e)
    sm, sp = su[-1], sv[-1]
    ynum = 2**sm * z - toll(uu, d)
    wnum = 3 ** (e * r) * z + toll(vv, e)
    integral = ynum % 3 ** (d * ell) == 0 and wnum % 2**sp == 0
    y, w = ynum // 3 ** (d * ell), wnum // 2**sp
    b0 = (3**d - 2 ** (ad + cm)) * (3**e - 2 ** (ae + cp))
    rd = -(3**d - 2**d) * (3**e - 2 ** (ae + cp))  # b0 rho_d
    re = -(3**e - 2**e) * (3**d - 2 ** (ad + cm))  # b0 rho_e
    big_g = 3 ** (d * ell + e * r)
    terms = []  # (T, kappa, p, side, end-clock offset)
    for i in range(ell):
        if uu[i] != cm:
            corr = (2 ** (ad + cm) - 2 ** (ad + uu[i])) * rd
            p3 = d * (ell - 1 - i) + e * r
            terms.append((2 ** su[i] * 3**p3 * corr, su[i] + ad, p3, 'old', uu[i]))
    terms.append((2**sm * 3 ** (e * r) * (rd - re), sm + d, e * r, 'join', -d))
    for i in range(r):
        if vv[i] != cp:
            corr = (2 ** (ae + cp) - 2 ** (ae + vv[i])) * re
            p3 = e * (r - 1 - i)
            terms.append(
                (2 ** (sm + sv[i]) * 3**p3 * corr, sm + sv[i] + ae, p3, 'new', vv[i])
            )
    return {
        'd': d,
        'l': ell,
        'r': r,
        'sm': sm,
        'sp': sp,
        's': sm + sp,
        'y': y,
        'w': w,
        'z': z,
        'integral': integral,
        'b0': b0,
        'rd': rd,
        're': re,
        'G': big_g,
        'U': big_g * (b0 * y - rd),
        'terms': terms,
        'uu': uu,
        'vv': vv,
        'cm': cm,
        'cp': cp,
    }


def grouping(row: dict, lam: int | Fraction) -> dict:
    """Return the grouping of section 4 at threshold lam."""
    s = row['s']
    kept = [t for t in row['terms'] if t[1] < s]
    marks = [t[1] for t in kept] + [s]
    groups = [[0]]
    for i in range(1, len(marks)):
        if marks[i] - marks[i - 1] <= lam:
            groups[-1].append(i)
        else:
            groups.append([i])
    end = groups.pop()
    s0 = marks[end[0]]
    cols = []
    for grp in groups:
        total = sum(kept[i][0] for i in grp)
        mu, last = kept[grp[0]][1], kept[grp[-1]][1]
        cols.append(
            {
                'T': total,
                'mu': mu,
                'span': last - mu,
                'p': kept[grp[-1]][2],
                'size': len(grp),
                'sides': {kept[i][3] for i in grp},
            }
        )
    return {
        's0': s0,
        'cols': cols,
        'gaps': len(marks) - 1,
        'end_size': len(end),
        'marks': marks,
    }


def row_checks(row: dict, grp: dict, lam: int | Fraction) -> dict[str, bool]:
    """Return the outcome of every exact check of sections 3 to 6 on one row."""
    d = row['d']
    e = d + 1
    s, b0, big_g, u0, y, z = row['s'], row['b0'], row['G'], row['U'], row['y'], row['z']
    terms = row['terms']
    out = {}
    # (T4): U + sum T = 2^s b0 (W - rho_e)
    out['(T4) transfer identity'] = u0 + sum(t[0] for t in terms) == 2**s * (
        b0 * row['w'] - row['re']
    )
    # (T5): T = 2^kappa 3^p c with c odd, |c| < 2 b0; order of the valuations
    ok = True
    for value, kappa, p3, _, _ in terms:
        unit = 2**kappa * 3**p3
        ok &= (
            value % unit == 0
            and (value // unit) % 2 == 1
            and abs(value // unit) < 2 * b0
        )
    kaps = [t[1] for t in terms]
    ok &= all(kaps[i] < kaps[i + 1] for i in range(len(kaps) - 1))
    ok &= all(t[1] <= row['sm'] for t in terms if t[3] == 'old')
    ok &= all(t[1] == row['sm'] + d for t in terms if t[3] == 'join')
    ok &= all(t[1] >= row['sm'] + a_of(e) for t in terms if t[3] == 'new')
    out['(T5) valuations, odd cofactors, order'] = ok
    # (T6) in exact form: 3^(p_i - p_j) <= 2^(2(kappa_j - kappa_i) + 2e)
    out['(T6) comparability'] = all(
        terms[i][2] >= terms[j][2]
        and 3 ** (terms[i][2] - terms[j][2])
        <= 2 ** (2 * (terms[j][1] - terms[i][1]) + 2 * e)
        for i in range(len(terms))
        for j in range(i + 1, len(terms))
    )
    # (Q1): divisibility, the span bound, gaps between groups
    cols, s0 = grp['cols'], grp['s0']
    spans = sum(c['span'] for c in cols)
    ok = (u0 + sum(c['T'] for c in cols)) % 2**s0 == 0
    ok &= (s - s0) + spans <= grp['gaps'] * lam and grp['gaps'] <= len(terms)
    ok &= all(
        cols[j + 1]['mu'] - (cols[j]['mu'] + cols[j]['span']) > lam
        for j in range(len(cols) - 1)
    )
    if cols:
        ok &= s0 - (cols[-1]['mu'] + cols[-1]['span']) > lam
    out['(Q1) grouping and divisibility'] = ok
    # (Q2): T_C = 2^mu 3^p c_C, c_C odd, |c_C| <= 2 b0 |C| 2^(3 w_C + 2e)
    ok = True
    for c in cols:
        unit = 2 ** c['mu'] * 3 ** c['p']
        ok &= c['T'] % unit == 0 and (c['T'] // unit) % 2 == 1
        ok &= abs(c['T'] // unit) <= 2 * b0 * c['size'] * 2 ** (3 * c['span'] + 2 * e)
    out['(Q2) group cofactors'] = ok
    # (P1): the exact three-place product against b0 (Z + 2) 2^(-s0) prod |c_C|
    zvec = [u0] + [c['T'] for c in cols]
    total = sum(zvec)
    cofs = [abs(c['T']) // (2 ** c['mu'] * 3 ** c['p']) for c in cols]
    product = Fraction(u0, 3 ** val(u0, 3)) / 2 ** val(total, 2)
    for value in zvec[1:]:
        product *= Fraction(abs(value), 2 ** val(value, 2) * 3 ** val(value, 3))
    ok = Fraction(u0, 3 ** val(u0, 3)) <= b0 * (y + 2)
    ok &= all(
        Fraction(abs(c['T']), 2 ** val(c['T'], 2) * 3 ** val(c['T'], 3)) <= q
        for c, q in zip(cols, cofs)
    )
    ok &= product <= Fraction(b0 * (z + 2) * prod(cofs), 2**s0)
    out['(P1) three-place product'] = ok
    # sizes: |T_i| < 2 b0 G, sum |T_i| Y < 2 (#terms) U, and H |T_C| >= U
    ok = all(abs(t[0]) < 2 * b0 * big_g for t in terms) and u0 > 0
    ok &= sum(abs(t[0]) for t in terms) * y < 2 * len(terms) * u0
    g = 0
    for value in zvec:
        g = gcd(g, value)
    height = Fraction(max(abs(x) for x in zvec), g)
    ok &= all(height * abs(c['T']) >= u0 for c in cols)
    out['sizes and height'] = ok
    # section 6: the three variation sums before division by log2 H
    c_u = b0 * y - row['rd']
    mus = [0] + [c['mu'] for c in cols]
    ps = [row['l'] * d + row['r'] * e] + [c['p'] for c in cols]
    cs = [c_u, *cofs]
    ok = u0 == 3 ** ps[0] * c_u and c_u > 0
    ok &= all(mus[j] <= mus[j + 1] and ps[j] >= ps[j + 1] for j in range(len(cols)))
    big = prod(max(abs(zvec[j]), abs(zvec[j + 1])) for j in range(len(cols)))
    small = prod(min(abs(zvec[j]), abs(zvec[j + 1])) for j in range(len(cols)))
    ok &= big <= 2 ** (mus[-1] - mus[0]) * 3 ** (ps[0] - ps[-1]) * prod(cs) ** 2 * small
    ternary = [val(x, 3) for x in zvec]
    ok &= sum(abs(ternary[j + 1] - ternary[j]) for j in range(len(cols))) <= (
        ps[0] - ps[-1] + 2 * sum(val(c, 3) for c in cs)
    )
    binary = [val(total, 2), *mus[1:]]
    ok &= (
        binary[0] >= s0
        and sum(abs(binary[j + 1] - binary[j]) for j in range(len(cols)))
        <= binary[0] + mus[-1]
    )
    out['variation sums'] = ok
    return out


def boundary_checks(
    d: int, u: list[int], v: list[int], z: int, lo: int, ln: int
) -> dict:
    """Return the checks of section 2 on a witness fitted to lo + ln matches."""
    e = d + 1
    width = len(u)
    tr = truncate(d, u, v, z)
    ell, r = tr['l'], tr['r']
    out = {'matches kept': ell >= lo and r >= ln}
    row = transfer(d, tr['uu'], tr['vv'], z, 0, 0)
    sm, sp = row['sm'], row['sp']
    # the pieces of (T2)
    ok = 2 ** (sm + 3 * ell) >= 3 ** (d * ell)  # alpha d l <= s^- + 3l
    ok &= tr['vplus'] <= sp if r == width else tr['vplus'] < sp + a_of(e) + 1
    ok &= 2 ** (a_of(e) + 1) * 3**d < 2 ** (5 * e)  # alpha d + a_e + 1 < 5e
    out['(T2) precision bound pieces'] = ok
    # Y and W integral, the bounds 8^(-l) Z - 2 < Y <= Z, and the composed hops
    y = row['y']
    ok = row['integral'] and 0 < y <= z and 8**ell * (y + 2) > z
    path = Fraction(y)
    for bit in tr['uu']:
        path = (3**d * path + 3**d - 2**d) / 2 ** (a_of(d) + bit)
    ok &= path == z
    for bit in tr['vv']:
        path = (3**e * path + 3**e - 2**e) / 2 ** (a_of(e) + bit)
    ok &= path == row['w']
    out['Y, W integral and bounded'] = ok
    return {'checks': out, 'tr': tr}


def part_a_facts(checker: Checker, rng: random.Random) -> None:
    """Check the elementary facts of section 1."""
    depths = [*range(6, 41), 64, 65, 1024, 1025]
    bad = {'window': 0, 'fixed': 0, 'join': 0, 'compose': 0}
    for f in depths:
        a, big_d, c_f = a_of(f), 3**f, 3**f - 2**f
        bad['window'] += not (
            a > f and 4**a >= big_d and big_d < 8 * 2**a and 2 * 2 ** (a + 1) < big_d
        )
        for c in (0, 1):
            rho = fixed_point(f, c)
            ok = -2 < rho < 0 and 2 ** (a + c) * rho == big_d * rho + c_f
            ok &= valf(rho + 1, 2) == f and valf(rho, 2) == 0 and valf(rho, 3) == 0
            bad['fixed'] += not ok
            for c2 in (0, 1):
                bad['join'] += valf(rho - fixed_point(f + 1, c2), 2) != f
        for _ in range(5):
            n = rng.randint(1, 6)
            word = [rng.randint(0, 1) for _ in range(n)]
            y0 = Fraction(rng.randint(-50, 50), rng.choice([1, 5, 7, 11]))
            y = y0
            for bit in word:
                y = (big_d * y + c_f) / 2 ** (a + bit)
            ok = 2 ** steps(word, f)[-1] * y == big_d**n * y0 + toll(word, f)
            cut = rng.randint(0, n)
            p, q = word[:cut], word[cut:]
            ok &= toll(word, f) == big_d ** len(q) * toll(p, f) + 2 ** steps(p, f)[
                -1
            ] * toll(q, f)
            ok &= 0 <= Fraction(toll(word, f), big_d**n) < 2
            bad['compose'] += not ok
    scope = 'f = 6..40, 64, 65, 1024, 1025'
    checker.check(
        f'A facts: a_f > f, 4^(a_f) >= 3^f, 1/8 < 2^(a_f+b)/3^f < 1/2, {scope}',
        bad['window'] == 0,
        f'{bad["window"]} failed',
    )
    checker.check(
        f'A facts: fixed points in (-2,0), units at 2 and 3, v2(rho+1) = f, {scope}',
        bad['fixed'] == 0,
        f'{bad["fixed"]} failed',
    )
    checker.check(
        f"A facts: v2(rho_(f,c) - rho_(f+1,c')) = f for all four pairs, {scope}",
        bad['join'] == 0,
        f'{bad["join"]} failed',
    )
    checker.check(
        f'A facts: hop composition, toll concatenation, 0 <= A/3^(fn) < 2, {scope}',
        bad['compose'] == 0,
        f'{bad["compose"]} failed',
    )


def part_a_rows(
    checker: Checker, rng: random.Random, count: int, big_count: int
) -> None:
    """Check sections 2 to 6 on rows with fitted partial matches."""
    failed: dict[str, int] = {}
    stats = {'boundaries': 0, 'rows': 0, 'groups2': 0, 'mixed': 0, 'discarded': 0}

    def run(
        d: int,
        u: list[int],
        v: list[int],
        lo: int,
        ln: int,
        mult: int,
        templates: list[tuple[int, int]],
        lams: list[int | Fraction],
    ) -> None:
        z = fit(d, u[len(u) - lo :], v[:ln], mult)
        res = boundary_checks(d, u, v, z, lo, ln)
        stats['boundaries'] += 1
        for name, ok in res['checks'].items():
            failed[name] = failed.get(name, 0) + (not ok)
        tr = res['tr']
        for cm, cp in templates:
            row = transfer(d, tr['uu'], tr['vv'], z, cm, cp)
            for lam in lams:
                grp = grouping(row, lam)
                stats['rows'] += 1
                stats['groups2'] += len(grp['cols']) >= 1
                stats['mixed'] += any(len(c['sides']) > 1 for c in grp['cols'])
                stats['discarded'] += grp['end_size'] > 1
                for name, ok in row_checks(row, grp, lam).items():
                    failed[name] = failed.get(name, 0) + (not ok)

    all_templates = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for d in (8, 11):
        for uw in range(8):
            for vw in range(8):
                u = [(uw >> i) & 1 for i in range(3)]
                v = [(vw >> i) & 1 for i in range(3)]
                for lo in range(4):
                    for ln in range(4):
                        run(
                            d,
                            u,
                            v,
                            lo,
                            ln,
                            rng.randint(0, 3),
                            all_templates,
                            (0, 4, 14, 32),
                        )
    exhaustive = stats['rows']
    for _ in range(count):
        d = rng.choice([6, 7, 9, 12, 15])
        width = rng.randint(1, 6)
        u = [rng.randint(0, 1) for _ in range(width)]
        v = [rng.randint(0, 1) for _ in range(width)]
        run(
            d,
            u,
            v,
            rng.randint(0, width),
            rng.randint(0, width),
            rng.randint(0, 5),
            [rng.choice(all_templates)],
            (rng.choice([0, 3, 10, 40, 200]),),
        )
    for _ in range(big_count):
        d = rng.choice([1024, 1025, 1500])
        width = rng.randint(1, 3)
        u = [rng.randint(0, 1) for _ in range(width)]
        v = [rng.randint(0, 1) for _ in range(width)]
        run(
            d,
            u,
            v,
            rng.randint(0, width),
            rng.randint(0, width),
            rng.randint(0, 3),
            [rng.choice(all_templates)],
            (rng.choice([0, d, 3 * d, 10**9]),),
        )
    for name in sorted(failed):
        checker.check(f'A {name}', failed[name] == 0, f'{failed[name]} failed')
    print(
        f'  {stats["boundaries"]} witnesses, {stats["rows"]} rows ({exhaustive} exhaustive'
        f' at depths 8, 11); {stats["groups2"]} with a retained group,'
        f' {stats["mixed"]} with a group holding terms of two sides,'
        f' {stats["discarded"]} with terms discarded in the endpoint group'
    )
    checker.check(
        'A coverage: rows with retained groups, mixed groups, discarded terms',
        min(stats['groups2'], stats['mixed'], stats['discarded']) > 0,
    )


def scale_row(d: int, k: int, mode: str, rng: random.Random, full: bool) -> dict:
    """Return the exponents of a row at the true scale (section 3), grouped (section 4)."""
    e = d + 1
    big_m = 2 ** (d - 6)
    width = -(-2 * big_m // d)
    ad, ae = a_of(d), a_of(e)
    cm, cp = rng.randint(0, 1), rng.randint(0, 1)
    ell = width if full else rng.choice([width, rng.randint(0, width)])
    r = width if full else rng.choice([width, rng.randint(0, width)])
    n_old = rng.randint(0, k)

    def positions(n: int, size: int) -> list[int]:
        if n == 0 or size == 0:
            return []
        if mode == 'uniform':
            pos = {rng.randrange(size) for _ in range(n)}
        elif mode == 'clustered':
            base = rng.randrange(size)
            pos = {min(size - 1, base + rng.randrange(4 * n + 1)) for _ in range(n)}
        elif mode == 'edge':
            pos = {
                rng.choice(
                    [
                        rng.randrange(min(size, 50)),
                        size - 1 - rng.randrange(min(size, 50)),
                    ]
                )
                for _ in range(n)
            }
        else:
            pos = {min(size - 1, size >> rng.randrange(1, 60)) for _ in range(n)}
        return sorted(pos)

    old, new = positions(n_old, ell), positions(k - n_old, r)

    def s_at(i: int, a: int, c: int, devs: list[int]) -> int:
        return i * (a + c) + (1 - 2 * c) * bisect_left(devs, i)

    sm, sp = s_at(ell, ad, cm, old), s_at(r, ae, cp, new)
    terms = [(s_at(i, ad, cm, old) + ad, d * (ell - 1 - i) + e * r, 'old') for i in old]
    terms.append((sm + d, e * r, 'join'))
    terms += [(sm + s_at(i, ae, cp, new) + ae, e * (r - 1 - i), 'new') for i in new]
    lam = Fraction(big_m, 1024 * (k + 1))
    s = sm + sp
    marks = [t[0] for t in terms if t[0] < s] + [s]
    groups = [[0]]
    for i in range(1, len(marks)):
        if marks[i] - marks[i - 1] <= lam:
            groups[-1].append(i)
        else:
            groups.append([i])
    end = groups.pop()
    return {
        'd': d,
        'k': k,
        'M': big_m,
        'l': ell,
        'r': r,
        'sm': sm,
        's': s,
        'terms': terms,
        'lam': lam,
        'marks': marks,
        'groups': groups,
        's0': marks[end[0]],
        'mus': [marks[g[0]] for g in groups],
        'spans': [marks[g[-1]] - marks[g[0]] for g in groups],
    }


def scale_checks(row: dict) -> bool:
    """Return whether one true-scale row satisfies sections 3 and 4."""
    d, k, big_m, lam = row['d'], row['k'], row['M'], row['lam']
    e = d + 1
    terms, marks, s, s0 = row['terms'], row['marks'], row['s'], row['s0']
    kaps = [t[0] for t in terms]
    ok = all(kaps[i] < kaps[i + 1] for i in range(len(kaps) - 1))
    ok &= all(t[0] <= row['sm'] for t in terms if t[2] == 'old')
    ok &= all(t[0] >= row['sm'] + a_of(e) for t in terms if t[2] == 'new')
    num, den = ALPHA_HI.numerator, ALPHA_HI.denominator
    ok &= all(
        num * (terms[i][1] - terms[j][1])
        <= den * (2 * (terms[j][0] - terms[i][0]) + 2 * e)
        and terms[i][1] >= terms[j][1]
        for i in range(len(terms))
        for j in range(i + 1, len(terms))
    )
    ok &= (s - s0) + sum(row['spans']) <= (k + 1) * lam
    ok &= len(row['groups']) <= k + 1 and all(mu >= 0 for mu in row['mus'])
    ends = [marks[g[-1]] for g in row['groups']]
    ok &= all(row['mus'][j + 1] - ends[j] > lam for j in range(len(ends) - 1))
    if ends:
        ok &= s0 - ends[-1] > lam
    ok &= s < 10 * big_m and ALPHA_HI * (d * row['l'] + e * row['r']) < 10 * big_m
    return ok


def ordered(early: dict, late: dict) -> bool:
    """Return whether every column difference is strictly larger in the later row.

    The columns are the group valuations and the last column, whose
    valuation lies in [s_0, 20M]; the earlier row takes its upper end and
    the later row its lower end.
    """
    a, b = early['mus'], late['mus']
    ok = all(
        b[j] - b[i] > a[j] - a[i] for i in range(len(a)) for j in range(i + 1, len(a))
    )
    return ok and all(late['s0'] - b[i] > 20 * early['M'] - a[i] for i in range(len(a)))


def part_b(checker: Checker, rng: random.Random, trials: int) -> None:
    """Check the exponent bookkeeping at the true scale, and the order of section 9."""
    bad = rows = pairs = pair_bad = close = close_bad = 0
    for _ in range(trials):
        k = rng.choice([0, 1, 2, 5, 12, 40, 64])
        g_k = g_of(k)
        mode = rng.choice(['uniform', 'clustered', 'edge', 'geometric'])
        d1 = rng.randint(1024, 1100)
        base = scale_row(d1, k, mode, rng, False)
        same = scale_row(d1 + g_k, k, mode, rng, False)
        near = scale_row(d1 + rng.randint(1, g_k - 1), k, mode, rng, False)
        for row in (base, same, near):
            bad += not scale_checks(row)
            rows += 1
        if len(base['mus']) == len(same['mus']) >= 1:
            pairs += 1
            pair_bad += not ordered(base, same)
        if len(base['mus']) == len(near['mus']) >= 2:
            close += 1
            close_bad += not ordered(base, near)
    checker.check(
        f'B {rows} true-scale rows (d = 1024..1100+g_k, k <= 64): order, (T6),'
        f' spans <= (k+1) lambda, gaps > lambda, s < 10M',
        bad == 0,
        f'{bad} failed',
    )
    checker.check(
        f'B {pairs} pairs of depths d, d + g_k with equal group counts:'
        f' every column difference strictly larger in the later row',
        pairs > 0 and pair_bad == 0,
        f'{pair_bad} failed',
    )
    checker.check(
        f'B control: of {close} pairs closer than g_k, {close_bad} break the order',
        close_bad > 0,
    )


def g_of(k: int) -> int:
    """Return g_k = 15 + ceil(log2(k+1))."""
    return 15 + (k).bit_length() if k else 15


def level_row(
    rng: random.Random, d: int, hops: int, lam: int, want: int
) -> tuple[list[int], list[int], int] | None:
    """Return a row with exactly `want` retained groups at threshold lam, or None."""
    e = d + 1
    gap = -(-(lam + 4 * (a_of(e) + 1)) // a_of(d)) + 2
    for _ in range(300):
        n_old = rng.randint(0, want - 1)
        n_new = want - 1 - n_old
        l_min = n_old * (gap + 1) + 2
        r_min = (n_new + 1) * (gap + 1) + 2
        if l_min + r_min > hops:
            continue
        ell = l_min + rng.randint(0, hops - l_min - r_min)
        r = hops - ell
        cm, cp = rng.randint(0, 1), rng.randint(0, 1)
        uu, vv = [cm] * ell, [cp] * r
        cur = 0
        for _ in range(n_old):
            cur += gap + rng.randint(0, 1)
            if cur < ell:
                uu[ell - 1 - cur] = 1 - cm
        cur = 0
        for _ in range(n_new):
            cur += gap + rng.randint(0, 1)
            if cur < r:
                vv[cur] = 1 - cp
        z = fit(d, uu, vv, rng.randint(0, 3))
        row = transfer(d, uu, vv, z, cm, cp)
        grp = grouping(row, lam)
        if len(grp['cols']) == want:
            cols = [c['T'] for c in grp['cols']]
            vec = [*cols, row['U'] + sum(cols)]
            return vec, [val(x, 2) for x in vec], grp['s0']
    return None


def bareiss(matrix: list[list[int]]) -> int:
    """Return the determinant of an integer matrix by fraction-free elimination."""
    a = [row[:] for row in matrix]
    size = len(a)
    sign, previous = 1, 1
    for i in range(size - 1):
        if a[i][i] == 0:
            for r in range(i + 1, size):
                if a[r][i] != 0:
                    a[i], a[r] = a[r], a[i]
                    sign = -sign
                    break
            else:
                return 0
        for r in range(i + 1, size):
            for c in range(i + 1, size):
                a[r][c] = (a[r][c] * a[i][i] - a[r][i] * a[i][c]) // previous
        previous = a[i][i]
    return sign * a[size - 1][size - 1]


def chain(
    rng: random.Random, m: int, tied: bool
) -> tuple[list[list[int]], list[list[int]]] | str | None:
    """Return m rows of increasing levels, or None if a level could not be built."""
    d = rng.randint(6, 8)
    lam = 0
    hops = (m + 1) * (-(-4 * (a_of(d + 1) + 1) // a_of(d)) + 4) + rng.randint(0, 3)
    rows, vals = [], []
    for _ in range(m):
        got = level_row(rng, d, hops, lam, m - 1)
        if got is None:
            return None
        vec, vv, s0 = got
        if vv[-1] < s0 or vv[:-1] != sorted(vv[:-1]):
            return 'order'
        rows.append(vec)
        vals.append(vv)
        if tied:
            lam = max(vv) - min(vv)
        d += rng.randint(1, 2)
        gap = -(-(lam + 4 * (a_of(d + 1) + 1)) // a_of(d)) + 2
        hops = (m + 1) * (gap + 2) + rng.randint(0, 3)
    return rows, vals


def part_c(checker: Checker, rng: random.Random, chains: dict, controls: dict) -> None:
    """Check the determinant of section 9 on chains of scaled-down levels."""
    for m, count in chains.items():
        built = good = 0
        bad = 0
        for _ in range(count * 3):
            if built == count:
                break
            got = chain(rng, m, True)
            if got is None:
                continue
            built += 1
            if got == 'order':
                bad += 1
                continue
            rows, vals = got
            hyp = all(
                min(vals[b][j + 1] - vals[b][j] for j in range(m - 1))
                > max(vals[a]) - min(vals[a])
                for a in range(m)
                for b in range(a + 1, m)
            )
            sums = sorted(
                (sum(vals[i][p[i]] for i in range(m)), p)
                for p in itertools.permutations(range(m))
            )
            reverse = tuple(range(m - 1, -1, -1))
            unique = sums[0][1] == reverse and sums[1][0] > sums[0][0]
            det = bareiss(rows)
            ok = hyp and unique and det != 0 and val(det, 2) == sums[0][0]
            good += ok
            bad += not ok
        checker.check(
            f'C m = {m}: {built} chains; separation holds, reverse diagonal the'
            f' unique minimum, det != 0 with that valuation',
            built > 0 and bad == 0,
            f'{bad} failed',
        )
    for m, count in controls.items():
        built = broken = 0
        for _ in range(count * 3):
            if built == count:
                break
            got = chain(rng, m, False)
            if got is None or got == 'order':
                continue
            built += 1
            rows, vals = got
            sums = sorted(
                (sum(vals[i][p[i]] for i in range(m)), p)
                for p in itertools.permutations(range(m))
            )
            reverse = tuple(range(m - 1, -1, -1))
            broken += not (sums[0][1] == reverse and sums[1][0] > sums[0][0])
        checker.check(
            f'C control m = {m}: threshold not tied to the earlier level; reverse'
            f' diagonal not the unique minimum in {broken} of {built} chains',
            broken > 0,
        )


def ln_comb(a: int, b: int) -> arb:
    """Return ln C(a, b) as a ball."""
    return arb(a + 1).lgamma() - arb(b + 1).lgamma() - arb(a - b + 1).lgamma()


def part_d_counts(checker: Checker, top: int) -> None:
    """Check the profile count, the count of Theorem 3.1 and the total."""
    ln2 = arb(2).log()
    eps = fmpq(1, 400)
    bad = {'profile': 0, 'count': 0, 'source': 0, 'steps': 0}
    worst_profile = worst_count = arb(0)
    worst_source = arb(-1000)
    for m in range(2, top + 1):
        if m <= 120:
            exact = (24000 * m + 1) * 2 ** (m - 1) * comb(48002 * m - 1, m - 1)
            bound = (24000 * m + 1) * 2**m * comb(48003 * m, m)
            bad['profile'] += not (exact <= bound < 2 ** (30 * m))
            ln_bound = arb(bound).log()
        else:
            ln_bound = arb(24000 * m + 1).log() + m * ln2 + ln_comb(48003 * m, m)
            bad['profile'] += not (ln_bound < 30 * m * ln2)
        worst_profile = max(worst_profile, ln_bound / (m * ln2))
        # the count (3.10) at K = Q, R = m + 1, D = 1, eps = 1/400
        ln_count = (
            arb(10**9).log()
            + 2 * m * ln2
            + 14 * arb(m).log()
            + 3 * arb(400).log()
            + arb(1200 * (m + 1)).log().log()
            + (400 * arb(3 * (m + 1)).log()).log().log()
        )
        bad['count'] += not (ln_count < 50 * m * ln2)
        worst_count = max(worst_count, ln_count / (m * ln2))
        # the steps of the proof page: m^14 <= 2^(14(m-1)), each log factor < 2^(3m)
        bad['steps'] += not (
            m**14 <= 2 ** (14 * (m - 1))
            and arb(1200 * (m + 1)).log() < 2 ** (3 * m)
            and (400 * arb(3 * (m + 1)).log()).log() < 2 ** (3 * m)
        )
        # the source's comparison on p533 at these parameters
        lift = 1 + m / arb(eps)
        rr = arb(6 * (m + 1) ** 2)
        ln_source = (
            arb(10**6).log()
            + 2 * m * ln2
            + 10 * arb(m).log()
            + 3 * lift.log()
            + (3 * rr * lift).log().log()
            + (lift * (3 * rr).log()).log().log()
        )
        bad['source'] += not (ln_source <= ln_count)
        worst_source = max(worst_source, ln_source - ln_count)
    scope = f'm = 2..{top}'
    checker.check(
        f'D profiles at one place: exact count <= (24000m+1) 2^m C(48003m,m)'
        f' < 2^(30m), {scope}',
        bad['profile'] == 0,
        f'{bad["profile"]} failed',
    )
    checker.check(
        f'D count of Theorem 3.1 at R = m+1, eps = 1/400 below 2^(50m), {scope}',
        bad['count'] == 0,
        f'{bad["count"]} failed',
    )
    checker.check(
        f'D steps: m^14 <= 2^(14(m-1)), log factors < 2^(3m), {scope}',
        bad['steps'] == 0,
        f'{bad["steps"]} failed',
    )
    checker.check(
        'D 10^9 400^3 < 2^56 and 42 + 22m < 50m for m >= 2',
        10**9 * 400**3 < 2**56 and all(42 + 22 * m < 50 * m for m in range(2, 100)),
    )
    checker.check(
        f"D source's p533 comparison: Theorem 2.1 count with 6(m+1)^2 and"
        f' eps/(m+eps) <= the count (3.10), {scope}',
        bad['source'] == 0,
        f'{bad["source"]} failed',
    )
    print(
        f'  max log2(profile bound)/m = {float(worst_profile.mid()):.3f},'
        f' max log2(count)/m = {float(worst_count.mid()):.3f},'
        f' max ln(source count / count) = {float(worst_source.mid()):.2f}'
    )
    # the total g_k sum_(m=2)^(k+2) (m-1) 2^(140m) against 2^(160(k+2))
    worst = arb(0)
    ok = True
    for k in range(0, 301):
        total = g_of(k) * sum((m - 1) * 2 ** (140 * m) for m in range(2, k + 3))
        ok &= (
            total
            <= (k + 1) ** 2 * g_of(k) * 2 ** (140 * (k + 2))
            <= 2 ** (160 * (k + 2))
        )
        worst = max(worst, arb(total).log() / ln2 / (k + 2))
    ok_closed = all(
        (g_of(k) * (k + 2) ** 2).bit_length() <= 20 * (k + 2) for k in range(0, 100001)
    )
    checker.check(
        'D total: g_k sum (m-1) 2^(140m) <= g_k (k+1)^2 2^(140(k+2))'
        ' <= 2^(160(k+2)), exactly for k = 0..300',
        ok,
    )
    checker.check(
        'D g_k (k+2)^2 < 2^(20(k+2)) for k = 0..100000, and 2^(g_k) >= 32768(k+1)',
        ok_closed and all(2 ** g_of(k) >= 32768 * (k + 1) for k in range(0, 100001)),
    )
    print(f'  max over k <= 300 of log2(total)/(k+2) = {float(worst.mid()):.3f}')


def part_d_margins(checker: Checker) -> None:
    """Check the margins of sections 2, 5, 6, 8 and 11 at the listed depths."""
    alpha = arb(3).log() / arb(2).log()
    low = fmpq(ALPHA_LO.numerator, ALPHA_LO.denominator)
    high = fmpq(ALPHA_HI.numerator, ALPHA_HI.denominator)
    checker.check(
        'D 19/12 < alpha_lo < log2 3 < alpha_hi < 8/5, 3^12 > 2^19, 3^5 < 2^8',
        Fraction(19, 12) < ALPHA_LO
        and bool(alpha > low)
        and bool(alpha < high)
        and Fraction(8, 5) > ALPHA_HI
        and 3**12 > 2**19
        and 3**5 < 2**8,
    )
    depths = [*range(1024, 1101), 2000, 5000]
    bad = dict.fromkeys(
        [
            '(P2)',
            'Y',
            'G',
            'b0',
            '2U',
            '7M',
            'cofs',
            'cutoff',
            'realizer',
            'poly',
            'L',
            'disjoint',
        ],
        0,
    )
    for d in depths:
        e = d + 1
        big_m = 2 ** (d - 6)
        width = -(-2 * big_m // d)
        bad['L'] += not (
            2 * big_m <= d * width and d * width < 2 * big_m + d and width <= big_m
        )
        bad['disjoint'] += not (width + -(-4 * big_m // e) <= 2 * big_m)
        bad['poly'] += not (8 * (d + 2) ** 2 <= 2 ** (d - 19))
        bad['G'] += not (ALPHA_HI * (2 * d + 1) * width < 10 * big_m)
        bad['b0'] += not (ALPHA_HI * (2 * d + 1) < 5 * e)
        bad['2U'] += not (
            1 + ALPHA_HI * (2 * d + 1) * width + 5 * e + 6 * big_m + (d - 6) + 1
            < 17 * big_m
        )
        bad['7M'] += not (5 * e + 6 * big_m + (d - 6) + 1 < 7 * big_m)
        bad['realizer'] += not (
            ALPHA_LO * d * width + width * a_of(e)
            > 6 * big_m + (d - 6) + Fraction(big_m, 4)
        )
        for k in (0, 1, d // 2, d):
            lam = Fraction(big_m, 1024 * (k + 1))
            bad['(P2)'] += not (
                Fraction(-big_m, 4)
                + 3 * width
                + 10 * e
                + 1
                + (7 * e + 2) * (k + 1)
                + 3 * (k + 1) * lam
                < Fraction(-big_m, 5)
            )
            bad['Y'] += not (big_m >= 3 * width + 3 + (k + 1).bit_length())
            bad['cofs'] += not ((7 * e + 2) * (k + 1) + 3 * (k + 1) * lam < big_m)
            m = k + 2
            bad['cutoff'] += not (800 * m * m.bit_length() <= big_m)
    checker.check(
        'D margins at d = 1024..1100, 2000, 5000 (k = 0, 1, d/2, d): '
        + ', '.join(f'{name} {bad[name]}' for name in bad)
        + ' failures',
        sum(bad.values()) == 0,
    )
    big_m = 2**1018
    excess = (
        3 * (-(-2 * big_m // 1024))
        + 10 * 1025
        + 1
        + (7 * 1025 + 2) * 1025
        + Fraction(3 * big_m, 1024)
    )
    print(
        '  the margin of (P2) at d = 1024: -M/4 + (3L + 10e + 1 + (7e+2)(d+1) + 3M/1024)'
        f' <= -M/4 + {float(excess / big_m):.5f} M'
    )


def part_d_thresholds(checker: Checker) -> None:
    """Check the thresholds of sections 12 and 13."""
    top = 200000
    below = [t for t in range(10, top) if 160 * (t // 640 + 2) < t]
    checker.check(
        'D the count 2^(160(floor(t/640)+2)) is below the block size 2^t exactly'
        f' from t = 321 on (t = 10..{top - 1})',
        below[0] == 321 and below == list(range(321, top)),
    )
    checker.check(
        'D floor(t/640) >= 1 exactly from t = 640 on; 160(floor(t/640)+2) <= 320 + t/4',
        all((t // 640 >= 1) == (t >= 640) for t in range(0, 5000))
        and all(4 * 160 * (t // 640 + 2) <= 4 * 320 + t for t in range(0, top)),
    )
    checker.check(
        'D floor(x/640) = floor(t/640) for t <= x < t + 1: 640(floor(t/640)+1) >= t+1',
        all(640 * (t // 640 + 1) >= t + 1 for t in range(0, top)),
    )
    ok = True
    for c in (Fraction(1, 640), Fraction(1, 300), Fraction(1, 161)):
        for t in range(10, 20000):
            kk = (c * (t + 1)).numerator // (c * (t + 1)).denominator
            ok &= 160 * (kk + 2) <= 160 * (2 + c) + 160 * c * t and kk < t + 1 <= 2**t
    checker.check(
        'D block form: 160(floor(c(t+1))+2) <= 160(2+c) + 160ct, c = 1/640, 1/300,'
        ' 1/161, t = 10..19999',
        ok,
    )
    firsts = []
    for c in (Fraction(1, 640), Fraction(1, 300), Fraction(1, 161)):
        holds = [
            160 * ((c * (t + 1)).numerator // (c * (t + 1)).denominator + 2) < t
            for t in range(0, 200000)
        ]
        firsts.append((c, max(t for t in range(200000) if not holds[t]) + 1))
    print(
        '  least t0 with 2^(160(floor(c(t+1))+2)) < 2^t for all t0 <= t < 200000: '
        + ', '.join(f'c = {c}: t0 = {t0}' for c, t0 in firsts)
    )


def part_d_remarks(checker: Checker) -> None:
    """Check the numbers of the remark of section 14 and of the fallback of section 16."""
    ok_increase = ok_cutoff = True
    ratio_m = ratio_gain = None
    for d in [*range(1024, 1101), 2000, 5000]:
        e = d + 1
        big_m = 2 ** (d - 6)
        width = -(-2 * big_m // d)
        width_next = -(-2 * 2 * big_m // e)
        ok_increase &= width_next > width
        m = 4 * width + 1
        # the gain alpha dL + s(v) - log2 Z, bounded with s(v) <= L(a_e + 1), log2 Z >= 2M - 1
        gain = ALPHA_HI * d * width + width * (a_of(e) + 1) - (2 * big_m - 1)
        coarse = Fraction(8, 5)
        page = (4 * coarse - 2 + (2 * coarse - 2) / d) * big_m + coarse * (2 * d + 1)
        ok_cutoff &= gain < page < Fraction(441, 100) * big_m
        # m log2 m >= m floor(log2 m) > 7.89 M
        ok_cutoff &= m * (m.bit_length() - 1) > Fraction(789, 100) * big_m
        if d == 1024:
            ratio_m = float(Fraction(m * (m.bit_length() - 1), big_m))
            ratio_gain = float(gain / big_m)
    checker.check(
        'D remark: L(d+1) > L(d), so each dimension 4L+1 occurs at one depth,'
        ' d = 1024..1100, 2000, 5000',
        ok_increase,
    )
    checker.check(
        'D remark: gain < (4a - 2 + (2a - 2)/d) M + a(2d+1) < 4.41 M with a = 8/5,'
        ' and (4L+1) log2(4L+1) > 7.89 M, same depths',
        ok_cutoff,
    )
    print(
        f'  d = 1024: (4L+1) floor(log2(4L+1)) / M = {ratio_m:.4f},'
        f' gain bound / M = {ratio_gain:.4f}'
    )
    # the fallback with the 2002 count
    ln2 = arb(2).log()
    ok = True
    for k in range(0, 5001):
        x = k + 2
        ln_c2 = (
            3 * (x + 8) ** 2 * ln2
            + (x + 4) * arb(400).log()
            + arb(4 * (x + 1)).log().log()
            + arb(4 * (x + 1)).log().log().log()
        )
        ln_total = arb(g_of(k)).log() + 2 * arb(k + 1).log() + 90 * x * ln2 + ln_c2
        ok &= bool(ln_total < 3 * (k + 30) ** 2 * ln2)
    checker.check(
        'D fallback: g_k (k+1)^2 2^(90(k+2)) C_2(k+2) < 2^(3(k+30)^2), k = 0..5000', ok
    )
    checker.check(
        'D fallback: 1/100 - 3/1200 > 1/400, 800 (d+2) log2(d+2) <= M and'
        ' 17M + log2(d+2) < 20M at d = 1024..1100',
        Fraction(1, 100) - Fraction(3, 1200) > Fraction(1, 400)
        and all(
            800 * (d + 2) * (d + 2).bit_length() <= 2 ** (d - 6)
            and 17 * 2 ** (d - 6) + (d + 2).bit_length() < 20 * 2 ** (d - 6)
            for d in range(1024, 1101)
        ),
    )
    ok_c2 = True
    for m in range(2, 3000):
        ln_c2 = (
            3 * (m + 8) ** 2 * ln2
            + (m + 4) * arb(400).log()
            + arb(4 * (m + 1)).log().log()
            + arb(4 * (m + 1)).log().log().log()
        )
        ok_c2 &= bool(
            ln_c2 / ln2 <= 3 * (m + 8) ** 2 + arb(865) / 100 * (m + 4) + 2 * (m + 2)
        )
    checker.check(
        'D fallback: log2 C_2(m) <= 3(m+8)^2 + 8.65(m+4) + 2(m+2), m = 2..2999', ok_c2
    )
    sqrt3 = arb(3).sqrt()
    holds = [3 * (isqrt(t + 1) // 2 + 30) ** 2 < t for t in range(0, 10**6)]
    t0 = max(t for t in range(10**6) if not holds[t]) + 1
    print(
        f'  fallback: 1/sqrt 3 = {float((1 / sqrt3).mid()):.4f}; with c = 1/2 the bound'
        f' 2^(3(floor(c sqrt(t+1))+30)^2) is below 2^t for all t0 <= t < 10^6, t0 = {t0}'
    )


def part_e(checker: Checker) -> None:
    """Check the example of section 15."""
    ok = True
    seen = 0
    for width in (50, 64, 100, 257, 1000, 4096, 10007):
        k = 0
        while k * k * (k + 2) < 2 * width:
            g = width // (k + 2)
            ones = [i * g + i * i for i in range(1, k + 1)]
            u = [0] * width
            for p in ones:
                u[p] = 1
            v = [0] * width
            dist = min(
                sum(x != c for x in u) + sum(x != cc for x in v)
                for c in (0, 1)
                for cc in (0, 1)
            )
            gaps = [ones[i + 1] - ones[i] for i in range(k - 1)]
            ok &= g >= 1 and all(0 <= p < width for p in ones) and len(set(ones)) == k
            ok &= sum(u) == k and dist == k
            ok &= gaps == [g + 2 * i + 1 for i in range(1, k)] and len(
                set(gaps)
            ) == len(gaps)
            ok &= k * g + k * k < width
            seen += 1
            k += 1
    checker.check(
        f'E {seen} toy windows: positions i g + i^2 distinct and in range, gaps'
        ' g + 2i + 1 distinct, h(u, v) = k',
        ok,
    )
    ok = all(
        160 * (t // 640 + 2) < t
        and t // 640 >= 1
        and (2 * (t // 640) ** 2 * (t // 640 + 2)).bit_length() < t - 2
        for t in range(640, 200000)
    )
    ok &= all((640 * (big_k + 1)) // 640 == big_k + 1 for big_k in range(0, 1000))
    ok &= all(3 * d**4 <= 2 ** (d - 4) for d in range(64, 3000))
    checker.check(
        'E budgets: for t >= 640, k_t = floor(t/640) >= 1, 160(k_t+2) < t and'
        ' 2 k_t^2 (k_t+2) < 2^(t-2) <= L; depth 2^(640(K+1)) has k = K+1;'
        ' 3 d^4 <= 2^(d-4) for d = 64..2999',
        ok,
    )


def part_f(checker: Checker, rng: random.Random, trials: int) -> None:
    """Check words of the family followed by an integer for 36 hops."""
    hops = 36
    bad = 0
    shown = None
    for trial in range(trials):
        bits = [rng.randint(0, 1) for _ in range(hops)]
        depth = [(j + 1).bit_length() - 1 + 6 for j in range(hops + 1)]
        big_g, acc, s = 1, 0, 0
        for j in range(hops):
            f = depth[j]
            big_g, acc, s = (
                3**f * big_g,
                3**f * acc + (3**f - 2**f) * 2**s,
                s + a_of(f) + bits[j],
            )
        mod = 2 ** (s + depth[hops] + 1)
        n0 = ((2**s * (2 ** depth[hops] - 1) - acc) * pow(big_g, -1, mod)) % mod
        ok = n0 > 0 and n0 % 128 == 63
        starts = [n0]
        x = n0
        for j in range(hops):
            f = depth[j]
            ok &= val(x + 1, 2) == f
            for _ in range(f):
                ok &= x % 2 == 1
                x = (3 * x + 1) // 2
            gap = val(x, 2)
            eps = 2 - bits[j]
            ok &= gap == ((3**f).bit_length() - 1 - f) - eps and gap >= 1
            x >>= gap
            ok &= 2 ** (f + gap) * x == 3**f * starts[-1] + 3**f - 2**f
            ok &= f + gap == a_of(f) + bits[j]
            starts.append(x)
        ok &= val(x + 1, 2) == depth[hops]
        ok &= all(starts[j + 1] > 2 * starts[j] for j in range(hops))
        for n in (2, 3, 4):
            big_m = 2**n
            d, e = n + 6, n + 7
            jj = 2 * big_m - 1
            width = -(-2 * big_m // d)
            ok &= depth[jj - 1] == d and depth[jj] == e and depth[jj - width] == d
            ok &= depth[jj + width - 1] == e
            z, y, w = starts[jj], starts[jj - width], starts[jj + width]
            u, v = bits[jj - width : jj], bits[jj : jj + width]
            su, sv = steps(u, d), steps(v, e)
            ok &= 2 ** su[-1] * z == 3 ** (d * width) * y + toll(u, d)
            ok &= 2 ** sv[-1] * w == 3 ** (e * width) * z + toll(v, e)
            ok &= y % 3 != 0 and w % 2 == 1 and z >= 2 ** (2 * big_m - 1)
            ok &= val(2 ** su[-1] * z - toll(u, d), 3) == d * width
            ok &= val(3 ** (e * width) * z + toll(v, e), 2) == sv[-1]
            gam = Fraction(1)
            for j in range(jj):
                gam *= Fraction(3 ** depth[j], 2 ** (a_of(depth[j]) + bits[j]))
            eta = Fraction(z) / gam - n0
            ok &= 0 <= eta < 2
            # the unit vector of section 14: the identity P H^m = Z / (3^(dL) 2^(s(v)))
            old_units, new_units = [], []
            two, three = Fraction(2), Fraction(3)
            for i in range(width):
                old_units.append(three ** (d * (width - i)) * two ** (su[i] - su[-1]))
                old_units.append(
                    -(two ** (d + su[i] - su[-1])) * three ** (d * (width - 1 - i))
                )
                new_units.append(-(two ** sv[i]) / three ** (e * i))
                new_units.append(two ** (e + sv[i]) / three ** (e * (i + 1)))
            centre_old, centre_new = sum(old_units), sum(new_units)
            ok &= centre_old == Fraction(toll(u, d), 2 ** su[-1])
            ok &= centre_new == Fraction(-toll(v, e), 3 ** (e * width))
            vec = [Fraction(z), *old_units, *new_units]
            m = len(vec)
            ok &= m == 4 * width + 1
            ok &= all(
                abs(t) * Fraction(2) ** (-valf(t, 2)) * Fraction(3) ** (-valf(t, 3))
                == 1
                for t in vec[1:]
            )
            n_inf = max(abs(t) for t in vec)
            n_2 = Fraction(2) ** (-min(valf(t, 2) for t in vec))
            n_3 = Fraction(3) ** (-min(valf(t, 3) for t in vec))
            numer = (
                Fraction(z)
                * Fraction(3) ** (-valf(z - centre_old, 3))
                * Fraction(2) ** (-valf(z - centre_new, 2))
            )
            normalized = numer / (n_inf * n_2 * n_3) ** m
            height = n_inf * n_2 * n_3
            ok &= normalized * height**m == Fraction(z, 3 ** (d * width) * 2 ** sv[-1])
            if trial == 0 and n == 4:
                shown = (n0.bit_length(), width, m)
        bad += not ok
    checker.check(
        f'F {trials} words followed by an integer for 36 hops: hop law from T,'
        ' boundary identities at d = 8, 9, 10, exact valuations, 0 <= eta < 2,'
        ' exact unit-vector identity',
        bad == 0,
        f'{bad} failed',
    )
    if shown:
        print(
            f'  first trial: a {shown[0]}-bit integer; at d = 10, L = {shown[1]},'
            f' m = 4L+1 = {shown[2]}'
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    quick = args.quick
    print('A. rows with fitted partial matches')
    part_a_facts(checker, rng)
    part_a_rows(
        checker,
        rng,
        QUICK_ROWS if quick else FULL_ROWS,
        QUICK_BIG_ROWS if quick else FULL_BIG_ROWS,
    )
    print('B. the grouping at the true scale of exponents')
    part_b(checker, rng, QUICK_SCALE if quick else FULL_SCALE)
    print('C. determinants on chains of scaled-down levels')
    part_c(
        checker,
        rng,
        QUICK_CHAINS if quick else FULL_CHAINS,
        QUICK_CONTROL if quick else FULL_CONTROL,
    )
    print('D. constants')
    part_d_counts(checker, QUICK_M if quick else FULL_M)
    part_d_margins(checker)
    part_d_thresholds(checker)
    part_d_remarks(checker)
    print('E. the example')
    part_e(checker)
    print('F. words followed by an integer for 36 hops')
    part_f(checker, rng, 2 if quick else 5)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
