"""Exact dyadic signed Hankel resolvent recurrence."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

from pathlib import Path

import digit_price as dp
from flint import fmpq_mat, fmpz_poly

sh = dp.sh
HERE = Path(__file__).resolve().parent


def recurrence(last=15):
    P = fmpz_poly([-1])
    N = 1
    rows = []
    for m in range(last + 1):
        coeff = [int(c) for c in P]
        check(len(coeff) == N, 'dyadic.py: len(coeff)==N')
        ud = dp.Q(P(1), 2)
        ut = -coeff[-1]
        sign = 1 if N != 2 else -1
        detW = 3 if N == 1 else sign * (1 + 5 * ut) // 2
        if N >= 2:
            check(P(1) % 8 == 0, 'dyadic.py: P(1)%8==0')
            check((ut + 1) % 16 == 0, 'dyadic.py: (ut+1)%16==0')
            check(
                sh.valuation(detW, 2) == 1, 'dyadic.py: sh.valuation(detW,2)==1'
            )
        if N <= 64:
            t = lambda k: (-1) ** k.bit_count()
            T = fmpq_mat(N, N, [t(i + j) for i in range(N) for j in range(N)])
            D = fmpq_mat(
                N, N, [t(i + j + 1) - t(i + j) for i in range(N) for j in range(N)]
            )
            W = fmpq_mat(
                N, N, [3 - (i + j).bit_count() % 2 for i in range(N) for j in range(N)]
            )
            check(
                int(T.det()) == sign * (1 << N - 1),
                'dyadic.py: int(T.det())==sign*(1<<(N-1))',
            )
            check(
                abs(int(D.det())) == 1 << N, 'dyadic.py: abs(int(D.det()))==1<<N'
            )
            for z in (dp.Q(0), dp.Q(2), dp.Q(3), dp.Q(-1)):
                A = T + z * D
                if not A.det():
                    continue
                inv = A.inv()
                F = sum(inv[i, j] for i in range(N) for j in range(N))
                if z:
                    w = 1 - 1 / z
                    expected = (1 - w) * sh.Poly(coeff)(w) / (1 + w**N)
                    check(expected == F, 'dyadic.py: F==expected')
                else:
                    check(ut == F, 'dyadic.py: F==ut')
            inv = D.inv()
            check(
                sum(inv[i, j] for i in range(N) for j in range(N)) == ud,
                'dyadic.py: sum(inv[i,j] for i in range(N) for j in range(N))==ud',
            )
            check(int(W.det()) == detW, 'dyadic.py: int(W.det())==detW')
        rows.append(
            dict(
                m=m,
                N=N,
                uT=str(ut),
                uD=str(ud),
                detW=str(detW),
                omega2=sh.valuation(detW, 2),
                omega3=sh.valuation(detW, 3),
                recurrence_degree=len(coeff) - 1,
                coefficient_max_bits=max(abs(c).bit_length() for c in coeff),
            )
        )
        numerator = 2 * int(P(1)) * fmpz_poly([1] + [0] * (2 * N - 1) + [1])
        even = fmpz_poly([coeff[i // 2] if i % 2 == 0 else 0 for i in range(2 * N - 1)])
        numerator -= fmpz_poly([1, 2, 1]) * even
        quotient, remainder = divmod(numerator, fmpz_poly([1, -1]))
        check(not remainder, 'dyadic.py: not remainder')
        P = quotient
        N *= 2
    return rows
