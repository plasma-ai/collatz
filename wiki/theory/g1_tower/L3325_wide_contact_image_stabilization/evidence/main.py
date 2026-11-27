"""Replay the finite integral-image tests for L3325.

Domain: 336 arbitrary rational-jet cases at three degrees, 54 normal-jet
cases at two degrees, sharp-threshold and 29 same-integer root controls.
Arithmetic: integers, fractions and FLINT.
Run from the repository root with uv run --no-sync python and this path.
Expected runtime: a few seconds, memory below 1 GiB. No quick mode.
These finite checks do not establish the universal theorem or a price bound.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, lcm

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(name: str, condition: bool) -> None:
    """Record an obligation and stop if it fails."""
    if not CHECK.check(name, condition):
        raise ArithmeticError(name)


def contact_rows(
    forward: list[Fraction], backward: list[Fraction], degree: int
) -> list[list[int]]:
    """Clear the complete forward and backward coefficient equations."""
    p, q = len(forward), len(backward)
    rows = []
    for n in range(p):
        row = [Fraction(0)] * (2 * degree + 2)
        row[degree + 1 + n] = Fraction(1)
        for j in range(n + 1):
            row[j] = forward[n - j]
        rows.append(row)
    for n in range(degree - q + 1, degree + 1):
        row = [Fraction(0)] * (2 * degree + 2)
        row[degree + 1 + n] = Fraction(1)
        for j in range(n, degree + 1):
            row[j] = backward[j - n]
        rows.append(row)
    result = []
    for row in rows:
        denominator = lcm(*(x.denominator for x in row))
        values = [int(x * denominator) for x in row]
        common = gcd(*values)
        result.append([x // common for x in values])
    return result


def integral_kernel(rows: list[list[int]]) -> list[list[int]]:
    """Obtain the saturated integer kernel from a unimodular transformation."""
    matrix = fmpz_mat(rows).transpose()
    normal, transform = matrix.hnf(transform=True)
    require('integer Hermite identity', transform * matrix == normal)
    require('Hermite transformation unimodular', abs(int(transform.det())) == 1)
    basis = [
        [int(transform[i, j]) for j in range(matrix.nrows())]
        for i in range(matrix.nrows())
        if not any(normal[i, j] for j in range(matrix.ncols()))
    ]
    require(
        'every kernel vector satisfies every complete contact',
        all(sum(x * y for x, y in zip(v, row)) == 0 for v in basis for row in rows),
    )
    return basis


def evaluate(
    vector: list[int], degree: int, numerator: int, denominator: int
) -> list[int]:
    """Evaluate both polynomials with full degree denominator clearing."""
    weights = [numerator**j * denominator ** (degree - j) for j in range(degree + 1)]
    return [
        sum(vector[j] * weights[j] for j in range(degree + 1)),
        sum(vector[degree + 1 + j] * weights[j] for j in range(degree + 1)),
    ]


def image_basis(
    forward: list[Fraction],
    backward: list[Fraction],
    degree: int,
    numerator: int,
    denominator: int,
) -> list[list[int]]:
    """Return a Hermite basis for the entire evaluated integer image."""
    rows = contact_rows(forward, backward, degree)
    basis = integral_kernel(rows)
    images = [evaluate(v, degree, numerator, denominator) for v in basis]
    normal = fmpz_mat(images).hnf()
    result = [
        [int(normal[i, j]) for j in range(2)]
        for i in range(normal.nrows())
        if any(normal[i, j] for j in range(2))
    ]
    return result


def index(basis: list[list[int]]) -> int:
    """Compute the index of a rank-two image."""
    require('image has rank two', len(basis) == 2)
    return abs(basis[0][0] * basis[1][1] - basis[0][1] * basis[1][0])


def bezout(a: int, b: int) -> tuple[int, int]:
    """Find signed Bezout coefficients for the coprime inputs."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    sign = 1 if old_r > 0 else -1
    return sign * old_s, sign * old_t


def normal_contacts() -> None:
    """Check the sharper threshold and roots with the normal constants."""
    seed, cases = 1729, 0
    for p, q in ((1, 1), (1, 4), (2, 3), (3, 2), (4, 4), (5, 6)):
        for a, b in ((8, 9), (5, 4), (-4, 9)):
            for t in (2, 3, 6):
                jets = []
                for _ in range(p + q):
                    seed = (1103515245 * seed + 12345) % (1 << 31)
                    jets.append(
                        Fraction(seed % 29 - 14, (2, 3, 5, 7)[(seed // 29) % 4])
                    )
                forward, backward = jets[:p], jets[p:]
                forward[0], backward[0] = Fraction(0), Fraction(1, t)
                basis = image_basis(forward, backward, p + q - 1, a, b)
                require('normal image exact index', index(basis) == abs(a) ** p * b**q)
                require(
                    'normal image stabilizes one degree earlier',
                    basis == image_basis(forward, backward, p + q, a, b),
                )
                cases += 1
    require('declared normal-jet domain complete', cases == 54)

    a, b = 8, 9
    for root in (1, 7):
        for p, q in ((1, 1), (2, 3), (4, 4), (5, 6)):
            degree = p + q - 1
            polynomial_a = [a * (1 - 2 * root), 2 * root * b] + [0] * (degree - 1)
            polynomial_b = [0, -root * b] + [0] * (degree - 1)
            c = Fraction(root * b, a * (1 - 2 * root))
            forward = [Fraction(0)] + [c * (-2 * c) ** (k - 1) for k in range(1, p)]
            backward = [
                Fraction(1, 2) * (-Fraction(a * (1 - 2 * root), 2 * root * b)) ** k
                for k in range(q)
            ]
            vector = polynomial_a + polynomial_b
            require(
                'normal root lift satisfies every complete contact',
                all(
                    sum(x * y for x, y in zip(vector, row)) == 0
                    for row in contact_rows(forward, backward, degree)
                ),
            )
            u, v = evaluate(vector, degree, a, b)
            common = gcd(u, v)
            require('normal same-integer root retained', u != 0 and u * root + v == 0)
            require(
                'normal primitive root pair', (u // common, v // common) == (1, -root)
            )
    print('Checked 54 normal-jet cases and eight normal-constant root controls.')


def main() -> int:
    """Run every declared exact finite check."""
    evidence_parser(__doc__, quick=False).parse_args()
    seed = 20261028
    cases = 0
    contact_pairs = ((1, 1), (1, 3), (2, 2), (2, 3), (3, 2), (3, 4), (4, 3), (5, 5))
    evaluations = ((2, 3), (8, 9), (5, 4), (-4, 9), (1, 1), (-1, 2), (4, 1))
    for p, q in contact_pairs:
        for a, b in evaluations:
            for _ in range(6):
                jets = []
                for _ in range(p + q):
                    seed = (1103515245 * seed + 12345) % (1 << 31)
                    numerator = seed % 37 - 18
                    denominator = (2, 3, 5, 7, 18, 27)[(seed // 37) % 6]
                    jets.append(Fraction(numerator, denominator))
                forward, backward = jets[:p], jets[p:]
                basis = image_basis(forward, backward, p + q, a, b)
                require('exact wide image index', index(basis) == abs(a) ** p * b**q)
                for extra in (1, 2):
                    later = image_basis(forward, backward, p + q + extra, a, b)
                    require('complete integral image stabilizes', later == basis)
                cases += 1
    require('declared jet domain complete', cases == 336)
    print(f'Checked {cases} unrelated rational jets at {3 * cases} degrees.')

    zero = [Fraction(0)]
    narrow = image_basis(zero, zero, 1, 2, 3)
    require('shorter universal threshold has rank-one counterexample', len(narrow) == 1)
    require(
        'counterexample wide image index', index(image_basis(zero, zero, 2, 2, 3)) == 6
    )

    for a, b in evaluations:
        r, s = bezout(b, a)
        require('Bezout identity', r * b + s * a == 1)
        for root in (1, 7, -1):
            degree = 4
            polynomial = [
                comb(degree, j) * r ** (degree - j) * s**j for j in range(degree + 1)
            ]
            vector = polynomial + [-root * x for x in polynomial]
            rows = contact_rows(
                [Fraction(root), Fraction(0)], [Fraction(root), Fraction(0)], degree
            )
            require(
                'root lift retains both complete contacts',
                all(sum(x * y for x, y in zip(vector, row)) == 0 for row in rows),
            )
            require(
                'root image retained at the same integer',
                evaluate(vector, degree, a, b) == [1, -root],
            )
    print('Checked the sharp threshold and 21 same-integer root controls.')
    normal_contacts()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
