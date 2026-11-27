"""Exact finite checks of the mixed-grid supplier; the proof is separate.

Run from the repository root with ``uv run --no-sync python <this file>``.
Uses the installed python-flint and tools.Checker; no external inputs.
"""

from __future__ import annotations

from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser


def phi(j: int) -> int:
    """Return the phase clock, including its extension to negative indices."""
    b, s = divmod(j, 3)
    return 3 * b * (b + 1) // 2 + s * (b + 1)


def vp(value: int, prime: int) -> int:
    """Return the exact valuation of a nonzero integer."""
    value = abs(int(value))
    if value == 0:
        raise ValueError('valuation of zero requires a separate branch')
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def qbound(n: int, d: int) -> int:
    """Evaluate the finite lower q-content bound."""
    cost = -n * (3 * d * (d + 1) // 2)
    for j in range(n):
        level = min(j // 3, (n - 1 + 2 * j) // 12)
        cost += level * (n - 1 + 2 * j + 3 * d) - 6 * level * level
    return max(0, cost)


def raw_value(n: int, d: int) -> int:
    """Evaluate the proposed exact valuation of the rational Z pencil."""
    weights = sum(r - 1 + d * r + phi(r) for r in range(1, n + 1))
    vandermonde = sum((n - r) * r for r in range(1, n + 1))
    middle = sum(i * (n - i) // 3 for i in range(n))
    return weights + vandermonde + middle + 2 * n * n - n


def residue(a: int, d: int, eta: int, precision: int) -> tuple[int, int]:
    """Sum the compatible series and return its first omitted valuation."""
    modulus = 1 << precision
    value, j = 0, 0
    while j + d * j + phi(j) < precision:
        power = d * j + phi(j)
        value -= eta * pow(2, j + power, modulus) * pow(a, -power - d, modulus)
        value %= modulus
        j += 1
    return value, j + d * j + phi(j)


def pencil(
    n: int, a: int, d: int, eta: int
) -> tuple[list[int], int, int, fmpq_poly, fmpq_mat, fmpq_mat]:
    """Construct the complete rational determinant and its primitive coefficients."""
    q = fmpq(a, 2)
    aa, bb = [fmpq(-(a**d))], [fmpq(-eta)]
    for j in range(1, 4 * (n - 1) + 1):
        ratio = q ** (d + (j + 2) // 3)
        aa.append(aa[-1] * ratio)
        bb.append(bb[-1] * ratio - eta * 2**j)
    am = fmpq_mat([[aa[i + 3 * j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[i + 3 * j] for j in range(n)] for i in range(n)])
    determinant = am.det()
    if not determinant:
        raise ValueError('the leading Vandermonde vanished')
    polynomial = (-am.solve(bm)).charpoly() * determinant
    denominator = lcm(*(int(c.denominator) for c in polynomial))
    coefficients = [int(c * denominator) for c in polynomial]
    content = gcd(*coefficients)
    primitive = [c // content for c in coefficients]
    return primitive, content, denominator, polynomial, am, bm


def check_pencils(checker: Checker) -> None:
    """Check full primitive contents and independent dyadic evaluations."""
    fixtures = {
        6: (411, 314),
        9: (1224, 963),
        12: (2694, 2183),
        15: (5010, 4126),
        18: (8361, 6983),
    }
    for a, d, eta in ((3, 1, 1), (3, 2, 1), (3, 1, -1), (5, 1, 1)):
        orders = range(3, 19 if (a, d, eta) == (3, 1, 1) else 13, 3)
        for n in orders:
            cs, content, denominator, polynomial, am, bm = pencil(n, a, d, eta)
            tag = f'a={a},d={d},eta={eta},n={n}'
            checker.check(f'{tag}: degree', len(cs) == n + 1 and cs[-1] != 0)
            checker.check(f'{tag}: primitive', gcd(*cs) == 1)
            checker.check(
                f'{tag}: determinant at -1', polynomial(-1) == (bm - am).det()
            )
            checker.check(
                f'{tag}: determinant at 2', polynomial(2) == (bm + 2 * am).det()
            )
            checker.check(
                f'{tag}: dyadic denominator', denominator == 2 ** vp(denominator, 2)
            )
            expected = raw_value(n, d) + vp(denominator, 2) - vp(content, 2)
            precision = expected + 32
            rho, first_omitted = residue(a, d, eta, precision)
            checker.check(f'{tag}: tail precision', first_omitted >= precision)
            modulus = 1 << precision
            value = 0
            for coefficient in reversed(cs):
                value = (value * rho + coefficient) % modulus
            nonzero = checker.check(f'{tag}: nonzero value', value != 0)
            if nonzero:
                actual = vp(value, 2)
                checker.check(f'{tag}: exact raw formula', actual == expected)
                height = sum(abs(c) for c in cs).bit_length()
                if (a, d, eta) == (3, 1, 1) and n in fixtures:
                    checker.check(
                        f'{tag}: finite fixture', (actual, height) == fixtures[n]
                    )
            checker.check(
                f'{tag}: sufficient odd divisor', content % (a ** qbound(n, d)) == 0
            )


def monomial(power: int, coefficient: int = 1) -> fmpz_poly:
    """Construct one integer polynomial monomial."""
    return fmpz_poly([0] * power + [coefficient])


def operator(level: int) -> list[fmpz_poly]:
    """Multiply the exact formal column operators."""
    out = [fmpz_poly([1])]
    for k in range(level):
        for s in range(3):
            factor = monomial(3 * k + s, -8)
            extended = [fmpz_poly()] + [entry * factor for entry in out]
            out = [
                (out[j] if j < len(out) else fmpz_poly()) + extended[j]
                for j in range(len(extended))
            ]
    return out


def apply_operator(
    coefficients: list[fmpz_poly], sequence: list[fmpz_poly], j: int
) -> fmpz_poly:
    """Apply a polynomial in the index-three backward shift."""
    return sum(
        (
            coefficient * sequence[j - 3 * e]
            for e, coefficient in enumerate(coefficients)
        ),
        fmpz_poly(),
    )


def order(polynomial: fmpz_poly) -> int | None:
    """Return its q-order, using None for the zero polynomial."""
    return next((i for i, c in enumerate(polynomial.coeffs()) if c), None)


def check_operators(checker: Checker) -> None:
    """Test the recurrence on both formal X coefficients, with phases varied."""
    scaled_negative = [
        monomial(6),
        -8 * (monomial(3) + monomial(4) + monomial(5)),
        64 * (monomial(1) + monomial(2) + monomial(3)),
        fmpz_poly([-512]),
    ]
    for d in (1, 2):
        homogeneous, particular = [fmpz_poly([1])], [fmpz_poly([-1])]
        for j in range(1, 43):
            factor = monomial(d + (j + 2) // 3)
            homogeneous.append(factor * homogeneous[-1])
            particular.append(factor * particular[-1] - 2**j)
        for level in range(1, 5):
            current, previous = operator(level), operator(level - 1)
            for j in range(9 * level + 3, 9 * level + 6):
                for component, sequence in enumerate((homogeneous, particular)):
                    transformed = apply_operator(current, sequence, j)
                    lhs = monomial(6) * transformed
                    rhs = monomial(j + 3 * d) * sum(
                        (
                            coefficient
                            * apply_operator(previous, sequence, j - 3 - 3 * e)
                            for e, coefficient in enumerate(scaled_negative)
                        ),
                        fmpz_poly(),
                    )
                    tag = f'd={d},level={level},j={j},component={component}'
                    checker.check(f'{tag}: exact column recurrence', lhs == rhs)
                    bound = (
                        level * j
                        - 6 * level * level
                        + 3 * d * level
                        - 3 * d * (d + 1) // 2
                    )
                    valuation = order(transformed)
                    checker.check(
                        f'{tag}: q-order bound', valuation is None or valuation >= bound
                    )
        phase_ok = all(
            d * (s + r) + phi(s + r) - d * s - phi(s) - d * r - phi(r) == s * r // 3
            for s in range(3)
            for r in range(1, 60)
        )
        checker.check(f'd={d}: tail phase identity', phase_ok)


def main() -> int:
    """Run the declared finite coverage and return a nonzero status on failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_operators(checker)
    check_pencils(checker)
    checker.check('positive multiplier-3 coefficient', 3**5 < 2**8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
