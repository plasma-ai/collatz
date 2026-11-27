"""Recompute odd lifts, affine slices and finite nonzero-value approximants."""

from __future__ import annotations

from itertools import permutations
from math import comb, gcd, lcm

from flint import fmpq_mat, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


def valuation(value: int) -> int:
    """Return the valuation of a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('zero valuation')
    return (value & -value).bit_length() - 1


def factorial_center(precision: int) -> int:
    """Return 1 plus the factorial-position binary series to exact precision."""
    result, factorial, j = 1, 1, 1
    while factorial < precision:
        result += 2**factorial
        j += 1
        factorial *= j
    return result


def clocks(n: int) -> tuple[list[int], list[int]]:
    """Return a strictly convex clock and its full jet exponents."""
    times = [j * (j + 1) // 2 for j in range(2 * n - 1)]
    weights = [(n - k) * times[n - k - 1] if k < n else 0 for k in range(n + 1)]
    return times, weights


def integral(matrix: fmpq_mat) -> bool:
    """Test exact integer row coordinates."""
    return all(
        matrix[i, j].denominator == 1
        for i in range(matrix.nrows())
        for j in range(matrix.ncols())
    )


def hermite(rows: list[list[int]], checker: Checker, tag: str) -> fmpz_mat:
    """Build a full row basis with checked transformations in bounded batches."""
    retained: list[list[int]] = []
    for start in range(0, len(rows), 24):
        matrix = fmpz_mat(retained + rows[start : start + 24])
        reduced, transform = matrix.hnf(transform=True)
        checker.check(
            f'{tag},batch={start}: transformation', transform * matrix == reduced
        )
        checker.check(
            f'{tag},batch={start}: unimodular', abs(int(transform.det())) == 1
        )
        retained = [
            [int(reduced[i, j]) for j in range(reduced.ncols())]
            for i in range(reduced.nrows())
            if any(reduced[i, j] for j in range(reduced.ncols()))
        ]
    return fmpz_mat(retained)


def lattice_fixture(
    n: int,
    rho: int,
    checker: Checker,
    tag: str,
    rational: tuple[int, int] | None = None,
) -> tuple[fmpz_mat, int]:
    """Compare the complete product lattice with its integer dyadic module."""
    times, weights = clocks(n)
    forms = [fmpz_poly([2**t - rho % 2 ** (t + 1), 1]) for t in times]
    for j, t in enumerate(times):
        checker.check(
            f'{tag},form={j}: exact input valuation',
            (rho + int(forms[j][0])) % 2 ** (t + 1) == 2**t,
        )
        if rational is not None:
            a, b = rational
            checker.check(
                f'{tag},form={j}: rational input valuation',
                valuation(a + b * int(forms[j][0])) == t,
            )
    rows = []
    for perm in permutations(range(n)):
        polynomial = fmpz_poly(1)
        for i, j in enumerate(perm):
            polynomial *= forms[i + j]
        rows.append([int(polynomial[k]) for k in range(n + 1)])
    original = hermite(rows, checker, tag)
    checker.check(f'{tag}: full rank', original.nrows() == n + 1)
    checker.check(
        f'{tag}: exact dyadic index', valuation(int(original.det())) == sum(weights)
    )
    modulus = 2 ** weights[0]
    jet_rows = [
        [
            (2 ** weights[k] * comb(k, j) * pow(-rho, k - j, modulus)) % modulus
            if j <= k
            else 0
            for j in range(n + 1)
        ]
        for k in range(n + 1)
    ]
    jet_rows[0][0] = modulus
    model = fmpz_mat(jet_rows).hnf()
    checker.check(f'{tag}: model index', abs(int(model.det())) == 2 ** sum(weights))
    coordinates = fmpq_mat(model) * fmpq_mat(original).inv()
    lift = lcm(
        *(
            int(coordinates[i, j].denominator)
            for i in range(n + 1)
            for j in range(n + 1)
        )
    )
    checker.check(f'{tag}: odd lift', lift % 2 == 1)
    checker.check(f'{tag}: actual membership', integral(coordinates * lift))
    h = weights[0] - weights[1]
    affine_rows = [
        [2 ** weights[0], 0] + [0] * (n - 1),
        [-(rho % 2**h) * 2 ** weights[1], 2 ** weights[1]] + [0] * (n - 1),
    ]
    inverse_model = fmpq_mat(model).inv()
    checker.check(
        f'{tag}: affine slice contained',
        integral(fmpq_mat(affine_rows) * inverse_model),
    )
    bad = [-(rho % 2 ** (h + 1)) * 2 ** (weights[1] - 1), 2 ** (weights[1] - 1)]
    bad += [0] * (n - 1)
    checker.check(
        f'{tag}: value-only candidate',
        sum(c * rho**j for j, c in enumerate(bad)) % modulus == 0,
    )
    checker.check(
        f'{tag}: first jet is necessary', not integral(fmpq_mat([bad]) * inverse_model)
    )
    reduced, transform = model.lll(transform=True)
    checker.check(f'{tag}: exact short basis', transform * model == reduced)
    checker.check(f'{tag}: short basis unimodular', abs(int(transform.det())) == 1)
    has_nonzero_class = False
    for i in range(n + 1):
        row = [int(reduced[i, j]) for j in range(n + 1)]
        content = gcd(*row)
        primitive = [c // content for c in row]
        lifted = [lift * c for c in row]
        content_lifted = gcd(*lifted)
        checker.check(
            f'{tag},row={i}: primitive unchanged',
            primitive == [c // content_lifted for c in lifted],
        )
        checker.check(
            f'{tag},row={i}: dyadic content unchanged',
            valuation(content) == valuation(content_lifted),
        )
        value = sum(c * pow(rho, j, 2 * modulus) for j, c in enumerate(row)) % (
            2 * modulus
        )
        checker.check(f'{tag},row={i}: value class', value in (0, modulus))
        has_nonzero_class = has_nonzero_class or bool(value)
        if rational is not None:
            a, b = rational
            degree = max(j for j, c in enumerate(primitive) if c)
            numerator = sum(
                c * a**j * b ** (degree - j) for j, c in enumerate(primitive)
            )
            if value:
                v = weights[0] - valuation(content)
                checker.check(f'{tag},row={i}: nonzero rational value', numerator != 0)
                checker.check(
                    f'{tag},row={i}: rational valuation', valuation(numerator) == v
                )
                checker.check(
                    f'{tag},row={i}: rational ceiling',
                    2**v <= max(abs(a), b) ** degree * sum(abs(c) for c in primitive),
                )
    checker.check(f'{tag}: nonzero class present', has_nonzero_class)
    return original, lift


def pigeonhole_checks(
    checker: Checker, fixtures: dict[int, tuple[fmpz_mat, int]]
) -> None:
    """Construct the proof's finite approximants and lift their exact value class."""
    rho = factorial_center(128)
    for r in range(1, 9):
        limit, modulus = 2**r, 2 ** (2 * r)
        seen: dict[int, tuple[int, int]] = {}
        pair = None
        for a in range(limit + 1):
            for b in range(limit + 1):
                residue = (a * rho + b) % modulus
                if residue in seen:
                    old_a, old_b = seen[residue]
                    pair = (a - old_a, b - old_b)
                    break
                seen[residue] = (a, b)
            if pair is not None:
                break
        if not checker.check(f'pigeonhole,r={r}: collision', pair is not None):
            continue
        a, b = pair
        checker.check(f'pigeonhole,r={r}: degree one', a != 0)
        content = gcd(a, b)
        a, b = a // content, b // content
        value = (a * rho + b) % 2**128
        if not checker.check(f'pigeonhole,r={r}: finite exact value', value != 0):
            continue
        v = valuation(value)
        norm = abs(a) + abs(b)
        checker.check(f'pigeonhole,r={r}: gain', 2**v >= 2 ** (r - 1) * norm)
        checker.check(f'pigeonhole,r={r}: half-valuation gain', 2 ** (v + 2) >= norm**2)
        n = 3
        while True:
            _, weights = clocks(n)
            if weights[0] - weights[1] >= v:
                break
            n += 1
        checker.check(f'pigeonhole,r={r}: order bound', (n - 2) ** 2 <= v)
        row = [b * 2 ** (weights[0] - v), a * 2 ** (weights[0] - v)] + [0] * (n - 1)
        modulus = 2 ** (weights[0] + 1)
        checker.check(
            f'pigeonhole,r={r}: exact first class',
            sum(c * pow(rho, j, modulus) for j, c in enumerate(row)) % modulus
            == modulus // 2,
        )
        checker.check(f'pigeonhole,r={r}: slope jet', row[1] % 2 ** weights[1] == 0)
        if checker.check(f'pigeonhole,r={r}: retained finite order', n in fixtures):
            original, lift = fixtures[n]
            checker.check(
                f'pigeonhole,r={r}: lifted product-span membership',
                integral(
                    fmpq_mat([[lift * c for c in row]]) * fmpq_mat(original).inv()
                ),
            )


def main() -> int:
    """Run finite checks; the infinite equivalence is proved in the claim text."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    fixtures = {}
    for n in (3, 4, 5):
        times, weights = clocks(n)
        precision = max(max(times), max(weights)) + 1
        fixtures[n] = lattice_fixture(
            n, factorial_center(precision), checker, f'factorial,n={n}'
        )
        for a, b in ((1, 1), (-1, 1), (7, 5)):
            rho = a * pow(b, -1, 2**precision) % 2**precision
            lattice_fixture(n, rho, checker, f'rational={a}/{b},n={n}', (a, b))
    pigeonhole_checks(checker, fixtures)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
