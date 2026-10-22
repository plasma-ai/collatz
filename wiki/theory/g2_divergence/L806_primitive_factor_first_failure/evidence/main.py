"""Check the finite interfaces of primitive-factor first-failure exclusion.

Exact checks cover primitive integer factor extraction, a factor larger
than its multiple, relation positions and lengths, the even-tail t=7
endpoint, and an actual zero at t=8 when the guard is dropped. Reconstruct
the literal L805 signs and check its entire long zero interval and first
discrepancy. Its modular ranks, collision scan and old quotient lower bound
are not replayed or certified here. No infinite occurrence is tested.

Input: L805_long_prefix_first_failure_selector/evidence/assets/window.json.
Dependencies: standard Python, python-flint (one thread), and tools.Checker
and evidence_parser. There are no other runtime imports or file writes.
Run from the repository root: uv run --no-sync python <this file> [--quick]
Expected runtime: a few seconds. Both modes have identical coverage.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
INPUT = (
    HERE.parents[1]
    / 'L805_long_prefix_first_failure_selector/evidence/assets/window.json'
)
ALPHA = Fraction(128, 243)
X = fmpz_poly([0, 1])
C = 243 * X - 128


def require(condition: bool, message: str) -> None:
    """Keep mathematical guards active under Python -O."""
    if not condition:
        raise ArithmeticError(message)


def height(poly: fmpz_poly) -> int:
    """Coefficient supremum norm."""
    return max((abs(int(c)) for c in poly.coeffs()), default=0)


def weight(poly: fmpz_poly) -> int:
    """Coefficient one-norm."""
    return sum(abs(int(c)) for c in poly.coeffs())


def value(poly: fmpz_poly) -> Fraction:
    """Exact rational evaluation."""
    result = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        result = result * ALPHA + int(coefficient)
    return result


def valuation2(number: int) -> int:
    """Finite 2-adic valuation of a nonzero integer."""
    require(number != 0, 'nonzero valuation input')
    number = abs(number)
    return (number & -number).bit_length() - 1


def factor_check(g: fmpz_poly, q: fmpz_poly, r: int) -> None:
    """Check the exact input and squared factor inequality on supplied data."""
    require(r >= 2 and q != 0, 'factor domain')
    require(g.content() == 1 and 1 <= g.degree() <= r + 1, 'primitive factor')
    require(g[0] != 0 and g(1) == 0, 'factor endpoints')
    quotient, remainder = divmod(q, g)
    require(quotient != 0 and remainder == 0, 'integer factor identity')
    require(q.degree() <= 2 * r, 'short multiple degree')
    squared_norm = sum(int(c) ** 2 for c in q.coeffs())
    require(weight(g) ** 2 <= 4 ** g.degree() * squared_norm, 'factor one-norm')
    require(
        weight(g) ** 2 <= 4 ** (r + 1) * (2 * r + 1) * height(q) ** 2,
        'specialized squared factor bound',
    )


def prefix_check(a: list[int], g: fmpz_poly, r: int, n: int) -> tuple[int, int]:
    """Check the complete relation and the exact first failure."""
    require(len(a) > n and all(c in (-1, 1) for c in a), 'sign domain')
    require(n >= 3 * r + 1, 'long exact prefix')
    product = g * fmpz_poly(a)
    require(all(product[j] == 0 for j in range(r + 2, n)), 'every prefix zero')
    delta = int(product[n])
    require(delta != 0, 'first later failure')
    length = n - r - 2
    terms = [(r + 2 - k, int(g[k])) for k in range(g.degree() + 1) if g[k]]
    require(min(i for i, _ in terms) >= 1, 'relation positions positive')
    require(max(i for i, _ in terms) == r + 2, 'relation last position')
    # Sparse direct convolution keeps the retained large check linear in r.
    for j in range(length + 1):
        actual = sum(c * a[i + j] for i, c in terms)
        require(actual == product[r + 2 + j], 'shifted relation equals convolution')
        require(actual % 2 == 0, 'even discrepancy tail')
    return length, delta


def rational_control(g: fmpz_poly, r: int, expected_t: int) -> bool:
    """Use an exact rational sign source with one flipped coefficient."""
    n = 3 * r + 1
    a = [1] * (n + g.degree() + 2)
    a[n] = -1
    factor_check(g, g, r)
    length, delta = prefix_check(a, g, r, n)
    t = valuation2(delta)
    require(t == expected_t, 'first-discrepancy valuation')
    rational = 1 / (1 - ALPHA) - 2 * ALPHA**n
    u, v = rational.numerator, rational.denominator
    total = 0
    for k in range(g.degree() + 1):
        position = r + 2 - k
        tail = 1 / (1 - ALPHA) - 2 * ALPHA ** (n - position)
        peeled = v * tail
        require(peeled.denominator == 1, 'every used peel is integral')
        total += int(g[k]) * peeled.numerator
    exact = -2 * v * ALPHA**length * value(g)
    require(exact.denominator == 1 and total == exact.numerator, 'exact peel sum')
    if t <= 7:
        require(total != 0, 'unique least valuation gives a nonzero sum')
        require(valuation2(total) == valuation2(v) + 7 * length + t, 'exact valuation')
        rational_size = abs(u) + Fraction(243, 115) * abs(v)
        require(
            2 ** (7 * length + t)
            < weight(g) * Fraction(243, 128) ** (r + 2) * rational_size,
            'finite rational-value inequality',
        )
        require(
            rational_size**2 * (2 * r + 1) * height(g) ** 2 > 2 ** (24 * r - 18),
            'squared coarse rational-value lower bound',
        )
    return total != 0


def main() -> int:
    """Run finite checks without turning them into an occurrence theorem."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        factor = (1 - X) * (1 - X + X**2)
        multiple = factor * (1 + X)
        factor_check(factor, multiple, 2)
        require(height(factor) == 2 and height(multiple) == 1, 'factor growth control')
        for scale in (1, 3, 17):
            factor_check(factor, scale * multiple, 2)
        checker.check(
            'primitive factor, integral quotient and cancellation controls', True
        )

        require(rational_control(1 - X, 2, 1), 'ordinary first failure')
        require(rational_control((1 - X) * (64 + X), 8, 7), 't=7 parity endpoint')
        require(not rational_control(C * (1 - X), 10, 8), 'actual cancellation at t=8')
        checker.check('exact rational peels, t=7 endpoint and t=8 zero control', True)

        # A large primitive weight can fail L805's T16 test while the present
        # first-discrepancy certificate succeeds. This is a source control,
        # not a qualifying low-collision window or an infinite exclusion.
        g = (1 - X) ** 17
        r, n = 20, 61
        a = [1] * (n + 19)
        a[n] = -1
        factor_check(g, g, r)
        _, delta = prefix_check(a, g, r, n)
        product = g * fmpz_poly(a)
        d0, d1 = abs(int(product[n])) // 2, abs(int(product[n + 1])) // 2
        require(weight(g) > 16 and d0 == 1 and d1 == 17, 'different tail budget')
        require(d1 > 16 - d0 and valuation2(delta) == 1, 'T16 fails while t test holds')
        checker.check(
            'first-discrepancy certificate does not require the T16 tail bound', True
        )

        record = json.loads(INPUT.read_text())
        r, n, a, channels = (
            record['base_r'],
            record['defect_index'],
            record['a'],
            record['channels'],
        )
        require((r, n, len(a)) == (8192, 24577, 36865), 'retained finite domain')
        require([len(c) for c in channels] == [509] * 15 + [4], 'channel lengths')
        rebuilt = [1, 1] + [
            channels[(j - 2) % 16][((j - 2) // 16) % len(channels[(j - 2) % 16])]
            for j in range(2, len(a))
        ]
        rebuilt[n] *= -1
        require(rebuilt == a, 'literal source reconstructed')
        g = (1 - X**8144) * (1 + X**16 + X**32 + X**48)
        factor_check(g, g, r)
        length, delta = prefix_check(a, g, r, n)
        require(
            (g.degree(), height(g), weight(g), length, delta) == (8192, 1, 8, 16383, 2),
            'retained complete first-failure interface',
        )
        require(valuation2(delta) == 1, 'retained noncancellation certificate')
        checker.check('retained literal prefix, short factor and first failure', True)
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
