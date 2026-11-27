"""Finite contiguity and Taylor first tests beside the odd-class construction."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq_mat, fmpq_poly, fmpz_mat, nmod_mat, nmod_poly

from util import scalar_common as Q, scalar_deformation as U
from util.asymmetric_transfer import connection, scale
from util.asymmetric_windows import expected
from util.odd_descent import require
from util.scalar_profiles import kernel, nzhnf

ASSETS = Path(__file__).resolve().parent.parent / 'assets/scalar_fibers'
PRIME = 1000000007


def contiguity():
    """Check all four source components in each complete tested window."""
    for h, a in ((12, 3), (18, 3), (12, 5)):
        m, D = 18 * h // 5, h // 6
        for delta in range(-D, D - 1):
            coeffs, _ = connection(h, m, delta, a)
            scales = [scale(h, m, delta + j, a) for j in range(4)]
            safe = [c / s for c, s in zip(coeffs, scales)]
            ratios = [Q.mul(c, Q.inv(safe[0])) for c in safe]
            forms = [Q.forms(h, m, delta + j, a) for j in range(4)]
            for component in range(4):
                values = [
                    (f[0], f[1], f[2][0], f[2][1])[component] * s
                    for f, s in zip(forms, scales)
                ]
                require(
                    sum((Q.mul(r, v) for r, v in zip(ratios, values)), Q.ZERO)
                    == Q.ZERO,
                    'complete four-component contiguity',
                )


def taylor():
    """Pay the first Taylor output and check its actual scalar-image membership."""
    h, a, d = 6, 3, 14
    cs, outs = U.columns(h, a)
    cons, op = [], []
    for delta in range(-1, 3):
        A, C, _, _ = Q.forms(h, 21, delta, a)
        sc = scale(h, 21, delta, a)
        A, C = A * sc, C * sc
        for e in range(20):
            AA = Q.mul(Q.monomial(e), A)
            CC = Q.mul(Q.monomial(e), C)
            p = Q.project(AA)
            cons.append(
                [
                    int(Q.project(Q.mul(Q.monomial(k), AA)) - w * p)
                    for k, w in ((3, 1), (8, 2), (11, 2), (15, 2), (16, 2))
                ]
            )
            op.append([int(p), int(Q.project(CC))])
    B = nzhnf(kernel(fmpz_mat(cons)) * fmpz_mat(op))
    rec = json.loads((ASSETS / 'zero_counterexample.json').read_text())
    row = [int(x, 16) for x in rec['polynomial_hex']]
    pol = [fmpq_poly(row[j * (d + 1) : (j + 1) * (d + 1)]) for j in range(80)]
    require(
        all(
            not sum((u * c[e] for u, c in zip(pol, cs)), fmpq_poly([]))
            for e in range(5)
        ),
        'counterspace tuple formal equations',
    )
    Emax = max(expected(h, 21, delta)[5] for delta in range(-1, 3))
    require(Emax == 508, 'complete Taylor normalizer exponent')
    normal = 2 * a**Emax
    A, C = [
        sum((u * o[e] for u, o in zip(pol, outs)), fmpq_poly([])) * normal
        for e in range(2)
    ]
    require(
        all(c.q == 1 for p in (A, C) for c in p), 'every scalar coefficient integral'
    )
    AA, CC = A(fmpq_poly([1, 1])), C(fmpq_poly([1, 1]))
    require(not AA[0] and not CC[0] and AA[1], 'first nonzero Taylor order one')
    pair = [int(AA[1]), int(CC[1])]
    coords = fmpq_mat([pair]) * fmpq_mat(B).inv()
    require(
        all(c.q == 1 for c in coords.entries()),
        'Taylor pair in actual safe scalar image',
    )
    content = math.gcd(*pair)
    c1, c0 = [x // content for x in pair]
    ev = (c1 * Q.bank(a, 1, 10, 12000) - c0) % (1 << 12000)
    require(
        ev and Q.vp_int(ev, 2) == 814 and (abs(c1) + abs(c0)).bit_length() == 1899,
        'fully primitive Taylor price -1085',
    )


def jets():
    """Check the finite rational lower certificates, without cofinal inference."""
    cs, outs = U.columns(6, 3)
    for d in (14, 60):
        M, _ = U.blocks(cs, d, PRIME)
        rank = M.rank()
        support = sum(
            len(
                {
                    k + s
                    for col in cs
                    for k, c in enumerate(col[e])
                    if c
                    for s in range(d + 1)
                }
            )
            for e in range(5)
        )
        require(
            rank == support == (1135 if d == 14 else 1385), 'exact rational base rank'
        )
        max_jet = 128 if d == 14 else 256
        T = nmod_mat(max_jet, M.ncols(), PRIME)
        shift = nmod_poly([1, 1], PRIME)
        for j, out in enumerate(outs):
            poly = nmod_poly([U.modq(c, PRIME) for c in out[0]], PRIME)(shift)
            for s in range(d + 1):
                for k in range(min(max_jet, poly.degree() + 1)):
                    T[k, j * (d + 1) + s] = poly[k]
                poly *= shift
        for J in (1, 2, 4, 8, 16, 32, 64, 128, 256):
            if J > max_jet:
                continue
            A = nmod_mat(
                M.nrows() + J,
                M.ncols(),
                M.entries() + [T[i, j] for i in range(J) for j in range(T.ncols())],
                PRIME,
            )
            require(
                A.rank() - rank == (min(J, 65) if d == 14 else J),
                'finite Taylor jet rank',
            )


def run(checker):
    """Replay the three ancillary finite tests."""
    for title, fn in (
        (
            'full four-source contiguity at h12,h18 and the multiplier control',
            contiguity,
        ),
        (
            'first Taylor output with complete normalizer, actual image and price',
            taylor,
        ),
        ('finite degree14 and degree60 Taylor-jet ranks', jets),
    ):
        fn()
        checker.check(title, True)
