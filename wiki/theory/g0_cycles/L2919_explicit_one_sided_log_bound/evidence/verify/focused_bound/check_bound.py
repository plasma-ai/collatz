"""Independent exact guards for the focused one-sided logarithm assessment.

Run from a standalone scratch directory with python -E -S check_bound.py.
Only the standard library is used. No subject code is read or executed.
The full check uses exact rational arithmetic; failures raise exceptions even
under -O. This checks finite numerical certificates and diagnostic algebra,
not the universal proof bridge, which is recorded in the accompanying report.
"""

from __future__ import annotations

import sys
from pathlib import Path


def require(condition: bool, label: str) -> None:
    """Fail an obligation without relying on optimization-sensitive assertions."""
    if not condition:
        raise RuntimeError(label)


def isolated_path() -> None:
    """Reject environment, third-party, and checkout source import paths."""
    require(sys.flags.no_site == 1, 'run with -S')
    require(sys.flags.ignore_environment == 1, 'run with -E')
    here = Path(__file__).resolve().parent
    standard = Path(sys.base_prefix).resolve() / 'lib'
    for entry in sys.path:
        require(bool(entry), 'empty sys.path entry')
        resolved = Path(entry).resolve()
        require(
            resolved == here or resolved.is_relative_to(standard),
            'non-standalone, non-standard-library import path',
        )
        require(
            'site-packages' not in resolved.parts
            and 'dist-packages' not in resolved.parts,
            'third-party import path',
        )
    require(Path.cwd().resolve() == here, 'run in the checker directory')


isolated_path()

# Arithmetic imports deliberately follow the import-path isolation check.
from fractions import Fraction as Q  # noqa: E402
from functools import cache  # noqa: E402
from math import comb, factorial, lcm  # noqa: E402


@cache
def unit_log(value: Q) -> tuple[Q, Q]:
    """Enclose log(value), 1 <= value <= 2, by the positive Mercator series.

    With t = 1 - 1/value, log(value) = sum_{j>=1} t^j/j.
    The omitted tail is at most t^(N+1)/((N+1)(1-t)).
    All 96 terms, their sum and their tail are exact Fractions.
    """
    require(1 <= value <= 2, 'normalized log domain')
    t = 1 - 1 / value
    power = Q(1)
    total = Q(0)
    for degree in range(1, 97):
        power *= t
        total += power / degree
    return total, total + power * t / (97 * (1 - t))


@cache
def logarithm(value: Q) -> tuple[Q, Q]:
    """Enclose a positive rational logarithm using binary normalization."""
    value = Q(value)
    require(value > 0, 'positive logarithm input')
    exponent = 0
    while value < 1:
        value *= 2
        exponent -= 1
    while value >= 2:
        value /= 2
        exponent += 1
    lo, hi = unit_log(value)
    low_two, high_two = unit_log(Q(2))
    shifts = (exponent * low_two, exponent * high_two)
    return lo + min(shifts), hi + max(shifts)


def linear_log(terms: list[tuple[Q, Q | int]]) -> tuple[Q, Q]:
    """Combine logarithm enclosures with the correct signed endpoints."""
    lo = hi = Q(0)
    for coefficient, argument in terms:
        lower, upper = logarithm(Q(argument))
        possibilities = coefficient * lower, coefficient * upper
        lo += min(possibilities)
        hi += max(possibilities)
    return lo, hi


WEIGHTS = tuple(Q(v, 1024) for v in (507, 512, 517))


def potential(z: Q) -> tuple[Q, Q]:
    """Enclose the integral potential at one rational argument."""
    return linear_log([*zip(WEIGHTS, (abs(z - 49), abs(z - 25), z)), (Q(-1), 1225 - z)])


def slope(z: Q) -> Q:
    """Evaluate the derivative exactly."""
    return sum(w / (z - r) for w, r in zip(WEIGHTS, (49, 25, 0))) + 1 / (1225 - z)


def enclose_for_display(pair: tuple[Q, Q]) -> str:
    """Outward rounding to rational endpoints; never used to decide a guard."""
    scale = 10**12
    lo, hi = pair
    lower = (lo.numerator * scale) // lo.denominator
    upper = -((-hi.numerator * scale) // hi.denominator)
    return f'[{lower}/{scale}, {upper}/{scale}]'


def numerical_guards() -> None:
    """Check the real-integral, coefficient, and final-threshold certificates."""
    d_lo, d_hi = linear_log([(Q(527, 1024), 2), (Q(5, 1024), 3)])
    d_lo += Q(28, 25)
    d_hi += Q(28, 25)
    circle = linear_log([*zip(WEIGHTS, (3551, 3575, 3600)), (Q(-1), 2375)])
    require(d_hi < Q(1483, 1000), 'denominator growth')
    require(circle[1] < Q(4501, 1000), 'circle growth')
    require(d_hi + circle[1] < 6, 'coefficient exponent')
    print('d:', enclose_for_display((d_lo, d_hi)))
    print('circle:', enclose_for_display(circle))
    print('sum:', enclose_for_display((d_lo + circle[0], d_hi + circle[1])))

    for left_numerator, target in (
        (10716200867, Q(-277, 100)),
        (38998908531, Q(-2769, 1000)),
    ):
        left = Q(left_numerator, 10**9)
        right = left + Q(1, 10**9)
        require(slope(left) > 0 > slope(right), 'critical-point signs')
        lo, hi = potential(left)
        upper = hi + slope(left) * (right - left)
        require(upper < target, 'concave tangent maximum')
        print('maximum:', enclose_for_display((lo, upper)))

    for x in (Q(1031, 25), Q(165, 4)):
        z = (x - 35) ** 2
        bounds = potential(z)
        require(bounds[0] > Q(-6923, 2500), 'lower integration endpoint')
        print('lower endpoint:', enclose_for_display(bounds))
    require(WEIGHTS[2] / 49**2 > Q(1, 1176**2), 'global concavity guard')
    require(Q(165, 4) - Q(1031, 25) == Q(1, 100), 'subinterval length')

    require(Q(240, 122500) == Q(12, 6125), 'integral ratio prefactor')
    require(Q(277, 100) - Q(6923, 2500) == Q(1, 1250), 'integral ratio exponent')
    require(24 * 2**8 > 6125, 'ratio threshold integer guard')
    require(Q(2769, 1000) - Q(1483, 1000) == Q(643, 500), 'decay difference')
    require(Q(643, 500) - Q(9, 7) == Q(1, 3500), 'strict decay margin')
    require(logarithm(Q(2))[0] > Q(2, 3), 'threshold log2 lower bound')
    require(Q(7, 9) * 65536 * Q(2, 3) > 32768, 'all-order threshold')
    require(6 * Q(7, 9) == Q(14, 3), 'final exponent')
    require(6 * 2048 == 12288 and 1 - Q(5, 42) == Q(37, 42), 'final constants')


def lcm_guards() -> None:
    """Check kernel cells, finite recurrence diagnostics, and both tail margins."""
    cells = {j for j in range(30) if j - j // 2 - j // 3 - j // 5 + j // 30 == 1}
    require(
        cells == {1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29}, 'kernel cells'
    )
    require(30 - 15 - 10 - 6 + 1 == 0, 'kernel periodicity')
    for j in range(30):
        h = j - j // 2 - j // 3 - j // 5 + j // 30
        require(h in (0, 1), 'kernel nonnegativity')
        if 1 <= j <= 5:
            require(h == 1, 'kernel initial interval')
    for n in range(1, 161):
        num = factorial(n) * factorial(n // 30)
        den = factorial(n // 2) * factorial(n // 3) * factorial(n // 5)
        require(num % den == 0, 'factorial quotient integer')
        large = lcm(*range(1, n + 1))
        small = lcm(*range(1, n // 6 + 1))
        require(large <= (num // den) * small, 'finite recurrence diagnostic')

    uppers = {2: Q(6932, 10000), 3: Q(10987, 10000), 5: Q(16095, 10000)}
    for value, upper in uppers.items():
        require(logarithm(Q(value))[1] < upper, 'small log upper bound')
    c_upper = sum(
        w * uppers[q] for w, q in ((Q(7, 15), 2), (Q(3, 10), 3), (Q(1, 6), 5))
    )
    require(c_upper == Q(138203, 150000), 'lcm main coefficient')
    require(2 * logarithm(Q(2))[0] > 1, 'monotone-error lower guard')
    require(2 + logarithm(Q(2))[0] - logarithm(Q(3))[1] > 0, 'floor replacement guard')
    require(16384**2 < 6**11 and 65536**4 < 6**25, 'threshold power comparisons')
    require(8 * uppers[2] + 1 < Q(131, 20), 'first threshold factor')
    require(9 * uppers[2] + 1 < Q(181, 25), 'second threshold factor')
    margins = (
        Q(28, 25) - Q(138203, 125000) - Q(1703, 8 * 16384),
        Q(111, 100) - Q(138203, 125000) - Q(5249, 20 * 65536),
    )
    require(all(m > 0 for m in margins), 'uniform lcm tail margins')
    print('lcm threshold margins:', *(str(m) for m in margins))


def valuation(value: int, prime: int) -> int:
    """Compute the prime valuation of a positive integer."""
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def uniform_denominator_guards() -> None:
    """Check all rational budgets used by the uniform monomial argument."""
    require(sum(WEIGHTS) == Q(3, 2), 'degree weights')
    require(
        all((2048 * w).denominator == 1 and int(2048 * w) % 2 == 0 for w in WEIGHTS),
        'even exponents',
    )
    expected = {2: Q(-527, 1024), 3: Q(-5, 1024), 5: Q(10, 1024), 7: Q(0)}
    for prime in (2, 3, 5, 7):
        gamma, beta = valuation(70, prime), valuation(840, prime)
        alphas = [valuation(c, prime) for c in (1176, 1200, 1225)]
        require(beta >= gamma, 'unused-degree valuation budget')
        require(
            all(beta + gamma - a >= 0 and 2 * beta - a >= 0 for a in alphas),
            'linear and quadratic budgets',
        )
        constant = sum(w * a for w, a in zip(WEIGHTS, alphas)) - gamma - beta
        require(constant == expected[prime], 'uniform valuation coefficient')
    require(
        all(840 % endpoint == 0 for endpoint in (28, 30, 35, 40, 42)),
        'endpoint denominator coverage',
    )


def multiply(a: list[Q | int], b: list[Q | int]) -> list[Q]:
    """Multiply coefficient lists over the rationals."""
    result = [Q(0)] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            result[i + j] += av * bv
    return result


def power(a: list[Q | int], degree: int) -> list[Q]:
    """Raise a polynomial to a nonnegative integer power."""
    result = [Q(1)]
    for _ in range(degree):
        result = multiply(result, a)
    return result


def exact_algebra(p: int, exponents: tuple[int, int, int]) -> None:
    """Check complete polynomial identities and integrality in a diagnostic case."""
    numerator = [Q(1)]
    transformed = [Q(1)]
    for c, r in zip((1176, 1200, 1225), exponents):
        numerator = multiply(numerator, power([c, -70, 1], r))
        transformed = multiply(transformed, power([c, 2 * c - 4900, c], r))
    denom = [Q(0)] * (p + 1) + power([70, -1], p + 1)
    remainder = list(numerator)
    quotient = [Q(0)] * (len(numerator) - len(denom) + 1)
    for shift in reversed(range(len(quotient))):
        q = remainder[len(denom) - 1 + shift] / denom[-1]
        quotient[shift] = q
        for j, d in enumerate(denom):
            remainder[j + shift] -= q * d
    require(all(q.denominator == 1 for q in quotient), 'integer polynomial quotient')

    pole_series = [Q(1, 70 ** (p + 1))]
    for k in range(p):
        pole_series.append(pole_series[-1] * Q(p + 1 + k, 70 * (k + 1)))
    laurent = multiply(numerator[: p + 1], pole_series)
    coeffs = {p + 1 - k: laurent[k] for k in range(p + 1)}
    identity = multiply(quotient, denom)
    identity += [Q(0)] * (len(numerator) - len(identity))
    for ell, a in coeffs.items():
        for term in (
            [Q(0)] * (p + 1 - ell) + power([70, -1], p + 1),
            [Q(0)] * (p + 1) + power([70, -1], p + 1 - ell),
        ):
            for j, v in enumerate(term):
                identity[j] += a * v
    require(identity == numerator, 'full polynomial partial-fraction identity')

    residue = sum(
        transformed[j] * (-1) ** (p - j) * comb(2 * p - j - 1, p - j)
        for j in range(p + 1)
    ) / 70 ** (2 * p + 1)
    require(residue == coeffs[1] > 0, 'transformed residue identity and sign')
    clearing = 70
    for prime in (2, 3, 5, 7):
        gamma, beta = valuation(70, prime), valuation(840, prime)
        base = (
            sum(valuation(c, prime) * r for c, r in zip((1176, 1200, 1225), exponents))
            - (gamma + beta) * p
        )
        clearing *= prime ** max(0, -base)
    for ell, a in coeffs.items():
        require(
            (clearing * a / 840 ** (ell - 1)).denominator == 1,
            'small-case pole clearing',
        )
    multiplier = clearing * lcm(*range(1, p + 1))
    require(
        (multiplier * coeffs[1]).denominator == 1, 'small-case integer log coefficient'
    )
    for start, stop in ((35, 40), (40, 42)):
        part = sum(
            q * Q(stop ** (j + 1) - start ** (j + 1), j + 1)
            for j, q in enumerate(quotient)
        )
        for ell, a in coeffs.items():
            if ell >= 2:
                k = ell - 1
                part += (
                    a
                    / k
                    * (
                        Q(1, start**k)
                        - Q(1, stop**k)
                        + Q(1, (70 - stop) ** k)
                        - Q(1, (70 - start) ** k)
                    )
                )
        require(
            (multiplier * part).denominator == 1,
            'small-case integer rational integral part',
        )
    print('exact algebra:', p, exponents)


def main() -> None:
    """Run every listed finite certificate and diagnostic case."""
    uniform_denominator_guards()
    numerical_guards()
    lcm_guards()
    for p, exponents in ((4, (2, 2, 2)), (8, (2, 4, 6)), (12, (4, 6, 8))):
        exact_algebra(p, exponents)
    print(
        'PASS: rational guards, complete kernel cells, uniform valuation budgets, and stated finite algebra diagnostics'
    )


if __name__ == '__main__':
    main()
