"""Free cancellation conditions and reduce the evaluated form lattice.

The output reports its exact index and compares its positive candidate to the
generic binary congruence lattice. No asymptotic short-vector claim is made.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import gcd, lcm

from codes.util.positive import positive_pair, seed_residue

from .common import require
from .coupled_forms import Q, ev, q, split, v


def valuation(n, p=2):
    require(n, 'form_lattice: n')
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def egcd(a, b):
    r, s, t, rr, ss, tt = (a, 1, 0, b, 0, 1)
    while rr:
        d = r // rr
        r, rr = (rr, r - d * rr)
        s, ss = (ss, s - d * ss)
        t, tt = (tt, t - d * tt)
    require(s * a + t * b == r and r > 0, 'form_lattice: s * a + t * b == r and r > 0')
    return (r, s, t)


def lattice(vectors):
    a, b = vectors[0]
    if a < 0:
        a, b = (-a, -b)
    d = 0
    for ai, bi in vectors[1:]:
        if ai < 0:
            ai, bi = (-ai, -bi)
        g, s, t = egcd(a, ai)
        z = (a * bi - ai * b) // g
        b = s * b + t * bi
        a = g
        d = gcd(d, abs(z))
        if d:
            b %= d
    det = 0
    for ai, bi in vectors:
        require(
            ai % a == 0 and (bi - ai // a * b) % d == 0,
            'form_lattice: ai % a == 0 and (bi - ai // a * b) % d == 0',
        )
        for aj, bj in vectors:
            det = gcd(det, abs(ai * bj - aj * bi))
    require(a * d == det and d > 0, 'form_lattice: a * d == det and d > 0')
    return (a, b, d)


def weighted_positive(residue, modulus, weight):
    candidates = [(1, residue), (modulus, 0)]
    p0, p1, a0, a1 = (0, 1, 1, 0)
    num, den = (residue, modulus)
    while den:
        quotient, remainder = divmod(num, den)
        b0, b1 = (a0 * residue - p0 * modulus, a1 * residue - p1 * modulus)
        indices = {1, quotient}
        for numerator, denominator in [(b0 - weight * a0, weight * a1 - b1), (-b0, b1)]:
            if denominator:
                k = numerator // denominator
                indices.update((k - 1, k, k + 1))
        for k in indices:
            if 1 <= k <= quotient:
                a, b = (a0 + k * a1, b0 + k * b1)
                if a > 0 and b >= 0:
                    candidates.append((a, b))
        p0, p1 = (p1, p0 + quotient * p1)
        a0, a1 = (a1, a0 + quotient * a1)
        num, den = (den, remainder)
    a, b = min(candidates, key=lambda pair: max(weight * pair[0], pair[1]))
    return (weight * a, b)


def prime_saturation(a, b, d, p):
    original = a * d
    steps = 0
    while a * d % p == 0:
        if d % p == 0:
            d //= p
            b %= d
        else:
            require(a % p == 0, 'form_lattice: a % p == 0')
            k = -b * pow(d, -1, p) % p
            b = (b + k * d) // p
            a //= p
            b %= d
        steps += 1
    require(
        original == a * d * p**steps, 'form_lattice: original == a * d * p ** steps'
    )
    return (a, b, d, steps)


def basis(n, m, extra=2):
    root = [F(1)]
    count = 2 * n - extra
    require(count >= 0 and m >= n, 'form_lattice: count >= 0 and m >= n')
    for t in range(m + 1, m + count + 1):
        r = q ** (2 * t)
        pp = [F(0)] * (len(root) + 1)
        for j, c in enumerate(root):
            pp[j] -= r * c
            pp[j + 1] += c
        root = pp
    raw = []
    f = [Q ** (t * (t - 1) // 2) for t in range(m + count + 2)]
    g = [ft * q ** (2 * t) for t, ft in enumerate(f)]
    for shift in range(extra + 2):
        poly = [F(0)] * shift + root + [F(0)] * (extra + 1 - shift)
        p1, p2 = split(poly, n)
        p0 = [
            -sum(
                (p1[j] * f[t - j] + p2[j] * g[t - j] for j in range(min(n, t) + 1)),
                F(0),
            )
            for t in range(m + 1)
        ]
        a, b = (ev(p1), -ev(p0))
        defect = ev(p2) - v * a
        raw.append((a, b, defect))
    a0, b0, d0 = raw[0]
    require(d0, 'form_lattice: d0')
    pairs = []
    summaries = []
    for a, b, d in raw[1:]:
        aa, bb = (d0 * a - d * a0, d0 * b - d * b0)
        den = lcm(aa.denominator, bb.denominator)
        ai, bi = (int(den * aa), int(den * bb))
        gg = gcd(ai, bi)
        ai, bi = (ai // gg, bi // gg)
        if ai < 0:
            ai, bi = (-ai, -bi)
        bits = (abs(ai) + abs(bi)).bit_length()
        precision = 2 * bits + 256
        rem = (ai * seed_residue(precision) - bi) % 2**precision
        require(rem, 'form_lattice: rem')
        val = valuation(rem)
        pairs.append((ai, bi))
        summaries.append(
            {
                'height': bits,
                'v2_remainder': val,
                'margin': val - bits,
                'positive': ai > 0 and bi >= 0,
            }
        )
    a, b, d = lattice(pairs)
    V = min(row['v2_remainder'] for row in summaries)
    require(valuation(a * d) >= V, 'form_lattice: valuation(a * d) >= V')
    A, B = weighted_positive(b, d, a)
    require(
        A > 0 and B >= 0 and (A % a == 0) and ((A // a * b - B) % d == 0),
        'form_lattice: A > 0 and B >= 0 and (A % a == 0) and ((A // a * b - B) % d == 0)',
    )
    require(
        (A * seed_residue(V) - B) % 2**V == 0,
        'form_lattice: (A * seed_residue(V) - B) % 2 ** V == 0',
    )
    ag, bg = positive_pair(seed_residue(V), 2**V)
    index = a * d
    oddindex = index // 2 ** valuation(index)
    require(
        valuation(index) == V and a % 2 == 1,
        'form_lattice: valuation(index) == V and a % 2 == 1',
    )
    require(
        b * pow(a, -1, 2**V) % 2**V == seed_residue(V),
        'form_lattice: b * pow(a, -1, 2 ** V) % 2 ** V == seed_residue(V)',
    )
    a3, b3, d3, steps = prime_saturation(a, b, d, 3)
    A3, B3 = weighted_positive(b3, d3, a3)
    require(
        (A3 * seed_residue(V) - B3) % 2**V == 0,
        'form_lattice: (A3 * seed_residue(V) - B3) % 2 ** V == 0',
    )
    return {
        'n': n,
        'm': m,
        'extra': extra,
        'basis': summaries,
        'binary_precision': V,
        'index_v2': valuation(index),
        'a_gcd_bits': a.bit_length(),
        'index_v3': valuation(index, 3),
        'index_odd_bits': oddindex.bit_length(),
        'full_binary_lattice': index == 2**V,
        'integral_span_height': (A + B).bit_length(),
        'integral_span_margin': V - (A + B).bit_length(),
        'ternary_saturation_steps': steps,
        'ternary_saturated_margin': V - (A3 + B3).bit_length(),
        'odd_saturation_is_full_binary_lattice': True,
        'generic_margin': V - (ag + bg).bit_length(),
        'same_generic_pair': (ag, bg) == (A, B),
        'A': str(A),
        'B': str(B),
        'index_odd': str(oddindex),
    }


def run_suite():
    sys.set_int_max_str_digits(0)
    rows = []
    for extra in (1, 2, 3):
        for n in (4, 8, 12, 16):
            row = basis(n, n, extra)
            rows.append(row)
    controls = []
    for V in (64, 128, 512, 2048):
        m = 2**V
        a = 3 * m % 7
        b = (m - 5 * a) // 7
        require(
            a > 0 and b >= 5 and (5 * a + 7 * b == m),
            'form_lattice: a > 0 and b >= 5 and (5 * a + 7 * b == m)',
        )
        pairs = [(a, b), (a + 7, b - 5)]
        require(
            pairs[0][0] * pairs[1][1] - pairs[1][0] * pairs[0][1] == -m,
            'form_lattice: pairs[0][0] * pairs[1][1] - pairs[1][0] * pairs[0][1] == -m',
        )
        aa, bb, d = lattice(pairs)
        require(
            aa == 1 and d == m and (bb == -5 * pow(7, -1, m) % m),
            'form_lattice: aa == 1 and d == m and (bb == -5 * pow(7, -1, m) % m)',
        )
        A, B = positive_pair(bb, m)
        require(
            m <= 5 * A + 7 * B and m <= 7 * (A + B),
            'form_lattice: 5 * A + 7 * B >= m and 7 * (A + B) >= m',
        )
        controls.append(
            {
                'V': V,
                'positive_basis': pairs,
                'index_v2': V,
                'index_odd': 1,
                'positive_margin': V - (A + B).bit_length(),
            }
        )
    return {'forms': rows, 'negative_control': controls}
