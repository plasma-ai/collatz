"""Exact author checks for the periodic Gaussian pencil and its height scale."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import gcd, lcm

from flint import fmpz_poly

CHECKS = 0
H = F(2, 3) ** 8
Z = F(2**25, 3**23)
C = F(2**11, 3**10)
Pair = tuple[F, F]
Basis = tuple[list[F], list[F], F]


def check(label: str, condition: bool) -> None:
    """Reject a failed exact identity even under optimized Python."""
    global CHECKS
    if not condition:
        raise ArithmeticError(label)
    CHECKS += 1


def valuation(x: F | int, p: int) -> int:
    """Return the exact valuation of a nonzero rational number."""
    x = F(x)
    if not x:
        raise ArithmeticError('valuation of zero')

    def order(n: int) -> int:
        n = abs(n)
        if p == 2:
            return (n & -n).bit_length() - 1
        answer = 0
        while n % p == 0:
            n //= p
            answer += 1
        return answer

    return order(x.numerator) - order(x.denominator)


def gaussian(k: int, h: F | fmpz_poly) -> list[F] | list[fmpz_poly]:
    """Build Gaussian binomials by the integral Pascal recursion."""
    one = h**0
    g = [one]
    for n in range(1, k + 1):
        old = g
        g = [one] + [0 * one] * (n - 1) + [one]
        for j in range(1, n):
            g[j] = old[j] + h ** (n - j) * old[j - 1]
    return g


def polynomial_identities(maximum: int) -> None:
    """Check the Pell and Wronskian formulas before specialization."""
    x = fmpz_poly([0, 1])
    one = x**0
    zero = 0 * one
    for k in range(2, maximum + 1):
        g, prev = gaussian(k, x), gaussian(k - 1, x)
        even = [g[2 * j] * x ** (j * (j - 1)) for j in range(k // 2 + 1)]
        odd = [g[2 * j + 1] * x ** (j * j) for j in range((k - 1) // 2 + 1)]
        for r in range(k + 1):
            pell = sum(
                (
                    even[j] * even[r - j] * x ** (r - j)
                    for j in range(len(even))
                    if 0 <= r - j < len(even)
                ),
                zero,
            ) - sum(
                (
                    odd[j] * odd[r - 1 - j] * x ** (r - 1 - j)
                    for j in range(len(odd))
                    if 0 <= r - 1 - j < len(odd)
                ),
                zero,
            )
            target = (-1) ** r * g[r] * x ** ((k - 1) * r - r * (r - 1) // 2)
            check('Gaussian Pell polynomial identity', pell == target)
        for r in range(k):
            wronskian = sum(
                (
                    even[j] * odd[r - j] * (x ** (2 * j) - x ** (2 * (r - j) + 1))
                    for j in range(len(even))
                    if 0 <= r - j < len(odd)
                ),
                zero,
            )
            target = (
                (one - x**k)
                * (-1) ** r
                * prev[r]
                * x ** ((k - 1) * r - r * (r - 1) // 2)
            )
            check('Gaussian Wronskian polynomial identity', wronskian == target)


def basis(n: int, m: int, t: int) -> Basis:
    """Construct the denominator-free Gaussian multiplier basis."""
    g = gaussian(2 * n + 1, H)
    w = Z * H ** (2 * (m - t))
    q0 = [-(H ** (m - t)) * g[2 * j + 1] * H ** (j * j) * w**j for j in range(n + 1)]
    q1 = [g[2 * j] * H ** (j * (j - 1)) * w**j / C for j in range(n + 1)]
    return q0, q1, sum(q1) - sum(q0)


def combine(left: Basis, right: Basis) -> tuple[list[F], list[F]]:
    """Impose equality of the two multiplier evaluations."""
    q0 = [right[2] * a - left[2] * b for a, b in zip(left[0], right[0])]
    q1 = [right[2] * a - left[2] * b for a, b in zip(left[1], right[1])]
    return q0, q1


def coefficient(q0: list[F], q1: list[F], k: int) -> F:
    """Convolve the two original theta ladders at a specified degree."""
    return sum(
        q0[j] * Z ** (k - j) * H ** ((k - j) * (k - j - 1))
        + C * q1[j] * (Z * H) ** (k - j) * H ** ((k - j) * (k - j - 1))
        for j in range(min(k, len(q0) - 1) + 1)
    )


def evaluate(q0: list[F], q1: list[F], m: int) -> Pair:
    """Retain the complete truncated numerator and common multiplier value."""
    check('equal multiplier evaluations', sum(q0) == sum(q1))
    return sum(coefficient(q0, q1, k) for k in range(m)), sum(q0)


def primitive(pair: Pair) -> tuple[int, int]:
    """Remove the full evaluated content and fix positive denominator sign."""
    a, b = pair
    den = lcm(a.denominator, b.denominator)
    ai, bi = int(a * den), int(b * den)
    content = gcd(ai, bi)
    check('nonzero evaluation pair', content > 0 and bi != 0)
    ai, bi = ai // content, bi // content
    return (ai, bi) if bi > 0 else (-ai, -bi)


def scalar_pair(n: int, m: int) -> Pair:
    """Build the common scalar approximant without the constrained basis."""
    g = gaussian(2 * n, H)
    q = [
        (-1) ** j * Z**j * H ** (2 * (m + n) * j - (j * j + 3 * j) // 2) * g[j]
        for j in range(2 * n + 1)
    ]
    a = sum(coefficient(q, q, k) for k in range(m + n))
    return a, sum(q)


def bank_mod(precision: int) -> int:
    """Original reset clocks, independently of either Gaussian construction."""
    modulus = 2**precision
    j, depth_sum, clock, value = 0, 0, 0, 0
    while clock < precision:
        depth_sum += 4 * j + 5 + j % 2
        value += 2**clock * pow(3 ** (depth_sum - 5), -1, modulus)
        j += 1
        clock += 1 + 4 * j + 5 + j % 2
    return value % modulus


def case(n: int, m: int) -> None:
    """Check both primitive rows against the all-order identities."""
    bs = [basis(n, m, t) for t in range(3)]
    k = 2 * n + 1
    ak = 3 ** (8 * k) - 2 ** (8 * k)
    pairs = []
    e = 8 * m * m + (32 * n + 1) * m + 16 * n * n - 6 * n - 9
    f = bank_mod(e + 1)
    for t in range(3):
        ell = m - t
        jb = 8 * n * n + 16 * ell * n + 23 * n + 8 * ell
        ja = 8 * n * n + 16 * ell * n + 31 * n - 10
        jp = 8 * ell * ell + 7 * ell + 16 * n * n + 24 * n - 7
        b0, b1, delta = sum(bs[t][0]), sum(bs[t][1]), bs[t][2]
        pp = sum(coefficient(bs[t][0], bs[t][1], j) for j in range(m))
        check(
            'unconstrained exact ternary denominators',
            valuation(b0, 3) == -jb
            and valuation(b1, 3) == -ja
            and valuation(pp, 3) == -jp,
        )
        check('constraint exact dyadic valuation', valuation(delta, 2) == -11)
    for t in (0, 1):
        q0, q1 = combine(bs[t], bs[2])
        for j in range(m, m + 2 * n - 1):
            check('released formal cancellation', coefficient(q0, q1, j) == 0)
        raw = evaluate(q0, q1, m)
        pair = primitive(raw)
        pairs.append(pair)
        ell = m - t
        jp = 8 * n * n + 16 * (m - 2) * n + 23 * n + 8 * (m - 2)
        jp += 8 * ell * ell + 7 * ell + 16 * n * n + 24 * n - 7
        check(
            'raw evaluated dyadic valuation',
            all(valuation(x, 2) == 8 * m - 27 for x in raw),
        )
        check('raw numerator ternary valuation', valuation(raw[0], 3) == -jp)
        ai, bi = raw[0] * 3**jp, raw[1] * 3**jp
        check(
            'odd denominator clears both evaluations',
            ai.denominator == bi.denominator == 1,
        )
        content = gcd(int(ai), int(bi)) // 2 ** (8 * m - 27)
        check('full remaining content prime to six', gcd(content, 6) == 1)
        check('guaranteed Gaussian content', content % ak == 0)
        if t == 0:
            check('extra Gaussian content', content % (ak * (3**8 + 2**8)) == 0)
        height = abs(pair[0]) + 243 * abs(pair[1])
        scale = 3 ** (jp - 8 * m + 16)
        check(
            'two-sided ordinary height',
            2**11 * scale <= content * height <= 2**31 * scale,
        )
        check(
            'original-bank exact dyadic error',
            (pair[1] * f - pair[0]) % 2 ** (e + 1) == 2**e,
        )
        check('individual generator escapes every integer residue', pair[0] % 3 != 0)
    normal = primitive(evaluate(*combine(bs[0], bs[1]), m))
    normal_previous = primitive(scalar_pair(n, m - 1))
    check(
        'normal evaluation is scalar evaluation', normal == primitive(scalar_pair(n, m))
    )
    check('released second row is preceding normal row', pairs[1] == normal_previous)
    raw_normal = evaluate(*combine(bs[0], bs[1]), m)
    scalar_raw = scalar_pair(n, m)
    kappa = H ** (m - 1) * (1 - H**k) / C
    check(
        'normal proportionality includes numerator',
        raw_normal == tuple(kappa * x for x in scalar_raw),
    )
    cross = normal[0] * normal_previous[1] - normal[1] * normal_previous[0]
    check('adjacent scalar cross valuation', valuation(cross, 2) == e)
    u = F(pairs[0][0] * normal_previous[1] - pairs[0][1] * normal_previous[0], cross)
    v = F(normal[0] * pairs[0][1] - normal[1] * pairs[0][0], cross)
    check(
        'exact dyadic span coefficients', valuation(u, 2) == 8 and valuation(v, 2) == 0
    )
    check(
        'exact rational row reconstruction',
        all(u * normal[j] + v * normal_previous[j] == pairs[0][j] for j in (0, 1)),
    )
    cross_pencil = pairs[0][0] * pairs[1][1] - pairs[0][1] * pairs[1][0]
    check('released cross valuation', valuation(cross_pencil, 2) == e + 8)
    raw_rows = [
        (sum(coefficient(q0, q1, j) for j in range(m)), sum(q0), delta)
        for q0, q1, delta in bs
    ]
    aa, bb, cc = raw_rows
    determinant = (
        aa[0] * (bb[1] * cc[2] - bb[2] * cc[1])
        - aa[1] * (bb[0] * cc[2] - bb[2] * cc[0])
        + aa[2] * (bb[0] * cc[1] - bb[1] * cc[0])
    )
    k0 = m + 2 * n - 1
    expected = Z**k0 * H ** (k0 * (k0 - 1) + 2 * m - 3 - k * (k - 1) // 2) / C
    expected *= (1 - H**k) ** 2
    product = 1
    for j in range(1, k):
        expected *= 1 - H**j
        product *= 3 ** (8 * j) - 2 ** (8 * j)
    check('exact complete three-basis minor', determinant == expected)
    minors = [
        cross_pencil,
        cross,
        pairs[0][0] * normal[1] - pairs[0][1] * normal[0],
    ]
    index = gcd(*minors)
    exponent3 = 8 * (m - n - 1) ** 2 + 7 * (m - n - 1) - 5
    check(
        'all-pairings exact index valuations',
        valuation(index, 2) == e and valuation(index, 3) == exponent3,
    )
    delta_gcd = gcd(*(delta.numerator for _, _, delta in bs))
    delta_gcd //= 2 ** valuation(delta_gcd, 2) * 3 ** valuation(delta_gcd, 3)
    omega = index // 2**e // 3**exponent3
    check('all-pairings odd index divisor', (product * delta_gcd) % omega == 0)
    if n == 9:
        check('actual residual gcd-one counterexample', delta_gcd % 13 == 0)
    print(f'N={n}, m={m}: E={e}; normalization, scalar reduction and height checked')


def main() -> None:
    """Run the polynomial and rational reconstruction grids."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    polynomial_identities(6 if args.quick else 13)
    for n in (3, 4) if args.quick else (3, 4, 6, 8, 9, 12):
        for m in sorted({n + 3, 2 * n, 3 * n}):
            case(n, m)
    print(f'L3442 exact checks passed: {CHECKS}')


if __name__ == '__main__':
    main()
