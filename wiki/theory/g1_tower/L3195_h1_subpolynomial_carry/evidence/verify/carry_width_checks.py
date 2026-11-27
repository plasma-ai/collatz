# evidence: entry
"""Exact finite fixtures for the carry-to-width reading.

Run from the repository root with uv run --no-sync python -O <this file>.
Both default and --quick run the same small fixtures, typically under a second.
The six starts and eight seed-seven carry coefficients are specified below.
Checks use integers and Fractions; no source file, frozen output, or hash is read.
The fixtures do not certify infinite behavior or the universal H1 conclusion.
"""

import sys
from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(x):
    if not x:
        raise ValueError("zero has no finite valuation")
    x = abs(x)
    return (x & -x).bit_length() - 1


def prefix(seed, length):
    xs = [seed]
    for _ in range(length):
        xs.append(step(xs[-1]))
    return xs


def carry_coefficients(seed, number):
    x, evens, previous = seed, 0, 0
    coefficients = []
    while len(coefficients) < number:
        if x % 2:
            coefficients.append(2**evens - 2**previous)
            previous = evens
        else:
            evens += 1
        x = step(x)
    return coefficients


def image(p, c):
    n = len(p) - 1
    alpha = sum(p[i] * 2**i * 3 ** (n - i) for i in range(n + 1))
    beta = sum(
        p[i] * c[j] * 2 ** (i + j) * 3 ** (n - i - j)
        for i in range(n + 1)
        for j in range(n - i + 1)
    )
    return alpha, beta


def cost(p):
    n = len(p) - 1
    return sum(abs(p[i]) * 2**i * 3 ** (n - i) for i in range(n + 1))


def is_kernel(p, c, cutoff):
    n = len(p) - 1
    return all(
        sum(p[i] * c[j - i] for i in range(n + 1)) == 0
        for j in range(n + 1, cutoff)
    )


def main():
    evidence_parser("Check the exact finite carry-to-width fixtures.").parse_args()
    check = Checker()
    require(3**15 < 2**24, "gap discount integer certificate")
    require(3**24 < 2**39, "ordinary-word compression certificate")
    require(5**40 < 2**55 * 3**24, "exceptional-word certificate")
    require(3**40 < 2**79, "terminal correction certificate")
    require(27 < 32 < 125, "multiplier-specific gap compression")
    check.check("exact compression certificates and multiplier control", True)

    for seed in (1, 2, 7, 27, 97, 2**32 * 7):
        xs = prefix(seed, 140)
        a = product_x = product_y = F(1)
        for x in xs:
            omega = F(x + 1, seed + 1) / a
            require(F(x, seed) / a == product_x, "x-coordinate product")
            require(omega == product_y, "y-coordinate product")
            require(
                omega == F(seed, seed + 1) * F(x + 1, x) * product_x,
                "fixed-source coordinate conversion",
            )
            require(
                omega <= F(2 * seed, seed + 1) * product_x,
                "positive-integer factor at most two",
            )
            if x % 2:
                a *= F(3, 2)
                product_x *= 1 + F(1, 3 * x)
            else:
                a /= 2
                product_y *= 1 + F(1, x + 1)
    check.check("both products and fixed-source conversion on six integer starts", True)

    c = carry_coefficients(7, 8)
    require(c == [0, 0, 0, 1, 6, 56, 64, 128], "seed-seven bank")
    p = [1, -6, 6, 1]
    require(is_kernel(p, c, 5), "root belongs to K_(3,5)")
    require(image(p, c) == (-1, 8), "root has primitive full image")
    require(cost(p) == 215, "root cost")
    require(8 * image(p, c)[0] + image(p, c)[1] == 0, "actual root")
    for seed in (1, 7, 15):
        alpha, beta = image(p, c)
        require(
            -F(9, 4096) * (alpha * (seed + 1) + beta)
            == F(9 * (seed - 7), 4096),
            "the recorded root is the same affine zero",
        )
    check.check("actual seed-seven bank and affine root", True)

    def h(a, b):
        return F(135, 8) * abs(b) + abs(a + F(81, 8) * b)

    rational_lift = [F(0), F(0), F(1, 12), F(0)]
    require(image(rational_lift, c) == (1, 0), "rational primitive lift")
    require(cost(rational_lift) == h(1, 0) == 1, "optimal rational cost")
    require(all((12 * u).denominator == 1 for u in rational_lift), "cleared denominators")
    cleared = [int(12 * u) for u in rational_lift]
    a, b = image(cleared, c)
    require((a, b) == (12, 0), "clearing preserves exact image scale")
    g = gcd(a, b)
    gain = F(2 ** v2(8 * a + b) * (g // 2 ** v2(g)), cost(cleared))
    require(g == 12 and gain == 8, "odd content cancels too")
    require(F(2 ** v2(8), h(1, 0)) == gain, "quotient gain identity")
    require(gcd(12, 8) == 4, "primitive target has no integral lift")
    for factor in (2, 3, 6, 15):
        scaled = [factor * u for u in cleared]
        a, b = image(scaled, c)
        g = gcd(a, b)
        scaled_gain = F(
            2 ** v2(8 * a + b) * (g // 2 ** v2(g)), cost(scaled)
        )
        require(scaled_gain == gain, "full-content scale invariance")
    check.check("optimal rational lift, odd content, and scale invariance", True)

    # Exact weighted-l1 dual widths after solving the bank equations.
    width_34 = max(F(224, 27), F(144, 18), F(96, 12), F(64, 8))
    width_35 = max(F(640, 135), F(96, 12), F(64, 8))
    width_36 = max(F(2560, 375), F(64, 8))
    rank_one = [1, -6, -20, 392]
    require(is_kernel(rank_one, c, 7), "rank-one bank generator")
    require(image(rank_one, c) == (2815, 8), "rank-one image")
    require(cost(rank_one) == 3511, "rank-one cost")
    width_37 = F(22528, 3511)
    gain_37 = F(2 ** v2(22528), 3511)
    require(gain_37 < width_37, "rank one does not give supremum equality")
    require(not is_kernel(rank_one, c, 8), "next constraint kills this bank")
    require(width_34 >= width_35 >= width_36 >= width_37, "cutoff monotonicity")
    xs = prefix(7, 4)
    source_upper = F(xs[4] + 1) / (F(3, 2) ** 3 / 2)
    require(source_upper == F(224, 27) == width_34, "source bank calibration")
    require(width_35 == width_36 == 8 <= source_upper, "uniform-N ceiling")
    check.check("cutoffs N=4..8, exact widths, and rank-one exception", True)

    # The complete-gap envelope tests every word starting with an even step.
    for length in range(1, 11):
        for tail in range(2 ** (length - 1)):
            offset = F(1, 2)
            for position in range(length - 1):
                odd = (tail >> position) & 1
                offset = F(3, 2) * offset if odd else (offset + 1) / 2
            require(offset <= F(1, 3) * F(3, 2) ** length, "whole-gap envelope")
    minus_y = 10 - 1
    require(step(10) - 1 == F(minus_y - 1, 2), "negative even offset")
    check.check("all first-even gap words through length ten and negative offset", True)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
