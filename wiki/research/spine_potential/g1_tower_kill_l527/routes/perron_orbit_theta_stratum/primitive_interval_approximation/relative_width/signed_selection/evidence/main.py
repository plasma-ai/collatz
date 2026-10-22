"""Exact controls for signed coefficient selection and binomial rows.

Run from the repository root with the repository Python environment.
Default and --quick have identical coverage and write nothing. Arithmetic
is integral or rational, using python-flint for polynomial operations.

The inputs are one retained 64-bit word and its complete successful row;
specified constant, delayed-pulse and three-run words; a deterministic
binary de Bruijn construction at the actual n=11 scale; and three
continuous-ratio controls, explicitly outside the binary class. The
counting inequalities do not construct their enormous coefficient windows.

Expected runtime is a few seconds. No recurrence census, optimizer,
root search, or universal selection test is performed. The unbounded
arguments are the written proofs, not these finite controls.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
Z = fmpz_poly([0, 1])


def coefficients(poly: fmpz_poly) -> list[int]:
    """Read increasing-degree integer coefficients."""
    return [int(value) for value in poly.coeffs()]


def evaluate(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Use exact rational Horner evaluation."""
    result = Fraction(0)
    for value in reversed(coefficients(poly)):
        result = result * point + value
    return result


def norm(poly: fmpz_poly) -> Fraction:
    """Return the literal weighted coefficient norm."""
    return sum(
        (Fraction(abs(value), 1 << j) for j, value in enumerate(coefficients(poly))),
        Fraction(0),
    )


def height(*polys: fmpz_poly) -> int:
    """Return joint coefficient height."""
    return max(abs(value) for poly in polys for value in coefficients(poly))


def contact(p: fmpz_poly, q: fmpz_poly, c: list[Fraction], order: int) -> bool:
    """Check contact directly, also for the explicitly rational control."""
    return all(
        sum(Fraction(int(q[j])) * c[n - j] for j in range(min(n, q.degree()) + 1))
        == int(p[n])
        for n in range(order)
    )


def escapes(q: fmpz_poly, point: Fraction, order: int) -> bool:
    """Check the strict relative inequality in its own units."""
    return abs(evaluate(q, point)) > norm(q) * (2 * point) ** order / (1 - 2 * point)


def series(p: fmpz_poly, q: fmpz_poly, count: int) -> list[Fraction]:
    """Expand a rational function with a nonzero denominator constant."""
    result: list[Fraction] = []
    for n in range(count):
        value = Fraction(int(p[n]))
        for j in range(1, min(n, q.degree()) + 1):
            value -= int(q[j]) * result[n - j]
        result.append(value / int(q[0]))
    return result


def retained_signed_row(checks: Checker) -> None:
    """Verify the successful row, not the optimizer that discovered it."""
    data = json.loads((ASSETS / 'signed_cone_row.json').read_text())
    order, degree = data['M'], data['L']
    den, x = data['D'], data['x']
    bits = data['bits']
    checks.check(
        'signed row: exact finite domain',
        (order, degree, data['d'], den, x) == (64, 40, 10, 59049, 8192)
        and len(bits) == order
        and set(bits) <= {'0', '1'},
    )
    c = [Fraction(1)]
    for bit in bits[:-1]:
        c.append(c[-1] * (1 << int(bit)))
    p, q = fmpz_poly(data['P']), fmpz_poly(data['Q'])
    checks.check(
        'signed row: degrees, contact and primitive gcd',
        max(p.degree(), q.degree()) <= degree
        and contact(p, q, c, order)
        and gcd(int(p.content()), int(q.content())) == 1
        and p.gcd(q).degree() == 0,
    )
    tail_ratio = (norm(q) - abs(int(q[0]))) / int(q[0])
    checks.check(
        'signed row: exact constant dominance',
        q[0] > 0
        and tail_ratio == Fraction(64493876331256643, 17103860523187863552)
        and tail_ratio < Fraction(1, 32),
    )
    checks.check(
        'signed row: literal height and full-interval endpoint',
        height(p, q) < 1 << 72
        and height(p, q) < den ** (order // 4)
        and escapes(q, Fraction(x, den), order)
        and escapes(q, Fraction(1, 4), order)
        and evaluate(q, Fraction(1, 4)) / norm(q) >= Fraction(31, 33),
    )
    scale = int(c[degree + 1])
    w = [int(c[degree + 1 - j]) * int(q[j]) for j in range(degree + 1)]
    checks.check(
        'signed row: priced integer normalized-kernel representative',
        all(
            sum(
                (int(c[n - j]) // int(c[degree + 1 - j])) * w[j]
                for j in range(degree + 1)
            )
            == 0
            for n in range(degree + 1, order)
        )
        and all(
            (scale // int(c[degree + 1 - j])) * w[j] == scale * int(q[j])
            for j in range(degree + 1)
        )
        and scale * height(p, q) < den ** (order // 4),
    )
    width = order - degree - 2
    blocks = [bits[j : j + width] for j in range(order - width)]
    checks.check(
        'signed row: no repeated block required by nonnegative recurrence',
        width == 22 and len(blocks) == len(set(blocks)) == 42,
    )
    checks.check(
        'signed row: changing the constant coefficient destroys contact',
        not contact(p + 1, q, c, order),
    )


def check_binomial_pair(
    checks: Checker,
    label: str,
    p: fmpz_poly,
    q: fmpz_poly,
    c: list[Fraction],
    order: int,
) -> None:
    """Check the contact and prices before and after all common factors."""
    degree = 5 * order // 8
    divisor = p.gcd(q)
    rp, rq = p // divisor, q // divisor
    checks.check(
        label + ': binary domain and original contact',
        c[0] == 1
        and all(c[j + 1] / c[j] in (1, 2) for j in range(order - 1))
        and q[0] == 1
        and max(p.degree(), q.degree()) <= degree
        and contact(p, q, c, order),
    )
    checks.check(
        label + ': complete gcd cancellation and exact prices',
        divisor[0] in (1, -1)
        and rp.gcd(rq).degree() == 0
        and contact(rp, rq, c, order)
        and height(p, q) <= 1 << (2 * degree)
        and height(rp, rq) <= 1 << (2 * (degree - divisor.degree())),
    )
    checks.check(
        label + ': strict relative escape across the band after cancellation',
        all(
            escapes(poly, point, order)
            for poly in (q, rq)
            for point in (Fraction(1, 8), Fraction(8192, 59049), Fraction(1, 5))
        ),
    )


def binomial_controls(checks: Checker) -> None:
    """Exercise high multiplicity and two delayed nonperiodic prefixes."""
    p = (1 - 2 * Z) ** 39
    q = (1 - Z) * p
    check_binomial_pair(
        checks, 'constant repeated-factor row', p, q, [Fraction(1)] * 64, 64
    )
    checks.check(
        'repeated-factor row: unreduced full-interval conclusion can fail',
        not escapes(q, Fraction(1, 4), 64) and escapes(q // p, Fraction(1, 4), 64),
    )
    t = 2 * Z**2
    for a, b in ((5, 6), (6, 7)):
        pa, pb = 1 - t**a, 1 - t**b
        q = (1 - t) * pa * pb
        p = (1 + Z) * pa * pb
        p += Z * t ** (a - 1) * (1 - t) * pb
        p += Z * t ** (b - 1) * (1 - t) * pa
        order = 2 * a * b - 1
        c = series(p, q, order + 1)
        label = f'delayed periods {a},{b}'
        check_binomial_pair(checks, label, p, q, c[:order], order)
        checks.check(
            label + ': exact continuation failure and full-interval price',
            c[order] / c[order - 1] == 3
            and order - q.degree() >= 2
            and escapes(q, Fraction(1, 4), order)
            and norm(q) / evaluate(q, Fraction(1, 4)) <= 1 << q.degree(),
        )
    checks.check(
        'binomial band: exact exponential margin including its prefactor',
        Fraction(5, 3) * Fraction(8192, 30375) < 1,
    )


def three_run_controls(checks: Checker) -> None:
    """Construct the sparse family, including its first failed transition."""
    for order in (64, 65, 96, 1928):
        degree = 5 * order // 8
        run = (order + 1) // 3
        actual_contact = 3 * run + 1
        bits = '0' * run + '1' * run + '0' * (order - 1 - 2 * run)
        g = 1 + (1 << run) * Z**run
        base = (1 - Z) * (1 - 2 * Z)
        p = (1 - 2 * Z) * g + Z ** (run + 1)
        q = base * g
        c = [1 << max(0, min(j - run, run)) for j in range(actual_contact + 1)]
        residual = q * fmpz_poly(c) - p
        label = f'three runs M={order}'
        checks.check(
            label + ': literal word, degree and common-function gap',
            len(bits) == order - 1
            and all(c[j + 1] == c[j] << int(bits[j]) for j in range(order - 1))
            and p.degree() == run + 1
            and q.degree() == run + 2 <= degree
            and degree + run + 2 < order
            and degree <= 2 * run - 2,
        )
        checks.check(
            label + ': contact and first forbidden continuation',
            all(residual[j] == 0 for j in range(actual_contact))
            and residual[actual_contact] == -(1 << (2 * run))
            and actual_contact >= order
            and Fraction(c[actual_contact] + (1 << (2 * run)), c[actual_contact - 1])
            == 1 + (1 << run),
        )
        checks.check(
            label + ': primitive relative row with exact price',
            p[0] == q[0] == 1
            and p.gcd(q).degree() == 0
            and height(p, q) <= 3 * (1 << run)
            and height(p, q) <= 1 << (2 * degree)
            and norm(q) == 6
            and evaluate(q, Fraction(1, 4)) >= Fraction(3, 8)
            and escapes(q, Fraction(1, 4), order),
        )
        checks.check(
            label + ': original product degree fails but its divisor fits',
            2 * run + 1 > degree
            and q * fmpz_poly([1 << j for j in range(run)])
            == (1 - Z) * (1 - (2 * Z) ** (2 * run)),
        )
        weighted = sum(
            (Fraction(abs(value), 7**j) for j, value in enumerate(coefficients(q))),
            Fraction(0),
        )
        checks.check(
            label + ': weaker radius-1/7 cone survives',
            weighted <= Fraction(648, 343) < 2,
        )
        scale = c[degree + 1]
        sparse_w = [
            (j, c[degree + 1 - j] * int(q[j])) for j in range(q.degree() + 1) if q[j]
        ]
        checks.check(
            label + ': priced normalized integer-kernel representative',
            all(
                sum((c[n - j] // c[degree + 1 - j]) * value for j, value in sparse_w)
                == 0
                for n in range(degree + 1, order)
            )
            and all(
                (scale // c[degree + 1 - j]) * value == scale * int(q[j])
                for j, value in sparse_w
            )
            and scale * height(p, q) <= 3 * (1 << (run + degree + 1)),
        )
        if order == 1928:
            n, depth = 11, 17
            den = 3**depth
            x = 1 << (den.bit_length() - 3)
            checks.check(
                label + ': actual shifted window and height allowance',
                order == (16 * (1 << n) + depth - 1) // depth
                and order <= (1 << n) - 1
                and height(p, q) < den ** (order // 4)
                and escapes(q, Fraction(x, den), order),
            )
        if order == 64:
            t = degree - run
            scale = (1 << t) - 2
            w = scale - 2 * ((1 << t) - 1) * Z + (2 * Z) ** t
            multiplier, remainder = divmod(w, base)
            up, vq = p * multiplier, g * w
            extremal_residual = vq * fmpz_poly(c) - up
            common = up.gcd(vq)
            checks.check(
                label + ': exact extremal radius-1/2 row',
                remainder == 0
                and vq == q * multiplier
                and max(up.degree(), vq.degree()) <= degree
                and all(extremal_residual[j] == 0 for j in range(order))
                and (norm(vq) - scale) / scale == Fraction(786431, 262143)
                and (norm(vq) - scale) / scale == 3 + Fraction(4, scale),
            )
            checks.check(
                label + ': complete common-factor removal retains the obstruction',
                (up // common).degree() == p.degree()
                and (vq // common).degree() == q.degree()
                and norm(vq) >= 4 * abs(int(vq[0]))
                and norm(q) >= 4 * abs(int(q[0])),
            )


def de_bruijn(order: int) -> str:
    """Use an Euler circuit, consuming edge 0 before edge 1 at each vertex."""
    count = 1 << (order - 1)
    used = [0] * count
    stack: list[tuple[int, int | None]] = [(0, None)]
    reverse: list[int] = []
    while stack:
        vertex = stack[-1][0]
        if used[vertex] < 2:
            bit = used[vertex]
            used[vertex] += 1
            stack.append((((vertex << 1) | bit) & (count - 1), bit))
        else:
            _, bit = stack.pop()
            if bit is not None:
                reverse.append(bit)
    return ''.join(str(bit) for bit in reversed(reverse))


def nonnegative_controls(checks: Checker) -> None:
    """Construct an actual window; do not enumerate recurrence starts."""
    n = 11
    k, depth = 1 << n, n + 6
    order = (16 * k + depth - 1) // depth
    degree = 5 * order // 8
    alphabet_order = (order - 1).bit_length()
    cycle = de_bruijn(alphabet_order)
    cyclic = cycle + cycle[: alphabet_order - 1]
    factors = {cyclic[j : j + alphabet_order] for j in range(len(cycle))}
    bits = cycle[: order - 1] + '0'
    small = [bits[j : j + alphabet_order] for j in range(order - alphabet_order)]
    checks.check(
        'nonnegative recurrence: deterministic de Bruijn cycle',
        len(cycle) == len(factors) == 1 << alphabet_order and set(cycle) == {'0', '1'},
    )
    checks.check(
        'nonnegative recurrence: literal n=11 window and no required repetition',
        (order, degree, depth, alphabet_order) == (1928, 1205, 17, 11)
        and order <= k - 1
        and len(bits) == order
        and len(small) == len(set(small))
        and order - degree - 2 >= alphabet_order,
    )


def ceil_cuberoot(value: int) -> int:
    """Use integer bounds only, including at very large window scales."""
    lo, hi = 0, 1 << ((value.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 >= value:
            hi = mid
        else:
            lo = mid + 1
    return lo


def ceil_seventhroot(value: int) -> int:
    """Compute the exact cutoff for counting the enlarged divisor class."""
    lo, hi = 0, 1 << ((value.bit_length() + 6) // 7)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**7 >= value:
            hi = mid
        else:
            lo = mid + 1
    return lo


def coverage_bounds(checks: Checker) -> None:
    """Test explicit counting margins, never their exponentially many words."""
    for n in (24, 32, 64):
        k, depth = 1 << n, n + 6
        order = (16 * k + depth - 1) // depth
        degree = 5 * order // 8
        cut = ceil_cuberoot(degree)
        low_types = cut * (cut + 3) // 2
        high_count = degree // (cut + 1)
        log_bound = low_types * (degree + 1).bit_length()
        log_bound += (high_count + 1).bit_length()
        log_bound += high_count * (1 + 2 * degree.bit_length())
        total_bound = degree + (degree + 1).bit_length() + log_bound
        checks.check(
            f'n={n}: binomial product class misses some transition words',
            (cut - 1) ** 3 < degree <= cut**3 and total_bound < order - 1,
        )
    for n in (128, 256, 512):
        k, depth = 1 << n, n + 6
        order = (16 * k + depth - 1) // depth
        degree = 5 * order // 8
        cut = ceil_seventhroot(degree)
        low_types = 4 * cut**6
        high_count = degree // (cut + 1)
        log_bound = low_types * (degree + 1).bit_length()
        log_bound += (high_count + 1).bit_length()
        log_bound += high_count * (2 + 6 * degree.bit_length())
        total_bound = degree + (degree + 1).bit_length() + log_bound
        checks.check(
            f'n={n}: all rational binomial divisors still miss words',
            (cut - 1) ** 7 < degree <= cut**7 and total_bound < order - 1,
        )
    for period, exponent in ((8, 0), (12, 4), (8, 8), (9, 6), (10, 5)):
        binomial = 1 - (1 << exponent) * Z**period
        _, factors = binomial.factor()
        divisor = gcd(period, exponent)
        u, v = exponent // divisor, period // divisor
        checks.check(
            f'binomial {period},{exponent}: integral factors and norm divisibility',
            all(
                abs(int(factor[0])) == 1
                and factor.degree() % v == 0
                and abs(int(factor.leading_coefficient()))
                == 1 << (u * factor.degree() // v)
                and norm(factor) <= 1 << factor.degree()
                and sum(abs(value) for value in coefficients(factor))
                <= 3 ** factor.degree()
                for factor, _ in factors
            ),
        )
    checks.check(
        'radius-1/7 cone: uniform exact margin after monomial cancellation',
        Fraction(251, 1000) ** 8 * Fraction(7, 2) ** 5
        < Fraction(243 * 749, 4000000)
        < 1,
    )


def continuous_controls(checks: Checker) -> None:
    """Check the wrong-sign relaxation and its explicit nonbinary ratio."""
    den, x = 3**10, 2**13
    point = Fraction(x, den)
    for order in (4, 16, 64):
        scale = 1 << (4 * order + 10)
        rho, omega = point - Fraction(1, scale), Fraction(128, scale)
        a, b = scale * den, scale * x - den
        p = fmpz_poly([scale * b, 128 * b - scale * a, -128 * b])
        q = fmpz_poly([scale * b, -scale * (a + b), scale * a])
        c = [Fraction(1)] + [1 + omega / rho ** (j - 1) for j in range(1, order)]
        label = f'continuous order {order}'
        checks.check(
            label + ': positive bounded ratios, explicitly nonbinary',
            Fraction(1, 9) < rho < point < Fraction(1, 7)
            and all(1 <= c[j + 1] / c[j] <= 2 for j in range(order - 1))
            and 1 < c[1] < 2,
        )
        checks.check(
            label + ': reduced rational function and literal contact',
            p.degree() == q.degree() == 2
            and p.gcd(q).degree() == 0
            and contact(p, q, c, order)
            and evaluate(p, point) * evaluate(q, point) < 0
            and not escapes(q, point, order),
        )
        if order >= 32:
            checks.check(
                label + ': available height despite the failed spectral conclusion',
                height(p, q) <= den ** (order // 4) * (1 << (9 * order)),
            )


def main() -> int:
    """Run all declared author controls with optimization-safe predicates."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    retained_signed_row(checks)
    binomial_controls(checks)
    three_run_controls(checks)
    nonnegative_controls(checks)
    coverage_bounds(checks)
    continuous_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
