"""Replay the automatic block identities, factor witnesses and full bank prices.

Domain: the explicit tuples below, four-shift rank, block lengths 4 and 8,
and the centered/affine/Padé tables on the owning pages. Exact integer,
rational, symbolic polynomial and finite-field arithmetic; FLINT and SymPy.
Run from the repository root using uv run --no-sync python and this path.
Expected runtime: about a minute, below 2 GiB. No quick mode.
Finite root orders are UPPER bounds on cyclotomic multiplicity. This
program does not prove the all-order theorems or any cofinal price bound.
"""

from math import isqrt

from flint import nmod_mat
from tools import evidence_parser
from util import affine, block_toll, centered, direct, identity, local_series, pade
from util.checks import CHECK, require


def equal_fields(row, expected):
    for key, value in expected.items():
        require(row[key] == value, f'{key}: {row[key]} equals {value}')


def check_source_tail(row, tail_key, extra=0):
    require(row[tail_key] >= row['K'] + extra, 'complete source tail covers precision')


def modular_checks():
    prime = local_series.P
    require(prime == 4324321, 'declared finite field')
    require(
        all(prime % d for d in range(2, isqrt(prime) + 1)), 'trial-division primality'
    )
    for m in (1, 2, 3, 4, 6, 8, 12, 24):
        z = local_series.zeta(m)
        require((prime - 1) % m == 0 and pow(z, m, prime) == 1, 'root is an mth root')
        require(
            all(
                pow(z, m // r, prime) != 1
                for r in range(2, m + 1)
                if m % r == 0 and local_series.isprime(r)
            ),
            'root has exact order',
        )
    for m, order in ((1, 2), (2, 0), (3, 0), (4, 0), (8, 0)):
        row = local_series.run('thue', 6, 4, 4, m, 32)
        equal_fields(row, dict(mult=order, capped=False))
    for m, order in ((1, 9), (2, 5), (3, 2), (4, 4), (8, 4)):
        row = local_series.run('thue', 6, 8, 8, m, 32)
        equal_fields(row, dict(mult=order, capped=False))
    for m in (2, 4, 8):
        row = local_series.run('thue', 6, 16, 8, m, 64)
        equal_fields(row, dict(mult=14, capped=False))
    triples = (
        (9, 7, 0),
        (17, 7, 0),
        (9, 3, 1),
        (17, 3, 16),
        (8, 1, 1),
        (8, 3, 1),
        (16, 1, 16),
        (16, 3, 16),
    )
    for n, h, a in triples:
        for m in (2, 3, 4, 6, 8, 12, 24):
            row = local_series.run('thue', 6, n, h, m, 6, a=a)
            equal_fields(row, dict(mult=0, capped=False))


def shift_rank():
    prime, t, cutoff, degree = 1000003, 2, 64, 4
    require(
        all(prime % d for d in range(2, isqrt(prime) + 1)), 'shift-test field is prime'
    )
    matrix = [[0] * 20 for _ in range(cutoff)]
    for c2 in range(4):
        for shift in range(degree + 1):
            for n in range(shift, cutoff):
                m = n - shift
                matrix[n][c2 * 5 + shift] = (
                    (-1) ** m.bit_count() * pow(t, 2 * m * m + c2 * m, prime)
                ) % prime
    require(
        nmod_mat(matrix, prime).rank() == 20,
        'four formal shifts have bounded rank twenty',
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for L in (4, 8):
        for Q in (2, 3):
            for X in (1, 7):
                identity.check(Q, X, L)
    block_toll.run_checks()
    modular_checks()
    shift_rank()
    for kind, n, V, H in (
        ('thue', 4, 466, 520),
        ('plain', 4, 500, 472),
        ('plain', 8, 8400, 9987),
    ):
        row = direct.run(n, n, kind)
        equal_fields(row, dict(V=V, H=H, degree=n))
        check_source_tail(row, 'tail_first_order')
    for n, L, V, H, bV, bH in (
        (8, 8, 7996, 10795, 7940, 10786),
        (12, 8, 25915, 36657, 25831, 36644),
    ):
        row = direct.run(n, L)
        equal_fields(row, dict(V=V, H=H, bank_V=bV, bank_H=bH, degree=n))
        check_source_tail(row, 'tail_first_order')
        print(f'Direct grid {n},{L}: bank V={bV}, H={bH}.')
    for n, L, R, C, H, bV, bH, odd in (
        (4, 4, 404, 190, 279, 207, 278, 112),
        (8, 8, 7076, 4800, 3657, 2269, 3656, 1607),
        (8, 2, 1194, 853, 526, 334, 525, 668),
    ):
        row = affine.run(n, L)
        equal_fields(
            row,
            dict(
                raw_V=R, cofactor_V=C, H=H, bank_V=bV, bank_H=bH, odd_content_bits=odd
            ),
        )
        check_source_tail(row, 'tail')
        print(f'Affine grid {n},{L}: bank V={bV}, H={bH}.')
    for n, L, a, V, H in (
        (4, 4, 0, 438, 515),
        (4, 4, -8, 104, 179),
        (4, 4, -12, 44, 146),
        (8, 8, -8, 5627, 7597),
        (8, 8, -32, 1413, 2591),
    ):
        row = centered.run(n, L, a)
        equal_fields(row, dict(V=V, H=H, degree=n))
        check_source_tail(row, 'source_tail', 7)
    for kind, a, n, V, H in (
        ('thue', 3, 32, 66, 57),
        ('thue', 3, 64, 133, 138),
        ('thue', 3, 128, 266, 353),
        ('plain', 3, 64, 135, 123),
        ('thue', 5, 32, 66, 80),
    ):
        row = pade.run(n, kind, a)
        equal_fields(
            row, dict(V=V, H=H, nullity=1, formal_order=2 * n + 1, same_sign=True)
        )
        check_source_tail(row, 'source_tail', 7)
        if kind == 'thue' and a == 3 and n == 32:
            equal_fields(row, dict(u=114275593490104989, v=169659742954853))
        print(f'Full source Pade {kind},{a},{n}: bank V={V}, H={H}.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
