"""Recompute reset term ranks, quotient exponents and saturation propagation."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser


def valuation(value: int, prime: int) -> int:
    """Return the valuation of a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('zero valuation')
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def away(value: int, multiplier: int) -> int:
    """Remove the prime factors of two and the tested prime multiplier."""
    value = abs(value)
    if not value:
        raise ValueError('zero saturation modulus')
    for prime in (2, multiplier):
        while value % prime == 0:
            value //= prime
    return value


def row_product(forms: list[fmpz_poly], perm: tuple[int, ...], n: int) -> list[int]:
    """Expand a homogeneous permutation product in dehomogenized coordinates."""
    polynomial = fmpz_poly(1)
    for i, j in enumerate(perm):
        polynomial *= forms[i + j]
    return [int(polynomial[k]) for k in range(n + 1)]


def basis(rows: list[list[int]], checker: Checker, tag: str) -> fmpz_mat:
    """Reduce rows exactly and check both integer transformation identities."""
    matrix = fmpz_mat(rows)
    hermite, transform = matrix.hnf(transform=True)
    checker.check(f'{tag}: Hermite transform', transform * matrix == hermite)
    checker.check(f'{tag}: unimodular transform', abs(int(transform.det())) == 1)
    return fmpz_mat(
        [
            [int(hermite[i, j]) for j in range(hermite.ncols())]
            for i in range(hermite.nrows())
            if any(hermite[i, j] for j in range(hermite.ncols()))
        ]
    )


def quotient_exponent(matrix: fmpz_mat) -> int:
    """Compute the ambient quotient exponent from exact inverse denominators."""
    inverse = fmpq_mat(matrix).inv()
    return lcm(
        *(
            int(inverse[i, j].denominator)
            for i in range(inverse.nrows())
            for j in range(inverse.ncols())
        )
    )


def cubic_checks(checker: Checker) -> None:
    """Check every minor and the cross-ratio criterion independently."""
    xpoly = fmpq_poly([0, 1])
    fixtures = [
        tuple(Fraction(v) for v in values) for values in combinations(range(-3, 5), 5)
    ]
    fixtures += [tuple(Fraction(2**j - 1, 1 + 2 ** (j + 1)) for j in range(5))]
    for number, values in enumerate(fixtures):
        base, scale = values[0], values[1] - values[0]
        normalized = [(v - base) / scale for v in values]
        x, y, z = normalized[2:]
        forms = [
            xpoly + fmpq_poly([fmpq(v.numerator, v.denominator)]) for v in normalized
        ]
        polys = [
            forms[0] * forms[2] * forms[4],
            forms[1] ** 2 * forms[4],
            forms[0] * forms[3] ** 2,
            forms[2] ** 3,
            forms[1] * forms[2] * forms[3],
        ]
        matrix = fmpq_mat([[poly[k] for k in range(4)] for poly in polys])
        kernel = x * x * y - x * x * z + x * x - 2 * x * y + y * z
        factors = [
            -(x - 1) * (x - y) * (y - 1),
            x * (x - y) ** 2,
            (x - 1) ** 2 * (x - z),
            -(y - 1) * (y - z),
            -(x * x * y - x * x * z - x * x + 2 * x * z - y * z),
        ]
        for removed, factor in enumerate(factors):
            minor = fmpq_mat(
                [[matrix[i, k] for k in range(4)] for i in range(5) if i != removed]
            ).det()
            expected = factor * kernel
            checker.check(
                f'cubic {number}: minor {removed}',
                int(minor.numerator) * expected.denominator
                == expected.numerator * int(minor.denominator),
            )
        cross_a = x * (y - 1) / (y * (x - 1))
        cross_b = (y - 1) * (z - x) / ((z - 1) * (y - x))
        checker.check(
            f'cubic {number}: cross ratio', (kernel == 0) == (cross_a == cross_b)
        )
        checker.check(
            f'cubic {number}: rank criterion', (matrix.rank() == 4) == (kernel != 0)
        )


def coordinates(
    depths: list[int], gaps: list[int], multiplier: int, sign: int
) -> tuple[list[int], list[int], list[int]]:
    """Build the complete original-bank reset coordinates for a finite prefix."""
    odd, dyadic, offsets = [0], [0], [0]
    for j, gap in enumerate(gaps):
        odd.append(odd[-1] + depths[j])
        dyadic.append(dyadic[-1] + gap + depths[j + 1])
        offsets.append(
            multiplier ** depths[j] * offsets[-1]
            + sign * (2**gap - 1) * 2 ** dyadic[-2]
        )
    return odd, dyadic, offsets


def propagation_checks(checker: Checker) -> None:
    """Test finite bases and the recursive sublattice, including prime defects."""
    last = 10
    thue = [j.bit_count() % 2 for j in range(2 * last + 1)]
    fixtures = [
        ('linear', 3, 1, [j + 1 for j in range(2 * last + 1)], [1] * (2 * last)),
        (
            'mod7',
            3,
            1,
            [12 * j + 1 + 6 * thue[j] for j in range(2 * last + 1)],
            [1] * (2 * last),
        ),
        (
            'mod7_minus',
            3,
            -1,
            [12 * j + 1 + 6 * thue[j] for j in range(2 * last + 1)],
            [1] * (2 * last),
        ),
        (
            'mod11',
            5,
            1,
            [20 * j + 2 + 10 * thue[j] for j in range(2 * last + 1)],
            [1] * (2 * last),
        ),
        ('gap3', 3, 1, [j + 1 for j in range(2 * last + 1)], [3] * (2 * last)),
        (
            'variable_gaps',
            3,
            1,
            [j + 1 for j in range(2 * last + 1)],
            [1 + j % 3 for j in range(2 * last)],
        ),
    ]
    for label, multiplier, sign, depths, gaps in fixtures:
        odd, dyadic, offsets = coordinates(depths, gaps, multiplier, sign)
        forms = [
            fmpz_poly([e, multiplier**s]) for s, e in zip(odd, offsets, strict=True)
        ]
        previous: dict[int, fmpz_mat] = {}
        initial = 1
        bound = 1
        for n in range(3, last + 1):
            tag = f'{label},n={n}'
            if n <= 4:
                rows = [row_product(forms, perm, n) for perm in permutations(range(n))]
            else:
                rows = []
                for order, factor in (
                    (n - 1, forms[2 * n - 2]),
                    (n - 2, forms[2 * n - 3] ** 2),
                ):
                    old = previous[order]
                    for i in range(old.nrows()):
                        poly = factor * fmpz_poly(
                            [int(old[i, k]) for k in range(old.ncols())]
                        )
                        rows.append([int(poly[k]) for k in range(n + 1)])
                witnesses = [(*range(1, n), 0)]
                witnesses += [
                    tuple(list(reversed(range(r))) + list(range(r, n)))
                    for r in range(1, n + 1)
                ]
                rows += [row_product(forms, perm, n) for perm in witnesses]
            matrix = basis(rows, checker, tag)
            previous[n] = matrix
            if not checker.check(f'{tag}: full rank', matrix.nrows() == n + 1):
                return
            exponent = away(quotient_exponent(matrix), multiplier)
            index = abs(int(matrix.det()))
            away_index = away(index, multiplier)
            if n <= 4:
                initial = lcm(initial, exponent)
                bound = initial
            else:
                bound *= away(2 ** gaps[2 * n - 3] - 1, multiplier) ** 2
            checker.check(f'{tag}: exponent bound', bound % exponent == 0)
            checker.check(f'{tag}: covolume bound', bound ** (n + 1) % away_index == 0)
            if all(gap == 1 for gap in gaps):
                checker.check(f'{tag}: constant annihilator', initial % exponent == 0)
                checker.check(
                    f'{tag}: dyadic index',
                    valuation(index, 2)
                    == sum(r * dyadic[r - 1] for r in range(1, n + 1)),
                )
                checker.check(
                    f'{tag}: multiplier index',
                    valuation(index, multiplier)
                    == sum(r * odd[r - 1] for r in range(1, n + 1)),
                )
            if label.startswith('mod7'):
                reduced = nmod_mat(
                    [
                        [int(matrix[i, j]) % 7 for j in range(n + 1)]
                        for i in range(n + 1)
                    ],
                    7,
                )
                checker.check(
                    f'{tag}: persistent prime rank defect', reduced.rank() == n // 2 + 1
                )
            if label == 'gap3':
                checker.check(f'{tag}: growing carry exponent', exponent % 7**n == 0)
                if n >= 5:
                    checker.check(
                        f'{tag}: constant bound fails', initial % exponent != 0
                    )


def cycle_checks(checker: Checker) -> None:
    """Check the three actual constant-bank controls in the statement's scope."""
    for multiplier, sign, depth, gap in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        odd, dyadic, offsets = coordinates([depth] * 14, [gap] * 13, multiplier, sign)
        checker.check(
            f'cycle {multiplier},{sign}: bank identity',
            multiplier**depth + sign * (2**gap - 1) == 2 ** (depth + gap),
        )
        forms = [
            fmpz_poly([e, multiplier**s]) for s, e in zip(odd, offsets, strict=True)
        ]
        for n in (3, 4):
            rows = [row_product(forms, perm, n) for perm in permutations(range(n))]
            checker.check(
                f'cycle {multiplier},{sign},n={n}: deficient rank',
                fmpz_mat(rows).rank() == n,
            )
        checker.check(
            f'cycle {multiplier},{sign}: constant clock increment',
            all(dyadic[j + 1] - dyadic[j] == depth + gap for j in range(12)),
        )


def shifted_rank_checks(checker: Checker) -> None:
    """Test the rank bridge on nonconvex depths and after a constant prefix."""
    fixtures = [
        ('thue_depths', [1 + (j + 2) // 3 + j.bit_count() % 2 for j in range(40)]),
        ('constant_prefix', [1 if j < 10 else j - 7 for j in range(40)]),
        ('shallow_bursts', [j // 2 + 4 if j % 2 == 0 else 1 for j in range(40)]),
    ]
    for label, depths in fixtures:
        odd, _, offsets = coordinates(depths, [1] * 39, 3, 1)
        original = [fmpz_poly([e, 3**s]) for s, e in zip(odd, offsets, strict=True)]
        start = None
        for shift in range(13):
            forms = original[shift:]
            rows = [row_product(forms, perm, 3) for perm in permutations(range(3))]
            if fmpz_mat(rows).rank() == 4:
                start = shift
                break
        checker.check(f'{label}: finite full-rank window', start is not None)
        if start is None:
            continue
        if label == 'constant_prefix':
            checker.check(f'{label}: retained nonzero origin', start == 7)
        forms = original[start:]
        previous = {}
        for n in (2, 3):
            rows = [row_product(forms, perm, n) for perm in permutations(range(n))]
            previous[n] = basis(rows, checker, f'{label},n={n}')
        for n in range(4, 8):
            rows = []
            for order, factor in (
                (n - 1, forms[2 * n - 2]),
                (n - 2, forms[2 * n - 3] ** 2),
            ):
                old = previous[order]
                for i in range(old.nrows()):
                    poly = factor * fmpz_poly(
                        [int(old[i, k]) for k in range(old.ncols())]
                    )
                    rows.append([int(poly[k]) for k in range(n + 1)])
            matrix = basis(rows, checker, f'{label},n={n}')
            checker.check(
                f'{label},n={n}: propagated rational rank', matrix.nrows() == n + 1
            )
            previous[n] = matrix


def seed_seven_checks(checker: Checker) -> None:
    """Test a positive integer with full rank but no useful nonzero value class."""
    depths, gaps = [3] + [1] * 15, [1, 2, 3] + [1] * 12
    odd, dyadic, offsets = coordinates(depths, gaps, 3, 1)
    forms = [fmpz_poly([e, 3**s]) for s, e in zip(odd, offsets, strict=True)]
    banks = [1, 7, 3] + [1] * 13
    checker.check(
        'seed seven: same original bank',
        all(3 ** odd[j] + offsets[j] == 2 ** dyadic[j] * banks[j] for j in range(16)),
    )
    normalized = [Fraction(offsets[j], 3 ** odd[j]) * 27 for j in range(5)]
    x, y, z = normalized[2:]
    kernel = x * x * y - x * x * z + x * x - 2 * x * y + y * z
    checker.check('seed seven: cubic rank witness', kernel == Fraction(173056, 243))
    for n in (3, 4, 5):
        perms = list(permutations(range(n)))
        rows = [row_product(forms, perm, n) for perm in perms]
        precision = min(
            sum(dyadic[i + j] for i, j in enumerate(perm)) for perm in perms
        )
        matrix = basis(rows, checker, f'seed seven,n={n}')
        if not checker.check(f'seed seven,n={n}: full rank', matrix.nrows() == n + 1):
            continue
        exponent = valuation(quotient_exponent(matrix), 2)
        saturation_rows = [
            [int(matrix[i, j]) for j in range(n + 1)] for i in range(n + 1)
        ]
        saturation_rows += [
            [2**exponent if i == j else 0 for j in range(n + 1)] for i in range(n + 1)
        ]
        saturated = basis(saturation_rows, checker, f'seed seven saturated,n={n}')
        reduced, transform = saturated.lll(transform=True)
        checker.check(
            f'seed seven,n={n}: exact reduction', transform * saturated == reduced
        )
        checker.check(
            f'seed seven,n={n}: unimodular reduction', abs(int(transform.det())) == 1
        )
        nonzero_class = False
        for i in range(n + 1):
            row = [int(reduced[i, j]) for j in range(n + 1)]
            content = gcd(*row)
            primitive = [c // content for c in row]
            margin = (
                precision
                - valuation(content, 2)
                - sum(abs(c) for c in primitive).bit_length()
            )
            value = sum(row)
            checker.check(
                f'seed seven,n={n},row={i}: precision', value % 2**precision == 0
            )
            checker.check(
                f'seed seven,n={n},row={i}: integer root ceiling',
                margin <= 0 or sum(primitive) == 0,
            )
            if value % 2 ** (precision + 1):
                nonzero_class = True
                checker.check(
                    f'seed seven,n={n},row={i}: nonzero coset ceiling', margin <= -1
                )
        checker.check(f'seed seven,n={n}: value class present', nonzero_class)


def main() -> int:
    """Run the exact checks with a nonvacuous failure status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    cubic_checks(checker)
    propagation_checks(checker)
    cycle_checks(checker)
    shifted_rank_checks(checker)
    seed_seven_checks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
