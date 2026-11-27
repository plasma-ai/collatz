"""Exact first tests for the period-two perturbed affine code.

Reports failures, singular systems and unproved tails without treating them as
theorems about every possible approximant. All arithmetic is rational.
"""

from fractions import Fraction as F
from math import gcd, lcm

from .adaptive import solve, v2
from .common import require as check
from .structured import gaussian


def primitive_form(Q, f, m, known_tail_increment):
    n = len(Q) - 1

    def coeff(t):
        return sum((Q[k] * f[t - k] for k in range(min(n, t) + 1)), F(0))

    qv = sum(Q, F(0))
    pv = sum((coeff(t) for t in range(m + 1)), F(0))
    clearing = lcm(qv.denominator, pv.denominator)
    A, B = int(clearing * qv), int(clearing * pv)
    content = gcd(A, B)
    check(content != 0, "zero evaluated form")
    scale = F(clearing, content)
    A, B = A // content, B // content
    values = [(v2(scale * coeff(t)), t) for t in range(m + 1, len(f)) if coeff(t)]
    least = min(v for v, t in values)
    first = [t for v, t in values if v == least]
    tail = min(
        v2(scale * Q[k]) + v2(f[-1 - k]) + known_tail_increment
        for k in range(n + 1)
        if Q[k]
    )
    bits = max(abs(A).bit_length(), abs(B).bit_length())
    return {
        "m": m,
        "n": n,
        "height_bits": bits,
        "remainder_v2": least,
        "least_terms": first,
        "tail_lower_v2": tail,
        "valuation_certified": len(first) == 1 and tail > least,
        "margin": least - bits,
    }


def scalar_pade(f, m, n, tail_increment):
    qs = solve(
        [[f[t - k] for k in range(1, n + 1)] for t in range(m + 1, m + n + 1)],
        [-f[t] for t in range(m + 1, m + n + 1)],
    )
    if qs is None:
        return {"m": m, "n": n, "singular": True}
    Q = [F(1)] + qs
    check(
        all(
            sum((Q[k] * f[t - k] for k in range(n + 1)), F(0)) == 0
            for t in range(m + 1, m + n + 1)
        ),
        "Pade cancellation",
    )
    return primitive_form(Q, f, m, tail_increment)


def run_suite():
    x = F(2, 3)
    b, d, e = 20, 1, 1
    q, u, c = x**d, 2**11 * x**b, x**e
    f = [q ** (i * (i - 1) // 2) * u**i * (c if i % 2 else 1) for i in range(181)]
    direct = [F(1)]
    for i in range(180):
        k = b + d * i + e * (-1) ** i
        direct.append(direct[-1] * F(2 ** (k + 11), 3**k))
    check(f == direct, "alternating cumulative exponent")
    g = [f[2 * i] + f[2 * i + 1] for i in range(90)]
    qq = q**4
    uu = u * u * q
    check(
        g
        == [
            qq ** (i * (i - 1) // 2) * uu**i * (1 + c * u * q ** (2 * i))
            for i in range(90)
        ],
        "paired coefficient identity",
    )
    # v2(g_i)=v2(f_2i); the parenthesis is odd and the gaps are >=60.
    check(all(v2(g[i]) == v2(f[2 * i]) for i in range(90)), "paired valuation")
    grouped = [scalar_pade(g, 3 * r, 2 * r, 60) for r in range(1, 9)]
    shapes = [
        scalar_pade(g, m, n, 60)
        for m, n in [
            (16, 4),
            (16, 8),
            (18, 6),
            (20, 5),
            (20, 10),
            (24, 6),
            (24, 8),
            (24, 12),
            (28, 7),
            (28, 14),
            (30, 10),
        ]
    ]
    # A common even denominator separately cancels the two phases.
    even = []
    for s in range(1, 21):
        m = 4 * s
        gb = gaussian(s, q * q)
        Q = [F(0)] * (2 * s + 1)
        for j in range(s + 1):
            Q[2 * j] = (-1) ** j * gb[j] * q ** (j * (2 * m - j)) * u ** (2 * j)
        for t in range(m + 1, m + s + 1):
            check(
                sum((Q[k] * f[t - k] for k in range(2 * s + 1)), F(0)) == 0,
                "common even cancellation",
            )
        row = primitive_form(Q, f, m, 30)
        expected = d * (m * (m + 1) // 2 + m * s - s * (s + 1) // 2) + (b + 11) * (
            m + s + 1
        )
        if (m + s + 1) % 2:
            expected += e
        # The unscaled remainder has this exact valuation; primitive scaling
        # can remove a rational common factor, reported separately above.
        coeff = sum((Q[k] * f[m + s + 1 - k] for k in range(2 * s + 1)), F(0))
        check(v2(coeff) == expected, "common even leading valuation")
        row.update(s=s, unscaled_leading_v2=expected)
        even.append(row)
    check(
        all(r.get("valuation_certified", False) for r in grouped + shapes + even),
        "all paired and even remainder valuations certified",
    )
    for row, height, val, index, tail in [
        (grouped[2], 1482, 1404, 16, 19495),
        (even[12], 4017, 4009, 66, 18574),
    ]:
        check(
            row["height_bits"] == height and row["remainder_v2"] == val,
            "specified paired counterexample",
        )
        check(
            row["margin"] == val - height and row["margin"] < 0,
            "negative paired margin",
        )
        check(
            row["least_terms"] == [index] and row["tail_lower_v2"] == tail,
            "specified paired tail certificate",
        )
    return {"grouped": grouped, "shapes": shapes, "even": even}
