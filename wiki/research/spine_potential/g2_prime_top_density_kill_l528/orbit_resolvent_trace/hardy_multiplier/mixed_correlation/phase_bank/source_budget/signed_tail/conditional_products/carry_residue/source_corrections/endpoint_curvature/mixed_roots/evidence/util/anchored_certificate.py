"""Author certificates for anchored logarithms at lambda=1.

For each real positive trigonometric polynomial G>=1, choose integer D_j
with D_j^2 >= 4 sum_k |G_k| k_j^2.  At imaginary displacement 1/D_j,
Re G >= 3/4, since cosh(v)-1 <= v^2 for |v|<=1.  The principal logarithm
is analytic there and bounded by B=bit_length(sum |G_k|)+3.  The tensor
trapezoid error is at most 2 B sum_j 1/(exp(L_j/D_j)-1).

Phase tables use rational enclosures and logarithms use a finite series.
The arithmetic allowance 1e-7 covers each individual integral below for
N<=8 and grid sides <=8192. Linear combinations add these allowances.
Each component of a row of at most 16 signed unit terms has error <1e-12;
forming at most nine squared norms gives density error <1e-9. The density
is >=1, the 24-term log series error is <1e-19, and its evaluation plus
the at most 26 pairwise summation levels contributes <1e-10. These bounds
are conservative under ordinary binary64 round-to-nearest arithmetic.
No uncertified exploratory grid value is used in a sign assertion.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt

import numpy as np
from phase_certificate import helper, log_positive
from source_transport import add, history, root, scale, square

ROOTS = {}


def pairwise(z):
    z = np.asarray(z).reshape(-1)
    while z.size > 1:
        if z.size % 2:
            raise AssertionError('Pairwise reduction requires powers of two')
        z = z[::2] + z[1::2]
    return float(z[0])


def polynomial(ys, m, kind):
    P = dict.fromkeys(enumerate(ys), 1)
    D = {(t, 0): 1 for t in range(len(ys))}
    if kind == 'H':
        p = root(square(add(P, scale(D, -1))), m)
    else:
        p = root(square(P), m)
        if kind == 'W':
            p = add(p, square(D))
    return add({(i, j // m): v for (i, j), v in p.items()}, {(0, 0): 1})


def spec(ys, m, kind):
    p = polynomial(ys, m, kind)
    l1 = sum(abs(v) for v in p.values())
    B = l1.bit_length() + 3
    Ds = []
    for axis in [0, 1]:
        S = sum(abs(v) * k[axis] ** 2 for k, v in p.items())
        D = max(1, isqrt(4 * S) + 1)
        if max(abs(k[axis]) for k in p) > D or D * D < 4 * S:
            raise AssertionError('Invalid zero-free strip')
        Ds.append(D)
    sizes = [1 << max(2, (14 * D - 1).bit_length()) for D in Ds]
    error = (
        2
        * B
        * sum(
            (1 / (helper.exp_lower(Q(L, D), 80) - 1) for L, D in zip(sizes, Ds)), Q(0)
        )
    )
    error += Q(1, 10**7)
    if max(sizes) > 8192 or len(ys) > 8:
        raise AssertionError('Outside the stated arithmetic/error scope')
    return dict(Ds=Ds, sizes=sizes, B=B, l1=l1, error=error)


def integral(ys, m, kind):
    cfg = spec(ys, m, kind)
    ns, nu = cfg['sizes']
    L = max(ns, nu)
    if L not in ROOTS:
        ROOTS[L] = helper.roots(L)
    rr, ii, rooterr = ROOTS[L]
    if rooterr > Q(1, 2**52):
        raise AssertionError('Root component enclosure too large')
    groups = defaultdict(list)
    for t, y in enumerate(ys):
        groups[y % m].append((t, y // m))
    partial = []
    ui = np.arange(nu, dtype=np.int64)[None, :]
    for start in range(0, ns, 16):
        si = np.arange(start, start + 16, dtype=np.int64)[:, None]
        D = np.zeros((16, 1), dtype=complex)
        for t in range(len(ys)):
            idx = (L // ns * t * si) % L
            D += rr[idx] + 1j * ii[idx]
        G = np.ones((16, nu))
        zero_present = False
        for r, items in groups.items():
            base = 0 if r == 0 else min(z for _, z in items)
            P = np.zeros((16, nu), dtype=complex)
            for t, z in items:
                idx = (L // ns * t * si + L // nu * (z - base) * ui) % L
                P += rr[idx] + 1j * ii[idx]
            if r == 0:
                zero_present = True
                if kind == 'H':
                    P -= D
            G += P.real * P.real + P.imag * P.imag
        if kind == 'W' or (kind == 'H' and not zero_present):
            G += D.real * D.real + D.imag * D.imag
        if G.min() < 1 - 1e-10:
            raise AssertionError('The positive density was lost')
        partial.append(pairwise(log_positive(G)))
    value = pairwise(partial) / (ns * nu)
    error = cfg.pop('error')
    return dict(
        mean=value,
        error=str(error),
        error_decimal=float(error),
        lower=str(Q(value) - error),
        upper=str(Q(value) + error),
        m=m,
        kind=kind,
        **cfg,
    )


def combine(name, terms, threshold, direction):
    mean = Q(0)
    err = Q(0)
    rows = []
    for coefficient, ys, m, kind in terms:
        result = integral(ys, m, kind)
        mean += coefficient * Q(result['mean'])
        err += abs(coefficient) * Q(result['error'])
        rows.append(dict(coefficient=coefficient, ys=ys, **result))
    lo, hi = mean - err, mean + err
    if direction == 'greater' and not lo > threshold:
        raise AssertionError((name, 'uncertified lower sign', float(lo)))
    if direction == 'less' and not hi < threshold:
        raise AssertionError((name, 'uncertified upper sign', float(hi)))
    return dict(
        name=name,
        mean=float(mean),
        error=float(err),
        lower=float(lo),
        upper=float(hi),
        threshold=str(threshold),
        direction=direction,
        terms=rows,
        standing='Author certificate under ordinary binary64 rounding',
    )


def collect():
    actual = [x + 1 for x in history(10, 5)[:-1]]
    wrong = [3, 5, 2, 7, 9]
    tests = [
        (
            'actual10_anchor',
            [(1, actual, 2, 'H'), (-1, actual, 2, 'W')],
            -Q(1, 100),
            'less',
        ),
        ('wrong_anchor', [(1, wrong, 2, 'H'), (-1, wrong, 2, 'W')], -Q(1, 50), 'less'),
    ]
    source3 = [4, 6]
    terms = []
    for factor, kind in [(1, 'H'), (-1, 'U')]:
        terms += [
            (factor * c, source3, m, kind)
            for c, m in [(1, 2), (1, 12), (-1, 4), (-1, 6)]
        ]
    tests.append(('anchor_reduces_actual_cell_credit', terms, Q(3, 40), 'greater'))
    ys4 = [x + 1 for x in history(27, 4)[:-1]]
    ys6 = [x + 1 for x in history(27, 6)[:-1]]
    from orbit_data import full_pd, orbit

    complete3, (k3, _) = orbit(3)
    if complete3[:2] != [3, 5] or not full_pd(complete3, k3, 2):
        raise AssertionError('The transient source-3 cut must be full pd')
    complete, (k, _) = orbit(27)
    if not full_pd(complete, k, 4) or not full_pd(complete, k, 6):
        raise AssertionError('Both ends must be full pd on the completed source')
    if (complete[4] + 1) % 32 == 0 or (complete[5] + 1) % 32 == 0:
        raise AssertionError('The pd empty cone must really be empty')
    # At all four levels for both cuts the positive rows are distinct;
    # only m=32 has a zero row, and that same old row is t=3,y=32.
    for ys in [ys4, ys6]:
        for m in [32, 64, 96, 192]:
            if len({y % m for y in ys}) != len(ys):
                raise AssertionError('Not an isolated resolved cell')
        if [(t, y) for t, y in enumerate(ys) if y % 32 == 0] != [(3, 32)]:
            raise AssertionError('The window inserted an anchor row')
        if any(y % m == 0 for y in ys for m in [64, 96, 192]):
            raise AssertionError('The other three factors must be unanchored')
    tests.append(
        (
            'old_row_loses_credit_over_pd_window',
            [
                (1, ys6, 32, 'H'),
                (-1, ys6, 32, 'W'),
                (-1, ys4, 32, 'H'),
                (1, ys4, 32, 'W'),
            ],
            Q(1, 200),
            'greater',
        )
    )
    out = []
    for name, terms, threshold, direction in tests:
        row = combine(name, terms, threshold, direction)
        out.append(row)
    # A useful-scale positive remainder after the isolated-phase curvature
    # is retained. For source 10,m=2 the zero row is a single monomial.
    # Convexity gives integral z >= integral_s |D_5|^2/(6+|D_5|^2)^2.
    # For q=|D_5|^2, |q'|<=40, |q''|<=100, and the last integrand has
    # second derivative bounded by 100/36+4*1600/216 <33.
    L = 1024
    if L not in ROOTS:
        ROOTS[L] = helper.roots(L)
    rr, ii, _ = ROOTS[L]
    index = np.arange(L, dtype=np.int64)
    D = sum(rr[t * index % L] + 1j * ii[t * index % L] for t in range(5))
    q = D.real * D.real + D.imag * D.imag
    val = Q(pairwise(q / (6 + q) ** 2) / L)
    # Composite trapezoid error <= (2pi/L)^2*33/12, with pi^2<10.
    err = Q(110, L * L) + Q(1, 10**7)
    blo = sum(Q(t['coefficient']) * Q(t['mean']) for t in out[0]['terms'])
    berr = sum(abs(t['coefficient']) * Q(t['error']) for t in out[0]['terms'])
    remainder_lower = blo - berr + val - err
    if not remainder_lower > Q(1, 350):
        raise AssertionError('Positive nonlinear memory remainder not certified')
    row = dict(
        name='actual10_positive_phase_remainder',
        curvature_lower=float(val - err),
        remainder_lower=float(remainder_lower),
        certified_lower='1/350',
        one_dimensional_grid=L,
        trapezoid_error_upper=str(err),
        standing='Author certificate under ordinary binary64 rounding',
    )
    out.append(row)
    return out
