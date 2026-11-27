"""Check the first-confluent reduction with X formal over finite fields."""

from __future__ import annotations

from math import gcd

from flint import nmod_mat, nmod_poly

from tools import Checker, evidence_parser


def order(q: int, p: int) -> int:
    """Return the multiplicative order of a nonzero field element."""
    value = q
    for m in range(1, p):
        if value == 1:
            return m
        value = value * q % p
    raise ValueError('nonzero field element required')


def moments(
    count: int, q: int, p: int, d: int, eta: int
) -> tuple[list[int], list[int], list[int], list[int]]:
    """Return the affine coefficients and their q-derivatives."""
    aa, bb, da, db = [1], [-eta % p], [0], [0]
    for j in range(1, count):
        exponent = d + (j + 2) // 3
        power = pow(q, exponent, p)
        derivative = exponent * pow(q, exponent - 1, p) % p
        da.append((derivative * aa[-1] + power * da[-1]) % p)
        db.append((derivative * bb[-1] + power * db[-1]) % p)
        aa.append(power * aa[-1] % p)
        bb.append((power * bb[-1] - eta * pow(2, j, p)) % p)
    return aa, bb, da, db


def determinant(
    rows: list[list[nmod_poly]], p: int, checker: Checker, label: str
) -> nmod_poly:
    """Compute a polynomial determinant, checking all Bareiss divisions."""
    matrix = [row[:] for row in rows]
    size, sign = len(rows), 1
    previous = nmod_poly([1], p)
    for k in range(size - 1):
        if not matrix[k][k]:
            pivot = next((i for i in range(k + 1, size) if matrix[i][k]), None)
            if pivot is None:
                return nmod_poly([], p)
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            sign = -sign
        exact = True
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = matrix[k][k] * matrix[i][j] - matrix[i][k] * matrix[k][j]
                quotient, remainder = divmod(numerator, previous)
                exact = exact and not remainder
                if remainder:
                    checker.check(f'{label}: exact Bareiss division', False)
                    raise ValueError('inexact polynomial elimination')
                matrix[i][j] = quotient
        checker.check(f'{label},column={k}: all divisions exact', exact)
        previous = matrix[k][k]
        for i in range(k + 1, size):
            matrix[i][k] = nmod_poly([], p)
    return sign * matrix[-1][-1]


def minor(q: int, p: int, k: int, d: int = 1) -> int:
    """Evaluate the small homogeneous Hankel minor."""
    if not k:
        return 1
    aa, _, _, _ = moments(2 * k - 1, q, p, d, 1)
    return int(nmod_mat([[aa[i + j] for j in range(k)] for i in range(k)], p).det())


def fixture(p: int, q: int, k: int, d: int, eta: int, checker: Checker) -> None:
    """Check the theorem's hypotheses and formal determinant in one fixture."""
    m = order(q, p)
    h = 3 * m
    epsilon = (-1) ** (m + 1) % p
    z = pow(2, h, p)
    label = f'p={p},q={q},k={k},d={d},eta={eta}'
    valid = z != epsilon and m % p != 0 and 0 <= k <= h
    checker.check(f'{label}: nonresonant first-window hypotheses', valid)
    if not valid:
        raise ValueError('invalid first-window fixture')
    n = 2 * h + k
    aa, bb, da, db = moments(2 * n - 1, q, p, d, eta)
    gg = [-eta * value % p for value in bb]
    b0 = (gg[h] - epsilon) * pow(z - epsilon, -1, p) % p
    kappa = (1 - b0) % p
    particular = [
        (gg[j] - kappa * aa[j]) * pow(pow(2, j, p), -1, p) % p for j in range(h)
    ]
    x = nmod_poly([0, 1], p)
    homogeneous_support = nmod_poly(aa[:h], p).gcd(x**h - epsilon).degree() == 0
    particular_support = nmod_poly(particular, p).gcd(x**h - 1).degree() == 0
    checker.check(f'{label}: full homogeneous support', homogeneous_support)
    checker.check(f'{label}: full particular support', particular_support)
    if not homogeneous_support or not particular_support:
        raise ValueError('fixture does not have full Fourier support')
    checker.check(f'{label}: homogeneous monodromy', aa[h] == epsilon)

    def annihilate(values: list[int], j: int) -> int:
        return (
            values[j] - (epsilon + z) * values[j - h] + epsilon * z * values[j - 2 * h]
        ) % p

    checker.check(
        f'{label}: fixed operator annihilates both zero-order coefficients',
        all(
            annihilate(aa, j) == annihilate(bb, j) == 0 for j in range(2 * h, 2 * n - 1)
        ),
    )
    rows = [
        [
            nmod_poly(
                [bb[i + j], aa[i + j]]
                if i < 2 * h
                else [annihilate(db, i + j), annihilate(da, i + j)],
                p,
            )
            for j in range(n)
        ]
        for i in range(n)
    ]
    value = determinant(rows, p, checker, label)
    small = minor(q, p, k, d)
    checker.check(f'{label}: exact zero equivalence', bool(value) == bool(small))
    if small:
        factor = (x - eta * kappa) ** (h + k)
        quotient, remainder = divmod(value, factor)
        checker.check(
            f'{label}: prescribed root and exact multiplicity',
            not remainder and quotient.degree() == 0 and bool(quotient),
        )
    print(f'{label}: L_k={small}, determinant degree={value.degree()}', flush=True)


def support_polynomial(x: int) -> int:
    """Evaluate the explicit zero-order support polynomial of L3051."""
    j0 = 162 * x**6 + 162 * x**5 + 162 * x**4 + x**3 + 3 * x**2 + 3 * x + 1
    j1 = x**6 + 165 * x**4 + 162 * x**3 + 165 * x**2 + 1
    j2 = x**6 + 3 * x**5 + 3 * x**4 + x**3 + 162 * x**2 + 162 * x + 162

    def q3(t: int) -> int:
        return t**6 - 21 * t**5 + 150 * t**4 + 101 * t**3 + 150 * t**2 - 21 * t + 1

    return j0 * j1 * j2 * q3(x) * q3(x * x)


def main() -> int:
    """Run the fixed first-window and control fixtures."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check(
        'm=7 zero-order support gcd is one',
        gcd(3**7 - 2**7, support_polynomial(128)) == 1,
    )
    checker.check('m=7 cyclotomic value', 3**7 - 2**7 == 29 * 71)
    roots = [pow(16, k, 29) for k in range(1, 7)]
    checker.check('ordered primitive roots', roots == [16, 24, 7, 25, 23, 20])
    checker.check(
        'selected-root small-minor defect',
        [minor(q, 29, 7) == 0 for q in roots]
        == [True, False, False, False, False, False],
    )
    checker.check('multiplier-three comparison at 71', minor(37, 71, 7) != 0)
    for q in roots:
        fixture(29, q, 7, 1, 1, checker)
    for k in (0, 2, 3, 4, 9):
        fixture(29, 16, k, 1, 1, checker)
    for k in (4, 7, 14, 15):
        fixture(71, 37, k, 1, 1, checker)
    fixture(29, 16, 4, 2, -1, checker)
    fixture(29, 16, 7, 1, -1, checker)
    for k in (0, 2, 3, 4, 9):
        fixture(13, 5 * pow(2, -1, 13) % 13, k, 1, 1, checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
