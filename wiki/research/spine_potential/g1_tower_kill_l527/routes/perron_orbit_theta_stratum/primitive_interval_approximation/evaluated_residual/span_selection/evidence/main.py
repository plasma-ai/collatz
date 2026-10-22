"""Exact controls for moment-separated pairs and positive inflation.

Default and --quick run the same fixed inputs. All arithmetic is integral or
rational, and every witness is reconstructed here. No search, LP solver,
lattice reduction, cached success, or private input is used. The owning pages
prove the unbounded statements; these finite controls test their identities.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, isqrt, lcm

from tools import Checker, evidence_parser


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Multiply polynomials in increasing coefficient order."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                result[i + j] += a * b
    return result


def subtract(left: list[int], right: list[int]) -> list[int]:
    """Subtract with zero extension."""
    return [
        (left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0)
        for i in range(max(len(left), len(right)))
    ]


def evaluate(poly: list[int], point: Fraction) -> Fraction:
    """Evaluate exactly by Horner's rule."""
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value * point + coefficient
    return value


def integral(poly: list[int], moment: int = 0) -> Fraction:
    """Integrate z^moment times the polynomial on [0,1/2]."""
    return sum(
        (
            Fraction(value, (i + moment + 1) * 2 ** (i + moment + 1))
            for i, value in enumerate(poly)
        ),
        Fraction(0),
    )


def coefficients(bits: list[int]) -> list[int]:
    """Construct the exact binary-ratio word."""
    result = [1]
    for bit in bits:
        result.append(result[-1] << bit)
    return result


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Evaluate the fixed four-by-four minors used below."""
    if not matrix:
        return Fraction(1)
    return sum(
        (
            (-1) ** j
            * value
            * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
            for j, value in enumerate(matrix[0])
        ),
        Fraction(0),
    )


def moment_multiplier(poly: list[int]) -> list[int]:
    """Construct a primitive cofactor vector for four moment equations."""
    matrix = [[integral(poly, j + t) for t in range(5)] for j in range(4)]
    vector = [
        (-1) ** t * determinant([row[:t] + row[t + 1 :] for row in matrix])
        for t in range(5)
    ]
    scale = lcm(*(value.denominator for value in vector))
    integers = [int(value * scale) for value in vector]
    divisor = gcd(*integers)
    if not divisor:
        raise ValueError('the specified moment matrix has insufficient rank')
    if integers[-1] < 0:
        divisor = -divisor
    return [value // divisor for value in integers]


def divide_linear(poly: list[int], root: list[int]) -> list[int]:
    """Divide an exactly divisible polynomial by a primitive linear factor."""
    result = [0] * (len(poly) - 1)
    remainder = poly[:]
    for i in range(len(poly) - 1, 0, -1):
        quotient, residue = divmod(remainder[i], root[1])
        if residue:
            raise ValueError('nonintegral linear quotient')
        result[i - 1] = quotient
        remainder[i] -= root[1] * quotient
        remainder[i - 1] -= root[0] * quotient
    if any(remainder):
        raise ValueError('nonzero linear remainder')
    return result


def bernstein(poly: list[int], degree: int) -> list[int]:
    """Return coordinates in z^j(1-2z)^(degree-j)."""
    return [
        sum(
            poly[i] * comb(degree - i, j - i) * 2 ** (j - i)
            for i in range(min(j + 1, len(poly)))
        )
        for j in range(degree + 1)
    ]


def moment_controls(checks: Checker) -> None:
    """Reconstruct one independent pair, its moments and actual cancellation."""
    bits = list(map(int, '0010011110010110010'))
    c = coefficients(bits)
    base = [
        (
            [3, 7, 5, 0, 0, 6, -12, -28, 16, 120, 96],
            [3, 4, -2, -8, -4, 8, -16, -32, 0, 64, 0],
        ),
        (
            [12, 15, 7, -7, 12, 0, -42, -84, 164, 256, 120],
            [12, 3, -8, -26, 16, -4, -40, -112, 160, 0, 64],
        ),
    ]
    base_det = subtract(
        multiply(base[0][0], base[1][1]), multiply(base[1][0], base[0][1])
    )
    checks.check(
        'base determinant is a nonzero multiple of z^20',
        not any(base_det[:20]) and base_det[20] != 0,
    )
    checks.check(
        'base pair has degrees ten and ten',
        all(max(len(p), len(q)) == 11 for p, q in base),
    )
    root, point = [-128, 729], Fraction(128, 729)
    checks.check(
        'actual depth-six point',
        root[1] == 3**6 and root[0] == -(1 << ((3**6).bit_length() - 3)),
    )
    normalized = []
    for index, (p, q) in enumerate(base):
        checks.check(
            f'base {index}: contact', not any(subtract(multiply(q, c), p)[:20])
        )
        factor = root if index == 0 else [1]
        multiplier = moment_multiplier(multiply(q, factor))
        p, q = (multiply(multiply(poly, factor), multiplier) for poly in (p, q))
        checks.check(f'moment {index}: degree below contact', max(len(p), len(q)) <= 16)
        checks.check(
            f'moment {index}: full contact', not any(subtract(multiply(q, c), p)[:20])
        )
        checks.check(
            f'moment {index}: four vanishing moments',
            all(integral(q, j) == 0 for j in range(4)),
        )
        q_samples = [evaluate(q, Fraction(j, 64)) for j in range(1, 32)]
        checks.check(
            f'moment {index}: explicit opposite signs',
            min(q_samples) < 0 < max(q_samples),
        )
        valuations = 0
        while evaluate(p, point) == 0 and evaluate(q, point) == 0:
            old_height = max(abs(value) for value in p + q)
            p, q = (divide_linear(poly, root) for poly in (p, q))
            checks.check(
                f'moment {index}: division height',
                max(abs(value) for value in p + q) * (729 - 128) <= old_height,
            )
            valuations += 1
        checks.check(f'moment {index}: exact common order', valuations == 1 - index)
        checks.check(
            f'normalized {index}: contact', not any(subtract(multiply(q, c), p)[:20])
        )
        checks.check(
            f'normalized {index}: nonzero evaluation',
            evaluate(p, point) != 0 or evaluate(q, point) != 0,
        )
        for shift in (0, 1):
            checks.check(
                f'normalized {index}/{shift}: weighted moment',
                integral(multiply(multiply(root, root), q), shift) == 0,
            )
        normalized.append((p, q))
    determinant_after = subtract(
        multiply(normalized[0][0], normalized[1][1]),
        multiply(normalized[1][0], normalized[0][1]),
    )
    checks.check('normalized pair remains formally independent', any(determinant_after))
    collapsed = [
        subtract(left, [-value for value in multiply(root, right)])
        for left, right in zip(normalized[0], normalized[1], strict=True)
    ]
    checks.check(
        'collapsed row: full contact',
        not any(subtract(multiply(collapsed[1], c), collapsed[0])[:20]),
    )
    checks.check(
        'collapsed row: equal nonzero evaluations',
        all(
            evaluate(left, point) == evaluate(right, point)
            for left, right in zip(normalized[0], collapsed, strict=True)
        )
        and evaluate(normalized[0][1], point) != 0,
    )
    collapsed_det = subtract(
        multiply(normalized[0][0], collapsed[1]),
        multiply(collapsed[0], normalized[0][1]),
    )
    checks.check(
        'collapsed pair: formal determinant and actual root',
        any(collapsed_det)
        and not any(subtract(collapsed_det, multiply(root, determinant_after)))
        and evaluate(collapsed_det, point) == 0,
    )
    checks.check(
        'collapsed row: scalar weighted separator',
        integral(multiply(multiply(root, root), collapsed[1])) == 0,
    )
    checks.check(
        'collapsed row: degree and coefficient price',
        max(len(poly) for poly in collapsed)
        <= max(len(poly) for row in normalized for poly in row) + 1
        and max(abs(value) for poly in collapsed for value in poly)
        <= (1 + 729 + 128)
        * max(abs(value) for row in normalized for poly in row for value in poly),
    )
    checks.check(
        'collapsed row: subtraction and division recover the other row',
        all(
            not any(subtract(divide_linear(subtract(new, old), root), original))
            for new, old, original in zip(
                collapsed, normalized[0], normalized[1], strict=True
            )
        ),
    )
    checks.check(
        'all degree-one combinations have degree below contact',
        max(len(poly) for row in normalized for poly in row) + 1 <= 20,
    )
    mutated = normalized[1][1][:]
    mutated[0] += 1
    checks.check(
        'mutation breaks the weighted separator',
        integral(multiply(multiply(root, root), mutated)) != 0,
    )
    checks.check(
        'mutation breaks contact',
        any(subtract(multiply(mutated, c), normalized[1][0])[:20]),
    )

    ell, m = 15, 3
    n = ell + m + 1
    scale = 2**n * lcm(*range(1, n + 1))
    a = [
        [Fraction(c[ell + 1 + h - i], c[ell + 1 - i]) for i in range(ell + 1)]
        for h in range(len(c) - ell - 1)
    ]
    b = [
        [
            Fraction(
                scale * c[ell + 1], (i + j + 1) * 2 ** (i + j + 1) * c[ell + 1 - i]
            )
            for i in range(ell + 1)
        ]
        for j in range(m + 1)
    ]
    checks.check(
        'normalized contact entries are integral with row bounds',
        all(
            value.denominator == 1 and 1 <= value <= 2**h
            for h, row in enumerate(a)
            for value in row
        ),
    )
    checks.check(
        'cleared moment entries are positive integers within bound',
        all(
            value.denominator == 1 and 1 <= value <= 2 ** (4 * n)
            for row in b
            for value in row
        ),
    )


def price_controls(checks: Checker) -> None:
    """Check finite exact bounds without constructing enormous row matrices."""
    for n in range(1, 97):
        value = lcm(*range(1, n + 1))
        checks.check(f'lcm {n}: bound', value <= 2 ** (3 * n))
        if n >= 3:
            half = (n + 1) // 2
            checks.check(
                f'lcm {n}: binomial divisibility',
                comb(n, n // 2) % (value // lcm(*range(1, half + 1))) == 0,
            )
    for n, expected in (
        (64, False),
        (256, False),
        (1024, True),
        (4096, True),
        (16384, True),
    ):
        d = n + 6
        count = (16 * (1 << n) + d - 1) // d
        tau = isqrt(d) + (isqrt(d) ** 2 < d)
        delta = (count + tau - 1) // tau
        ell = 5 * count // 8 + delta
        r, u, m = count - ell - 1, ell + 1, delta // 4
        big_n = ell + m + 1
        # This integer E is an upper bound for the page's real-valued E.
        exponent = (
            r * (r - 1) // 2 + (r + m + 1) * (1 + u.bit_length()) + 4 * big_n * (m + 1)
        )
        h = exponent // (delta - m) + 1
        log_c_upper = ell + 1 + u.bit_length() + h
        # D-x > 2^(floor(3d/2)-1), using 3^2 > 2^3 and x<D/4.
        order_upper = log_c_upper // (3 * d // 2 - 1)
        shift = delta // 16
        checks.check(
            f'price n={n}: positive outside-span slack',
            delta > m and h * (delta - m) > exponent,
        )
        checks.check(f'price n={n}: degree below contact', ell + shift < count)
        checks.check(
            f'price n={n}: weighted-moment sufficient bound',
            (2 * order_upper + shift + 1 <= m) == expected,
        )


def substitute(poly: list[int], t: int) -> list[int]:
    """Substitute 2^(t-1) z^t, preserving all coefficients exactly."""
    result = [0] * ((len(poly) - 1) * t + 1)
    for j, value in enumerate(poly):
        result[j * t] = value * 2 ** ((t - 1) * j)
    return result


def inflation_controls(checks: Checker) -> None:
    """Check the fixed endpoint-factor row and all prescribed inflations."""
    bits = list(map(int, '000001000001010101000'))
    p = [
        355658456,
        -1922408240,
        -198709743,
        18500142689,
        -32244006401,
        -11647671425,
        66151117399,
        -37972309937,
        -1947863792,
        -11534449440,
        29469638014,
        -47697573122,
        59067086510,
        -39170778466,
    ]
    q = [
        355658456,
        -2278066696,
        1723698497,
        18698852432,
        -50744149090,
        20596334976,
        77443130368,
        -101845360640,
        34300747648,
        -28285438080,
        91748236544,
        -97763546112,
        28610212352,
        8163629056,
    ]
    beta = [
        355658456,
        6969053160,
        58015536065,
        268957158950,
        761781920570,
        1353426724740,
        1476365348224,
        904298953344,
        236409487168,
        0,
        0,
        0,
        0,
        0,
    ]
    c = coefficients(bits)
    checks.check('base inflation word has length 22', len(c) == 22)
    checks.check(
        'base inflation row has contact 22', not any(subtract(multiply(q, c), p)[:22])
    )
    checks.check('base inflation Bernstein coordinates', bernstein(q, 13) == beta)
    checks.check(
        'base inflation endpoint factor',
        evaluate(q, Fraction(1, 2)) == 0 and beta[-1] == 0,
    )
    quotient = divide_linear(q, [1, -2])
    c0, bsum = max(abs(value) for value in p + q), sum(beta)
    for t in (1, 2, 3, 4, 8, 16, 32):
        inflated = [value for bit in bits for value in [*([1] * (t - 1)), bit]] + [
            1
        ] * (t - 1)
        ci = coefficients(inflated)
        pi = substitute(p, t)
        qi = multiply([1, -2], substitute(quotient, t))
        series_factor = [2**i for i in range(t)]
        count, degree = 22 * t, 13 * t
        checks.check(
            f'inflation {t}: exact coefficient decomposition',
            multiply(series_factor, substitute(c, t)) == ci,
        )
        checks.check(
            f'inflation {t}: exact cancelled denominator',
            multiply(qi, series_factor) == substitute(q, t),
        )
        checks.check(
            f'inflation {t}: full contact',
            not any(subtract(multiply(qi, ci), pi)[:count]),
        )
        checks.check(
            f'inflation {t}: degrees', len(pi) <= degree + 1 and len(qi) <= 12 * t + 2
        )
        checks.check(
            f'inflation {t}: cone at full row degree',
            min(bernstein(qi, degree)) >= 0 and any(qi),
        )
        checks.check(
            f'inflation {t}: numerator price',
            max(abs(value) for value in pi) <= c0 * 2 ** ((t - 1) * 13),
        )
        checks.check(
            f'inflation {t}: denominator price',
            max(abs(value) for value in qi) <= 3 * bsum * 2 ** ((t + 1) * 12),
        )
        for cut in range(22):
            shorter = count - cut
            if shorter > degree:
                checks.check(
                    f'inflation {t}/{cut}: truncated contact',
                    not any(subtract(multiply(qi, ci[:shorter]), pi)[:shorter]),
                )
                checks.check(
                    f'inflation {t}/{cut}: stated degree slack',
                    22 * degree <= 13 * shorter + 22 * 13,
                )
        for depth in (6, 17):
            denominator = 3**depth
            point = Fraction(1 << (denominator.bit_length() - 3), denominator)
            norm = sum(
                (Fraction(abs(value), 2**j) for j, value in enumerate(qi)), Fraction(0)
            )
            checks.check(
                f'inflation {t}/{depth}: relative width',
                evaluate(qi, point) >= norm / 4**degree > 0,
            )
    mutant = q[:]
    mutant[-1] += 1
    checks.check(
        'endpoint mutation prevents t=2 cancellation',
        evaluate(substitute(mutant, 2), Fraction(-1, 2)) != 0,
    )
    changed_bits = bits[:]
    changed_bits[0] = 1
    checks.check(
        'word mutation breaks the stated row contact',
        any(subtract(multiply(q, coefficients(changed_bits)), p)[:22]),
    )


def main() -> int:
    """Run all checks, including under Python optimization."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    moment_controls(checks)
    price_controls(checks)
    inflation_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
