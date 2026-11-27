"""Recompute dyadic term-lattice indices and the exact Taylor-column witnesses."""

from __future__ import annotations

from itertools import permutations
from math import comb

from flint import fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


def v2(value: int) -> int:
    """Return the exact dyadic valuation of a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('zero has no finite dyadic valuation')
    return (value & -value).bit_length() - 1


def product(forms: list[fmpz_poly], perm: tuple[int, ...], n: int) -> list[int]:
    """Expand one permutation product in ordinary integer coefficients."""
    polynomial = fmpz_poly(1)
    for i, j in enumerate(perm):
        polynomial *= forms[i + j]
    return [int(polynomial[k]) for k in range(n + 1)]


def main() -> int:
    """Run the finite lattice and witness checks, with a nonvacuous exit status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for family in range(3):
        for n in range(3, 7):
            clocks = [j * (j + 1) // 2 + family * j * j for j in range(2 * n - 1)]
            slopes = [2 * (j % 3) + 1 if family else 1 for j in range(2 * n - 1)]
            units = [2 * (j % 5) + 1 for j in range(2 * n - 1)]
            forms = [
                fmpz_poly([unit * 2**clock - slope, slope])
                for clock, slope, unit in zip(clocks, slopes, units, strict=True)
            ]
            rows = [product(forms, perm, n) for perm in permutations(range(n))]
            tag = f'family={family},n={n}'
            nonzero: list[list[int]] = []
            transforms_ok, unimodular = True, True
            for first in range(0, len(rows), 24):
                matrix = fmpz_mat(nonzero + rows[first : first + 24])
                hermite, transform = matrix.hnf(transform=True)
                transforms_ok = transforms_ok and transform * matrix == hermite
                unimodular = unimodular and abs(int(transform.det())) == 1
                nonzero = [
                    [int(hermite[i, j]) for j in range(n + 1)]
                    for i in range(hermite.nrows())
                    if any(hermite[i, j] for j in range(n + 1))
                ]
            checker.check(f'{tag}: Hermite transforms', transforms_ok)
            checker.check(f'{tag}: unimodularity', unimodular)
            full = checker.check(f'{tag}: full rank', len(nonzero) == n + 1)
            index = sum(r * clocks[r - 1] for r in range(1, n + 1))
            if full:
                checker.check(
                    f'{tag}: exact full index',
                    v2(int(fmpz_mat(nonzero).det())) == index,
                )
            witnesses = [(*range(1, n), 0)]
            witnesses += [
                tuple(list(reversed(range(r))) + list(range(r, n)))
                for r in range(1, n + 1)
            ]
            witness_rows = [product(forms, perm, n) for perm in witnesses]
            checker.check(
                f'{tag}: exact witness index',
                v2(int(fmpz_mat(witness_rows).det())) == index,
            )
            for r, row in enumerate(witness_rows):
                for unmarked in range(n + 1):
                    degree = n - unmarked
                    coefficient = sum(
                        comb(k, degree) * row[k] for k in range(degree, n + 1)
                    )
                    bound = unmarked * clocks[unmarked - 1] if unmarked else 0
                    divisible = checker.check(
                        f'{tag}: row {r}, column {unmarked} divisible',
                        coefficient % (2**bound) == 0,
                    )
                    if divisible:
                        expected = int(unmarked == 0 or unmarked == r)
                        checker.check(
                            f'{tag}: row {r}, column {unmarked} unit pattern',
                            (coefficient // 2**bound) % 2 == expected,
                        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
