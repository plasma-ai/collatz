"""Finite exact transport and ladder checks; no global inference from a scan.

Check wrapped survival, both signed pole directions, general-z integer
forms, defects, finite positive realizers, and charged correction heights.
Only the mathematical prose asserts asymptotic or all-exponent results.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def require(check: Checker, label: str, condition: bool) -> None:
    """Record a prerequisite and stop before using it if it fails."""
    check.check(label, condition)
    if not condition:
        raise ValueError(label)


def v2(value: int) -> int:
    """Return the exact dyadic valuation of a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('Zero has no finite valuation')
    return (value & -value).bit_length() - 1


def centered(value: int, precision: int) -> int:
    """Return the signed least offset of the specified exact valuation."""
    half = 1 << precision
    residue = (half - value) % (2 * half)
    return residue if residue < half else residue - 2 * half


def strong(a: int, K: int, c: int) -> bool:
    """Exact cutoff omega>1 for kappa=1/2."""
    exponent = 2 * (K - 1) - a
    return exponent > 0 and (1 << exponent) > c * c


def lift_two(check: Checker, target: int, degree: int) -> int:
    """Lift an even exponent solving 2^e=target modulo 3^degree."""
    require(check, 'target one modulo three', target % 3 == 1)
    exponent = 0
    for j in range(degree - 1):
        modulus = 3 ** (j + 2)
        hits = [
            exponent + t * 2 * 3**j
            for t in range(3)
            if pow(2, exponent + t * 2 * 3**j, modulus) == target % modulus
        ]
        require(check, 'unique ternary lift', len(hits) == 1)
        exponent = hits[0]
    return exponent


def check_wrapped_survival(check: Checker) -> None:
    """Reconstruct the actual reset whose strong image wraps."""
    M, Mp, depth, gap, next_depth = 329, 93, 2, 4, 1
    x = (1 << depth) * M - 1
    exit_value = 3**depth * M - 1
    check.check('actual anchor 1315', x == 1315 and v2(x + 1) == depth)
    check.check('actual exit gap', v2(exit_value) == gap)
    check.check('actual next anchor', (exit_value >> gap) + 1 == (1 << next_depth) * Mp)
    a, K, c = 7, 7, 1
    check.check('source exact valuation', v2(3**a * Mp + c) == K)
    clock = gap + next_depth
    raw = 3**a * ((1 << gap) - 1) + (1 << clock) * c
    image = (1 << (K + clock)) - 3 ** (a + depth) * M
    image %= 1 << (K + clock + 1)
    check.check(
        'wrapped exact offset',
        raw == 32837 and image == 69 and raw == 4 * (1 << 13) + image,
    )
    check.check(
        'canonical exact valuation', v2(3 ** (a + depth) * M + image) == K + clock
    )
    check.check(
        'raw weak canonical strong',
        not strong(a + depth, K + clock, raw) and strong(a + depth, K + clock, image),
    )


def check_poles(check: Checker) -> None:
    """Check finite signed progressions in both pole families."""
    d, k = 2, 3
    for increasing, exponents in ((True, (2, 4, 6, 10)), (False, (2, 6, 10))):
        for h in exponents:
            period = 2 * 3 ** (d + h - 1)
            if increasing:
                C = 3**h + (1 << k)
                modulus = 3 ** (d + h)
                target = C * pow(1 << k, -1, modulus) % modulus
                L = lift_two(check, target, d + h) + period
                M0, rem0 = divmod((1 << (L + k)) - C, 3 ** (d + h))
                M1, rem1 = divmod((1 << L) - 1, 3**h)
                source, future = (d + h, L + k, C), (h, L, 1)
            else:
                require(check, 'fixed valuation of pole offset', v2(3**h - 1) == k)
                B = (3**h - 1) >> k
                L = period
                M0, rem0 = divmod((1 << L) - 1, 3 ** (d + h))
                M1, rem1 = divmod((1 << (L - k)) + B, 3**h)
                source, future = (d + h, L, 1), (h, L - k, -B)
            require(check, 'integral pole banks', rem0 == rem1 == 0)
            require(
                check,
                'positive odd pole banks',
                M0 > 0 and M1 > 0 and M0 % 2 == M1 % 2 == 1,
            )
            check.check('actual pole reset', 3**d * M0 - 1 == 2 * ((1 << d) * M1 - 1))
            for b in range(12):
                for M, base in ((M0, source), (M1, future)):
                    a, K, c = base
                    a, c = a + b, c * 3**b
                    check.check('pole exact valuation', v2(3**a * M + c) == K)
                    check.check('pole centered offset', centered(3**a * M, K) == c)
                a, _, c = future
                check.check(
                    'entire progression pullback',
                    3 ** (a + b) + (1 << k) * c * 3**b == source[2] * 3**b,
                )


def integer_form(
    check: Checker, n: int, m: int, d0: int, c: int
) -> tuple[int, int, int]:
    """Construct integral A,B and the claimed valuation P from R_n."""
    q1, q2 = 3**c, 2**c
    q = Fraction(q1, q2)
    z1, z2 = 2 ** (d0 + c + 1), 3 ** (d0 + c)
    z = Fraction(z1, z2)
    coefficients = [Fraction(1)]
    for j in range(1, n + 1):
        new = [*coefficients, Fraction(0)]
        for k in range(len(coefficients), 0, -1):
            new[k] -= q**j * coefficients[k - 1]
        coefficients = new
    partial = [Fraction(1)]
    for ell in range(1, n + m + 1):
        partial.append(partial[-1] + z**ell / q ** (ell * (ell - 1) // 2))
    weights = [
        coefficients[k] * q ** (k * (k - 1) // 2 + k * m) / z**k for k in range(n + 1)
    ]
    clear = z1**n * z2**m * q1 ** (m * (m - 1) // 2) * q2 ** (n * n + n * m)
    B = clear * sum(weights)
    A = clear * sum(weights[k] * partial[k + m] for k in range(n + 1))
    require(check, 'integer form denominators', A.denominator == B.denominator == 1)
    A, B = A.numerator, B.numerator
    check.check('form B odd', B % 2 == 1)
    P = (d0 + c + 1) * (2 * n + m + 1) + c * (
        n * n + n * m + (n + m) * (n + m + 1) // 2
    )
    return A, B, P


def series_mod(
    d0: int, c: int, precision: int, changed_at: int | None = None, dense: bool = False
) -> int:
    """Evaluate the depth series modulo 2^precision, summing every nonzero term."""
    modulus = 1 << precision
    result = ell = depth_sum = 0
    while True:
        if ell:
            change = ell.bit_count() % 2 if dense else int(ell == changed_at)
            depth_sum += d0 + c * ell + change
        power = ell + depth_sum
        if power >= precision:
            return result
        result = (result + (1 << power) * pow(3, -depth_sum, modulus)) % modulus
        ell += 1


def check_forms(check: Checker) -> None:
    """Compare the constructed forms against exact series and single defects."""
    check.check('positive quadratic margin', 3**89 < 1 << 144)
    for d0, c in ((3, 1), (20, 1), (3, 2)):
        for n in (8, 16, 24, 32):
            m = 3 * n // 5
            A, B, P = integer_form(check, n, m, d0, c)
            precision = P + 80
            modulus = 1 << precision
            value = series_mod(d0, c, precision)
            check.check('exact ladder valuation', v2((B * value - A) % modulus) == P)
            for J in sorted({n, 2 * n, 5 * n // 2, 3 * n}):
                V = J + J * d0 + c * J * (J + 1) // 2
                changed = series_mod(d0, c, precision, changed_at=J)
                if V != P:
                    check.check(
                        'single-defect valuation',
                        v2((B * changed - A) % modulus) == min(V, P),
                    )
                if (d0, c, n) == (3, 1, 16) and J in (16, 32, 40):
                    expected = {16: 200, 32: 656, 40: 935}[J]
                    check.check(
                        'named defect witness',
                        P == 935 and v2((B * changed - A) % modulus) == expected,
                    )


def check_realizers(check: Checker) -> None:
    """Verify actual finite integer chains and retain their bank-height cost."""
    for d0 in (3, 20):
        for length in (20, 40, 80):
            prefix_clock = sum(d0 + i + 1 for i in range(1, length + 1))
            modulus = 1 << (prefix_clock + 1)
            M = (-series_mod(d0, 1, prefix_clock + 1) * pow(3, -d0, modulus)) % modulus
            require(check, 'positive original integer realizer', M > 0 and M % 2 == 1)
            current = M
            for i in range(length):
                current, remainder = divmod(
                    3 ** (d0 + i) * current + 1, 1 << (d0 + i + 2)
                )
                require(
                    check,
                    'realized gap-one reset and endpoint',
                    remainder == 0 and current > 0 and current % 2 == 1,
                )
            n = 2 * length // 5
            A, B, P = integer_form(check, n, 3 * n // 5, d0, 1)
            value = -(3**d0) * B * M - A
            require(check, 'finite realizer form nonzero', value != 0)
            if prefix_clock > P:
                check.check('precision inherited by finite realizer', v2(value) == P)
            check.check(
                'bank height prevents contradiction',
                abs(A) + 3**d0 * M * abs(B) >= 1 << P,
            )
    constant_bank, rem = divmod(8**2 * (1 << 246) - (9**3 - 8**3), 9**3)
    require(check, 'constant-depth control integral', rem == 0 and constant_bank > 0)
    A, B, P = integer_form(check, 8, 4, 2, 1)
    check.check(
        'constant-depth control breaks ladder precision',
        v2(-9 * B * constant_bank - A) == 3 and P > 3,
    )


def check_dense_corrections(check: Checker) -> None:
    """Charge each correction denominator and check its failed height race."""
    for n, denominator_bits in ((8, 451), (16, 1856), (24, 3980), (32, 7055)):
        d0, J = 3, 3 * n
        A, B, P = integer_form(check, n, 3 * n // 5, d0, 1)
        excess = sum(i.bit_count() % 2 for i in range(1, J + 1))
        factor = Fraction(2, 3) ** excess
        correction = Fraction(0)
        original_sum = changed_sum = 0
        for ell in range(J):
            if ell:
                original_sum += d0 + ell
                changed_sum += d0 + ell + ell.bit_count() % 2
            original = Fraction(1 << (ell + original_sum), 3**original_sum)
            changed = Fraction(1 << (ell + changed_sum), 3**changed_sum)
            correction += changed - factor * original
        adjusted = factor * A + B * correction
        D = adjusted.denominator
        AA, BB = adjusted.numerator, D * B
        precision = P + excess + 100
        modulus = 1 << precision
        value = series_mod(d0, 1, precision, dense=True)
        check.check('correction denominator odd', D % 2 == 1)
        check.check('named correction denominator', D.bit_length() == denominator_bits)
        check.check(
            'corrected form valuation', v2((BB * value - AA) % modulus) == P + excess
        )
        check.check(
            'correction fails charged height', max(abs(AA), abs(BB)) > 1 << (P + excess)
        )


def main() -> int:
    """Run the complete finite evidence grid and propagate failed checks."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check_wrapped_survival(check)
    check_poles(check)
    check_forms(check)
    check_realizers(check)
    check_dense_corrections(check)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
