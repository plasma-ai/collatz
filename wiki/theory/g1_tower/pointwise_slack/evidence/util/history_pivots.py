"""Exact owned arithmetic checks; finite scope is stated on the evidence page."""

from __future__ import annotations

import gmpy2 as gp
from gmpy2 import mpz

from .history_common import build, lg, out23
from .history_spans import score
from .history_support import check as _check


def polynomial_controls():
    for s in range(1, 5):
        modulus, period, zmod = (3 ** (2 * s + 1), 2 * 3 ** (2 * s), 1)
        for k in range(1, period + 1):
            zmod = 2 * zmod % modulus
            if zmod == 10:
                base = k
                break
        for bump in (0, 1):
            k = base + bump * period
            bank = mpz(1)
            for _ in range(s):
                bank, rem = divmod((bank << k) - 1, 9)
                _check(
                    rem == 0 and gp.gcd(bank, 6) == 1,
                    'history_pivots: rem == 0 and gp.gcd(bank, 6) == 1',
                )
            edges = [(2, 4, (bank << 4) - 9)] + [(2, k, mpz(1))] * s
            yield (f'inverse_s{s}_b{bump}', mpz(1), edges)
            d = 1 + (1 << 2 * s - 1) * (1 + bump)
            bank = mpz(1)
            for _ in range(s):
                bank, rem = divmod(mpz(3) ** d * bank + 1, 4)
                _check(
                    rem == 0 and gp.gcd(bank, 6) == 1,
                    'history_pivots: rem == 0 and gp.gcd(bank, 6) == 1',
                )
            close = (9 * bank).bit_length()
            edges = [(d, 2, mpz(1))] * s + [(2, close, (mpz(1) << close) - 9 * bank)]
            yield (f'forward_s{s}_b{bump}', mpz(1), edges)


def compress(name, M, edges):
    m, B, E = build(M, edges)
    r = [mpz(3) ** d - (mpz(1) << k) for d, k, c in edges]
    C = [c for d, k, c in edges]
    local = []
    for i in range(len(edges) - 1):
        commutator = r[i] * C[i + 1] - C[i] * r[i + 1]
        left = mpz(3) ** edges[i + 1][0] * C[i] + (C[i + 1] << edges[i][1])
        right = mpz(3) ** edges[i][0] * C[i + 1] + (C[i] << edges[i + 1][1])
        _check(
            left - right == -commutator, 'history_pivots: left - right == -commutator'
        )
        local.append(
            dict(
                i=i,
                zero=commutator == 0,
                outside_log=lg(out23(commutator)) if commutator else None,
                score=score([r[i] * C[i + 1], -r[i + 1] * C[i], -commutator]),
            )
        )
    b = next((i for i in range(1, len(r)) if r[0] * C[i] != r[i] * C[0]), None)
    basic = dict(
        name=name,
        source=str(M),
        edges=len(edges),
        N=B[-1],
        E=E[-1],
        floor_failures=[
            i for i, (d, k, c) in enumerate(edges) if c**1000 > mpz(1) << 951 * k
        ],
        commutators=local,
        log_original_tolls=sum((lg(c) for c in C)),
    )
    if b is None:
        basic['rank_one'] = True
        basic['source_numerator'] = str(r[0] * M + C[0])
        _check(
            mpz(3) ** E[-1] * (r[0] * M + C[0]) == r[0] * m[-1] + C[0] << B[-1],
            'history_pivots: mpz(3) ** E[-1] * (r[0] * M + C[0]) == r[0] * m[-1] + C[0] << B[-1]',
        )
        return basic
    Delt = r[0] * C[b] - r[b] * C[0]
    q = mpz(3) ** E[-1] - (mpz(1) << B[-1])
    T = (m[-1] << B[-1]) - mpz(3) ** E[-1] * M
    A = q * C[b] - r[b] * T
    Z = r[0] * T - q * C[0]
    _check(
        Delt * q == r[0] * A + r[b] * Z,
        'history_pivots: Delt * q == r[0] * A + r[b] * Z',
    )
    _check(
        Delt * T == C[0] * A + C[b] * Z,
        'history_pivots: Delt * T == C[0] * A + C[b] * Z',
    )
    local_A = [x * C[b] - r[b] * c for x, c in zip(r, C)]
    local_Z = [r[0] * c - x * C[0] for x, c in zip(r, C)]
    for x, c, aa, zz in zip(r, C, local_A, local_Z):
        _check(
            Delt * c == C[0] * aa + C[b] * zz,
            'history_pivots: Delt * c == C[0] * aa + C[b] * zz',
        )
        _check(
            Delt * x == r[0] * aa + r[b] * zz,
            'history_pivots: Delt * x == r[0] * aa + r[b] * zz',
        )
    weights = [
        (mpz(1) << B[i]) * mpz(3) ** (E[-1] - E[i + 1]) for i in range(len(edges))
    ]
    _check(
        A == sum((w * x for w, x in zip(weights, local_A))),
        'history_pivots: A == sum((w * x for w, x in zip(weights, local_A)))',
    )
    _check(
        Z == sum((w * x for w, x in zip(weights, local_Z))),
        'history_pivots: Z == sum((w * x for w, x in zip(weights, local_Z)))',
    )
    glocal = abs(Delt)
    for x in local_A + local_Z:
        glocal = gp.gcd(glocal, x)
    gtotal = gp.gcd(gp.gcd(A, Z), Delt)
    Hlocal = max((abs(x) for x in [Delt] + local_A + local_Z)) // glocal
    Htotal = max(abs(A), abs(Z), abs(Delt)) // gtotal
    _check(Htotal * (C[0] + C[b]) >= T, 'history_pivots: Htotal * (C[0] + C[b]) >= T')
    _check(
        T >= C[0] * mpz(3) ** (E[-1] - E[1]),
        'history_pivots: T >= C[0] * mpz(3) ** (E[-1] - E[1])',
    )
    Fa, Fb = (r[0] * M + C[0], r[b] * M + C[b])
    terms = [A * Fa, Z * Fb, -(Delt * (m[-1] - M) << B[-1])]
    sc = score(terms)
    basic.update(
        rank_one=False,
        pivots=[0, b],
        log_abs_Delta=lg(Delt),
        log_local_height=lg(Hlocal),
        log_accumulated_height=lg(Htotal),
        accumulated_outside_log=sum(
            (lg(out23(x // gtotal)) for x in (A, Z, Delt) if x)
        ),
        complete_source_score=sc,
        source_projection_zero=m[-1] == M,
        degenerate_forms=[Fa == 0, Fb == 0],
        final_bank=str(m[-1]),
    )
    return basic
