"""Exact projective local products and source-span controls.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path

from util.return_data import data, normalize
from util.return_pairs import report

OWNER = Path(__file__).resolve().parents[1]
sys.set_int_max_str_digits(0)


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def val(n, p):
    need(n != 0, 'valuation at a nonzero integer')
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def free(n, p):
    n = abs(n)
    need(n > 0, 'nonzero coefficient')
    for prime in (2, p):
        while n % prime == 0:
            n //= prime
    return n


def padic(x, p):
    x = F(x)
    need(x != 0, 'nonzero local factor')
    e = val(x.numerator, p) - val(x.denominator, p)
    return F(p) ** (-e)


def logq(x):
    x = F(x)
    need(x > 0, 'positive logarithm')
    return log2(x.numerator) - log2(x.denominator)


def primitive(xs):
    xs = list(map(F, xs))
    den = lcm(*(x.denominator for x in xs))
    ints = [int(x * den) for x in xs]
    common = gcd(*ints)
    need(common > 0, 'nonzero projective point')
    ints = [x // common for x in ints]
    need(gcd(*ints) == 1, 'complete common content')
    return ints, max(map(abs, ints))


def form_product(xs, cs, p):
    """Exact normalized S-product with sup norm; infinity replaces coordinate j."""
    xs = list(map(F, xs))
    total = sum((c * x for c, x in zip(cs, xs)), F(0))
    need(total != 0 and all(xs), 'nonzero form and coordinates')
    j = next(i for i, c in enumerate(cs) if c)
    q = len(xs)
    prod = abs(total)
    for i, x in enumerate(xs):
        if i != j:
            prod *= abs(x)
    prod /= max(map(abs, xs)) ** q
    for place in (2, p):
        norm = max(padic(x, place) for x in xs)
        for x in xs:
            prod *= padic(x, place) / norm
    prim, height = primitive(xs)
    exterior = 1
    for x in prim:
        exterior *= free(x, p)
    # Primitive integer coordinates retain ALL common factors, including a
    # non-smooth target denominator.  This formula applies to any rationals.
    raw = abs(total) * exterior / abs(xs[j])
    need(
        prod * height**q == raw,
        'all S-forms, full projective content, and exterior product',
    )
    return dict(
        total=str(total),
        primitive=list(map(str, prim)),
        height=str(height),
        exterior=str(exterior),
        normalized_product_bits=[
            prod.numerator.bit_length(),
            prod.denominator.bit_length(),
        ],
        j=j,
    )


def banks():
    records = json.loads((OWNER / 'assets/refined_banks.json').read_text())
    out = []
    for ix, rec in enumerate(records):
        if not rec['unit_lift']:
            continue
        p = 5 if rec['map'] == 'quinary' else 3
        m, starts = rec['m'], rec['starts']
        T = max(starts) + m
        D = data(rec['map'], int(rec['seed']), T + 1)
        L = normalize(D)
        z0 = D['vals'][0]
        active = [
            (t, h, g)
            for t, h, g in zip(starts, rec['refinements'], rec['unit_lift'])
            if g
        ]
        b, n = min(t for t, _, _ in active), max(t for t, _, _ in active)
        hmin, hmax = min(h for _, h, _ in active), max(h for _, h, _ in active)
        omega = rec['profile'][m]
        vs = [F(g * p ** (L['O'][t] + h + omega), 2 ** (t + m)) for t, h, g in active]
        source = sum(vs, F(0))
        need(source != 0, 'source survives')
        A = source * 2**T
        need(A.denominator == 1, 'integral whole source')
        A = int(A)
        B = 2**T - z0 * A
        error = abs(F(B, 2**T))
        need(error > 0, 'nonzero original constant')
        # Reconstruct every value and BOTH original coefficients from residues.
        for s in range(m + 1):
            aa = bb = value = 0
            for t, h, g in active:
                j = t + s
                level = L['a'][j] - h
                need(level >= 0, 'available refined level')
                div = p**level
                r = D['vals'][j] % div
                need(
                    D['P'][j] % div == 0 and (D['E'][j] - 2**j * r) % div == 0,
                    'exact original residue divisions',
                )
                aa += g * (D['P'][j] // div) * 2 ** (max(starts) + s - j)
                bb += g * ((D['E'][j] - 2**j * r) // div) * 2 ** (max(starts) + s - j)
                value += g * (D['vals'][j] // div)
            need(value == int(s == m), 'same-index first unit value')
            need(
                aa * z0 + bb == 2 ** (max(starts) + s) * value,
                'full original evaluation',
            )
            if s == m:
                need((aa, bb) == (A, B), 'same full source and full constant')
        source_forms = form_product(vs, [1] * len(vs), p)
        critical_forms = form_product([F(1)] + vs, [1] + [-z0] * len(vs), p)
        G = int(source_forms['exterior'])
        G_expected = 1
        for _, _, gamma in active:
            G_expected *= free(gamma, p)
        need(
            G == G_expected == int(critical_forms['exterior']),
            'aggregate exterior cost is exactly the coefficient product',
        )
        ints = [
            g * p ** (L['O'][t] - L['O'][b] + h - hmin) * 2 ** (n - t)
            for t, h, g in active
        ]
        need(
            all(F(y, x) == F(ints[0], vs[0]) for y, x in zip(ints, vs)),
            'span-only source tuple is a common scaling',
        )
        charged_h = int(source_forms['height'])
        Gamma = max(abs(g) for _, _, g in active)
        span_bound = p * Gamma * p ** (hmax - hmin) * 2 ** (n - b)
        need(
            charged_h <= span_bound,
            'full projective height bounded by span, spread, coefficient norm',
        )
        # Some finite calibration points can be exceptional; never infer a theorem constant.
        margin = -logq(error) - log2(G)
        out.append(
            dict(
                asset_index=ix,
                map=rec['map'],
                m=m,
                a0=rec['a0'],
                support=len(vs),
                span=n - b,
                refinement_min=hmin,
                refinement_max=hmax,
                coefficient_bits=log2(Gamma),
                exterior_bits=log2(G),
                error_bits=-logq(error),
                aggregate_critical_margin_bits=margin,
                aggregate_critical_rate=margin / log2(int(critical_forms['height'])),
                source_height_bits=log2(charged_h),
                source_span_bound_bits=log2(span_bound),
                refinement_price_bits=hmin * log2(p) - log2(G),
                source_forms=source_forms,
                critical_forms=critical_forms,
                full_image=report(A, B, 1, z0, T),
            )
        )
    return out


def calibration_pairs():
    out = []
    # Convergents of log_3(2), checked only as exact finite inputs here.
    for e, q in ((5, 8), (12, 19), (41, 65), (53, 84), (306, 485), (665, 1054)):
        difference = abs(F(3**e, 2**q) - 1)
        h = 0
        while 3 ** (h + 1) * difference <= 1:
            h += 1
        vs = [F(3**h), -F(3 ** (h + e), 2**q)]
        source = abs(sum(vs))
        need(
            F(1, 3) < source <= 1 and h > 0, 'bounded nonzero growing-refinement source'
        )
        forms = form_product(vs, [1, 1], 3)
        need(
            int(forms['height']) == max(3**e, 2**q),
            'absolute source scale cancels exactly',
        )
        out.append(
            dict(
                e=e,
                span=q,
                refinement=h,
                source=str(source),
                refinement_over_span=F(h, q).__str__(),
                forms=forms,
                scope='exact rational source pair; no original orbit or unit-target assertion',
            )
        )
    # Removing the nonzero source hypothesis makes the span conclusion false.
    zero = []
    for h in (8, 16, 32):
        vs = [F(3**h), F(3 ** (h + 1), 2)]
        need(3 * vs[0] - 2 * vs[1] == 0, 'exact short-span source-zero escape')
        zero.append(dict(h=h, span=1, coefficients=[3, -2], source='0'))
    # Distinct rational points, unbounded refinements, and a bounded source can
    # coexist at linear span when the coefficient cost is retained.
    changed = []
    for h in (8, 16, 32):
        q = (3**h).bit_length()
        e = 0
        while 3 ** (e + 1) <= 2**q:
            e += 1
        a, b = 2**q, 3**e
        g2 = pow(b, -1, a)
        g1 = (1 - g2 * b) // a
        vs = [F(g1 * 3**h), F(g2 * 3 ** (h + e), 2**q)]
        source = sum(vs)
        need(
            source == F(3**h, 2**q) and F(1, 2) <= source < 1,
            'two-term Bezout source and linear span',
        )
        forms = form_product(vs, [1, 1], 3)
        changed.append(
            dict(
                h=h,
                span=q,
                coefficients=[str(g1), str(g2)],
                source=str(source),
                exterior_bits=log2(int(forms['exterior'])),
                coefficient_bits=log2(max(abs(g1), abs(g2))),
                forms=forms,
                scope='changing coefficients, no original unit-target assertion',
            )
        )
    perfect = []
    for m in (4, 8, 16):
        z0, T = 28, m * m
        gamma = 2**T
        unit = F(3**m, 2**T)
        target = z0 * 3**m
        A, B = 2**T * 3**m, 0
        need(
            1 - z0 * gamma * unit / target == 0,
            'free target permits exact critical error zero',
        )
        image = report(A, B, target, z0, T)
        need(
            image['primitive'] == ['1', '0'] and image['precision'] == 2,
            'all apparent precision is removed with complete content',
        )
        need(image['primitive_odd'] == '7', 'odd original evaluation cofactor persists')
        prim, height = primitive([F(1), gamma * unit / target])
        need(
            prim == [28, 1] and height == 28,
            'target denominators included before primitive reduction',
        )
        perfect.append(
            dict(
                m=m,
                T=T,
                gamma=str(gamma),
                target=str(target),
                error='0',
                expanded_primitive=prim,
                full_image=image,
                scope='ordinary-prefix pair on fixed z0=28; no legal bank claim',
            )
        )
    return dict(
        smooth_pairs=out,
        zero_sources=zero,
        bezout_pairs=changed,
        perfect_free_target=perfect,
    )


def projective_controls():
    from itertools import combinations

    samples = [[F(5), F(10), F(15)], [F(14), F(21), F(35)], [F(1), F(7, 10), F(21, 25)]]
    out = []
    for xs in samples:
        forms = form_product(xs, [1, -1, 1], 3)
        scaled = form_product([F(7, 11) * x for x in xs], [1, -1, 1], 3)
        need(
            forms['primitive'] == scaled['primitive']
            and forms['exterior'] == scaled['exterior'],
            'arbitrary common rational scaling preserves projective exterior charge',
        )
        C = int(forms['exterior'])
        H = int(forms['height'])
        for size in (1, 2):
            for pick in combinations(xs, size):
                ys, hh = primitive(pick)
                cc = 1
                for y in ys:
                    cc *= free(y, 3)
                need(
                    hh <= H and cc <= C,
                    'projection reduces both height and exterior charge',
                )
        out.append(dict(tuple=list(map(str, xs)), forms=forms))
    degenerate = []
    for h in (4, 8, 16):
        xs = [F(3**h), -F(3**h), F(1)]
        forms = form_product(xs, [1, 1, 1], 3)
        need(
            sum(xs) == 1 and min(map(abs, xs)) == 1 and max(map(abs, xs)) == 3**h,
            'exact canceled large summands refute replacing the minimum by a maximum',
        )
        need(forms['exterior'] == '1', 'the exception does not pay exterior primes')
        degenerate.append(dict(h=h, forms=forms))
    return dict(scaling_and_projection=out, max_term_counterexample=degenerate)
