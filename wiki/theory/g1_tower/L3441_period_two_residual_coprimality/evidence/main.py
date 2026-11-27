"""Exact finite tests of the all-order periodic residual argument.

From the repository root: uv run --no-sync python <this path>.
Uses python-flint and the shared Checker. The default takes a few seconds;
--quick reduces the prime and matrix grids. It checks Newton normalization,
Gaussian binomial reduction, residual zero conditions, and exact Schur blocks.
The infinite theorem is proved in _proof.md, not inferred from these grids.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from math import comb, gcd, prod

from flint import fmpq, fmpq_mat, nmod_mat

from tools import Checker, evidence_parser


def main() -> int:
    """Run the declared exact finite grids without relying on cached output."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def check(label: str, condition: object) -> None:
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    @cache
    def residual(parity: int, n: int) -> int:
        if n < 2:
            return 1
        c = 3 if parity == 0 else 5
        a = c if n % 2 == 0 else 8 - c
        numerator = (
            2 ** ((n - 1) * a) * residual(parity, n - 1) ** 2
            - 3 ** ((n - 1) * c) * residual(1 - parity, n - 1) ** 2
        )
        eta = 3 ** (4 * (n - 1)) - 2 ** (4 * (n - 1)) if n % 2 else 1
        denominator = eta * residual(parity, n - 2)
        check('integer residual division', numerator % denominator == 0)
        return numerator // denominator

    def gaussian_rows(
        t: int | Fraction, limit: int, modulus: int | None = None
    ) -> list[list[int | Fraction]]:
        rows = [[1]]
        for j in range(1, limit):
            previous = rows[-1]
            row = [
                (previous[a - 1] if a else 0) + (t**a * previous[a] if a < j else 0)
                for a in range(j + 1)
            ]
            rows.append([x % modulus for x in row] if modulus else row)
        return rows

    def quotient_entries(
        h: Fraction, n: int, parity: int, gs: list[list[int | Fraction]]
    ) -> list[list[int | Fraction]]:
        q, kappa = h**4, 1 / h if parity == 0 else h
        return [
            [
                (gs[j][i // 2] if i // 2 <= j else 0)
                * (q**j * kappa ** (j % 2) if i % 2 else 1)
                for j in range(n)
            ]
            for i in range(n)
        ]

    def rational_matrix(entries: list[list[int | Fraction]]) -> fmpq_mat:
        return fmpq_mat(
            [
                [fmpq(Fraction(x).numerator, Fraction(x).denominator) for x in row]
                for row in entries
            ]
        )

    for n in range(1, 5 if args.quick else 9):
        h = Fraction(2, 3)
        q, t = h**4, h**8
        gs = gaussian_rows(t, n)
        ve = prod(
            t**a - t**b
            for size in ((n + 1) // 2, n // 2)
            for a in range(size)
            for b in range(a)
        )
        for parity in (0, 1):
            kappa = 1 / h if parity == 0 else h
            raw = rational_matrix(
                [
                    [q ** (i * j) * kappa ** (i % 2 * (j % 2)) for j in range(n)]
                    for i in range(n)
                ]
            )
            normalized = rational_matrix(quotient_entries(h, n, parity, gs))
            ve = Fraction(ve)
            check(
                'Newton determinant quotient',
                raw.det() == normalized.det() * fmpq(ve.numerator, ve.denominator),
            )
            ratio = fmpq(residual(parity, n)) / normalized.det()
            a, b = abs(int(ratio.numerator)), int(ratio.denominator)
            for p in (2, 3):
                while a % p == 0:
                    a //= p
                while b % p == 0:
                    b //= p
            check('residual and normalized matrix differ by a 2,3 unit', a == b == 1)

    def field_matrix(
        h: int, p: int, n: int, parity: int, gs: list[list[int | Fraction]]
    ) -> nmod_mat:
        q = pow(h, 4, p)
        kappa = pow(h, -1, p) if parity == 0 else h
        return nmod_mat(
            [
                [
                    (gs[j][i // 2] if i // 2 <= j else 0)
                    * (pow(q, j, p) * pow(kappa, j % 2, p) if i % 2 else 1)
                    % p
                    for j in range(n)
                ]
                for i in range(n)
            ],
            p,
        )

    primes = (5, 7) if args.quick else (5, 7, 11, 13, 17, 19, 23, 31, 41)
    for p in primes:
        h = 2 * pow(3, -1, p) % p
        t = pow(h, 8, p)
        d = next(k for k in range(1, p) if pow(t, k, p) == 1)
        limit = (2 if args.quick else 6) * d + 8
        gs = gaussian_rows(t, limit, p)
        zero_patterns = []
        for j in range(limit):
            for a in range(j + 1):
                small = gs[j % d][a % d] if a % d <= j % d else 0
                check(
                    'Gaussian binomial root-of-unity reduction',
                    gs[j][a] == comb(j // d, a // d) * small % p,
                )
        for n in range(limit):
            values = [
                int(field_matrix(h, p, n, par, gs).det()) if n else 1 for par in (0, 1)
            ]
            if n <= 25:
                for par in (0, 1):
                    check(
                        'residual zero condition',
                        (values[par] == 0) == (residual(par, n) % p == 0),
                    )
            check('finite residual coprimality modulo prime', any(values))
            zero_patterns.append([x == 0 for x in values])
            check(
                'zero condition reduces modulo 2d',
                zero_patterns[n] == zero_patterns[n % (2 * d)],
            )
        print(f'prime={p}, order(h^8)={d}, residual matrices through {limit - 1}')

    def submatrix(
        matrix: nmod_mat, p: int, r0: int, r1: int, c0: int, c1: int
    ) -> nmod_mat:
        return nmod_mat(
            [[int(matrix[i, j]) for j in range(c0, c1)] for i in range(r0, r1)], p
        )

    cases = 0
    for p in (5, 7) if args.quick else (5, 7, 11, 13, 17, 19):
        hs = [2 * pow(3, -1, p) % p] if args.quick else range(2, p)
        for h in hs:
            t = pow(h, 8, p)
            d = next(k for k in range(1, p) if pow(t, k, p) == 1)
            ks = (
                (1, 2)
                if args.quick
                else ((1, 2, p + 1) if 2 * d * (p + 1) < 150 else (1, 2, 3))
            )
            for k in ks:
                for r in sorted({1, d, 2 * d - 1}):
                    n, size = 2 * d * k + r, 2 * d * k
                    gs = gaussian_rows(t, n, p)
                    for parity in (0, 1):
                        matrix = field_matrix(h, p, n, parity, gs)

                        a = submatrix(matrix, p, 0, size, 0, size)
                        check('complete Hasse block invertible', int(a.det()) != 0)
                        b = submatrix(matrix, p, 0, size, size, n)
                        c = submatrix(matrix, p, size, n, 0, size)
                        z = submatrix(matrix, p, size, n, size, n)
                        small = field_matrix(h, p, r, parity, gs)
                        check(
                            'exact Schur complement',
                            z - c * a.inv() * b == small * pow(2, k, p),
                        )
                    cases += 1
    check('declared Schur grid complete', cases == (8 if args.quick else 444))
    for n in range(26):
        check('finite integer residual gcd', gcd(residual(0, n), residual(1, n)) == 1)
    print(f'exact Schur cases={cases}; the all-order argument is in _proof.md')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
