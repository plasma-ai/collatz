"""Exact target, control and polynomial checks."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

import sympy as s

from .arithmetic import (
    E,
    carry,
    compositions,
    is_arc,
    is_subseq,
    minval,
    primitive,
    reduce_mod,
    rho_coeffs,
    rots,
    transport_ring,
    vals,
)
from .common import need


def orbit(x, m, b, n):
    out = []
    w = []
    y = x
    for _ in range(n):
        out.append(y)
        z = m * y + b
        need(z != 0, 'zero row')
        a = 0
        while z % 2 == 0:
            z //= 2
            a += 1
        w.append(a)
        y = z
    return tuple(out), tuple(w), y


def cell():
    results = []
    for e, t in [
        ((2, 2, 2, 1, 2, 1, 2, 2, 1), 3),
        ((3, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 3, 1, 1, 2, 2, 1, 2), 6),
    ]:
        K, A = len(e), sum(e)
        a = A * t // K
        X = s.Symbol('X')
        rr = s.Poly.from_list(list(reversed(rho_coeffs(e))), X)
        need(s.gcd(rr, s.Poly(X**K - 2**A, X)).degree() == 0, 'unique full transport')
        source_D = (1 << A) - 3**K
        need(
            source_D // gcd(source_D, carry(e)) == ({9: 2617, 18: 137264267}[K]),
            'source denominator',
        )
        counts = dict(targets=0, full=0, at_five=0, literal=0, first_order=0)
        admitted = []
        signs = set()
        for V in compositions(t, a):
            if not primitive(V):
                continue
            c, T, u = transport_ring(e, V)
            need(c is not None, 'missing transport')
            for i in range(K):
                need(
                    sum(c[j] * (1 << E(e, j, i)) for j in range(K)) == 1 << E(V, 0, i),
                    'mass row',
                )
            ss = []
            for j in range(t):
                sg = {(z > 0) - (z < 0) for z in c[j::t]}
                need(len(sg) == 1, 'signed orbit')
                ss.append(sg.pop())
            signs.add(tuple(ss))
            denodd = all(v.denominator & (v.denominator - 1) == 0 for v in c)
            at5 = minval(c, 5) >= 0
            D = (1 << a) - 3**t
            r = carry(V)
            counts['targets'] += 1
            counts['full'] += denodd
            counts['at_five'] += at5
            counts['literal'] += r % D == 0
            counts['first_order'] += r % 5 == 0
            if at5:
                admitted.append(V)
            if t == 6:
                need(minval(c, 17) == -1, 'spurious 17 mode')
                need(r % 59 != 0, 'unexpected 59-integral target')
        if t == 3:
            need(
                counts == dict(targets=6, full=0, at_five=0, literal=0, first_order=0),
                '9-cell count',
            )
        else:
            need(
                counts
                == dict(targets=120, full=0, at_five=6, literal=0, first_order=36),
                '18-cell count',
            )
            need(set(admitted) == set(rots((1, 1, 4, 1, 2, 1))), 'selected class')
            need(
                len(signs) == 35 and all(any(z < 0 for z in sg) for sg in signs),
                'orbit signs',
            )
        results.append(dict(K=K, A=A, **counts, sign_patterns=len(signs)))
    return results


def support_counter(q, w, t, a, minimum_bound):
    K, A = len(w), sum(w)
    need(primitive(w), 'source primitive')
    need(K % t == 0 and A == a * (K // t), 'source count')
    D = (1 << A) - 3**K
    Dt = (1 << a) - 3**t
    Phi = D // Dt
    r = carry(w)
    need(D // gcd(D, r) == q and Dt % q == 0 and r % Phi == 0, 'full Phi cancellation')
    xx = vals(w, b=q)
    need(
        all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in xx),
        'integer changed-forcing source',
    )
    points, ww, y = orbit(int(xx[0]), 3, q, K)
    need(y == xx[0] and ww == w and points == xx, 'source literal rows')
    # Check the stated sharp integer minimum bound, then ALL odd possible minima.
    B = minimum_bound
    need((3 * B + q) ** t >= (1 << a) * B**t, 'lower endpoint bound')
    need((3 * (B + 1) + q) ** t < (1 << a) * (B + 1) ** t, 'upper endpoint bound')
    for x in range(1, B + 1, 2):
        _, v, y = orbit(x, 3, q, t)
        need(not (y == x and sum(v) == a), 'found prohibited target')
    return dict(
        q=q,
        K=K,
        A=A,
        t=t,
        a=a,
        source_min=min(points),
        target_minimum_bound=B,
        odd_seeds=(B + 1) // 2,
        Delta=Dt,
        Phi=Phi,
        source_word=w,
        source_values=points,
    )


def controls():
    rows = []
    for m, b, x, n, ww in [
        (3, -1, 5, 2, (1, 2)),
        (3, -1, 17, 7, (1, 1, 1, 2, 1, 1, 4)),
        (3, 1, -1, 1, (1,)),
        (3, 1, -5, 2, (1, 2)),
        (3, 1, -17, 7, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, 3, (1, 1, 5)),
        (5, 1, 17, 3, (1, 3, 3)),
        (5, 1, 1, 2, (1, 4)),
    ]:
        xx, w, y = orbit(x, m, b, n)
        need(y == x and w == ww and gcd(len(w), sum(w)) == 1, 'named control')
        rows.append(dict(m=m, b=b, values=xx, word=w))
    e, V = (1, 1, 5), (1, 3, 3)
    c, _, _ = transport_ring(e, V)
    need(c == [F(4, 5), F(1, 5), F(0)], 'scalar control amplitudes')
    xx = vals(e, 5)
    yy = vals(V, 5)
    for i in range(3):
        need(
            sum(
                c[j] * F(2) ** (E(e, j, i) - E(V, 0, i)) * xx[(j + i) % 3]
                for j in range(3)
            )
            == yy[i],
            'scalar cancellation every phase',
        )
    # Cancellation at a target determinant prime, with forcing a unit there.
    e = (3, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 3, 1, 1, 2, 2, 1, 2)
    V = (1, 1, 1, 1, 1, 5)
    b = 137264267
    xx, yy = vals(e, b=b), vals(V, b=b)
    c, _, _ = transport_ring(e, V)
    need(b % 5 != 0 and minval(c, 5) == -1, 'local scalar control')
    need(all(x.denominator == 1 for x in xx + yy), 'integer scalar-control cycles')
    for i in range(6):
        need(
            sum(
                c[j] * F(2) ** (E(e, j, i) - E(V, 0, i)) * xx[(j + i) % 18]
                for j in range(18)
            )
            == yy[i],
            'target-prime cancellation every phase',
        )
    # The d=11 changed-forcing pair defeats every unmodified exponent subsequence.
    w = (1, 1, 2, 2, 1, 1, 3, 3)
    v = (1, 5)
    need(all(x.denominator == 1 for x in vals(w, b=11) + vals(v, b=11)), 'd11 cycles')
    need(not is_arc(v, w) and not is_subseq(v, w), 'unmodified splice counterexample')
    return rows


def singular():
    X = s.Symbol('X')
    S = {0, 10, 20, 1, 7, 13, 19, 25}
    B = [int((j + 2) % 30 in S) for j in range(30)]
    w = tuple(e for j in range(30) for e in (1, 1, 3 + B[(j + 1) % 30] - B[j]))
    need(primitive(w) and (len(w), sum(w)) == (90, 150), 'singular source word')
    f = s.Poly(X**90 - 2**150, X)
    r = s.Poly.from_list(list(reversed(rho_coeffs(w))), X)
    need(s.gcd(r, f).degree() == 48, 'kernel dimension')
    dd = []
    for p in (2, 3, 5):
        t, a = 90 // p, 150 // p
        T = reduce_mod(rho_coeffs(w), t, 1 << a)
        rr = s.Poly.from_list(list(reversed([int(x) for x in T])), X)
        dd.append(s.gcd(rr, s.Poly(X**t - 2**a, X)).degree())
    need(dd == [24, 0, 0], 'trace ranks')
    return dict(K=90, A=150, kernel_dimension=48, trace_nullities=dd)
