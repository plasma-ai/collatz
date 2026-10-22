#!/usr/bin/env python3
"""Exact finite evidence for L973, not a proof of the unbounded statement.

Run from the repository root with uv run --no-sync python followed by this
path. Uses integers, Fraction and tools; writes nothing; takes under ten
seconds. The evidence index states the full finite domains. Every accepted
origin is executed with the actual map, separately from affine inversion.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def literal(start, length, c=1):
    """Use numerators for T_c; c=1 is the integer shortcut problem."""
    values, bits = [start], []
    for _ in range(length):
        x = values[-1]
        bits.append(x % 2)
        values.append((3 * x + c) // 2 if x % 2 else x // 2)
    return values, tuple(bits)


def carry(word):
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * 2**i
    return result


def inverse(endpoint, word, c=1):
    result = Fraction(endpoint)
    for bit in reversed(word):
        result = (2 * result - c) / 3 if bit else 2 * result
    return result


def block_words(r, b, t):
    if r < 2 or b < 1 or not 0 <= t < b:
        raise ValueError('invalid separator-transfer parameters')
    old = (1,) + (0,) * (b - 1) + (1,) * (r - 1)
    new = (1,) + (0,) * (b - t - 1) + (1,) * (r - 1) + (0,) * t
    return old, new


def transferred_debt(r, b, t, d, c=1):
    return Fraction(
        2 ** (b - t)
        * (2 ** (r - 1 + t) * d - c * (2**t - 1) * (3 ** (r - 1) - 2 ** (r - 1))),
        3**r,
    )


def valuation3(n):
    if not isinstance(n, int) or n <= 0:
        raise ValueError('valuation requires a positive integer')
    result = 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def finite_acceptance(check):
    identities = guards = clocks = height = True
    height_cases = 0
    counts = {'integral': 0, 'nonintegral': 0, 'positive': 0, 'negative': 0}
    for r in range(2, 7):
        for b in range(1, 9):
            for t in range(b):
                old, new = block_words(r, b, t)
                p, q = 2 ** len(old), 3**r
                n = carry(old) * pow(p, -1, q) % q + 4 * q
                x = inverse(n, old)
                old_values, old_bits = literal(int(x), len(old))
                guards &= x.denominator == 1 and old_bits == old and old_values[-1] == n
                clocks &= (
                    len(old) == len(new) == b + r - 1 and sum(old) == sum(new) == r
                )
                identities &= carry(old) == 2**b * (
                    3 ** (r - 1) - 2 ** (r - 1)
                ) + 3 ** (r - 1)
                identities &= carry(new) == 2 ** (b - t) * (
                    3 ** (r - 1) - 2 ** (r - 1)
                ) + 3 ** (r - 1)
                for d in range(-4, 5):
                    debt = transferred_debt(r, b, t, d)
                    y = inverse(n - d, new)
                    identities &= x - y == debt
                    integral = debt.denominator == 1
                    guards &= integral == (y.denominator == 1)
                    counts['integral' if integral else 'nonintegral'] += 1
                    counts['positive'] += debt > 0
                    counts['negative'] += debt < 0
                    if integral:
                        guards &= y > 0
                        values, bits = literal(int(y), len(new))
                        guards &= (
                            bits == new and values[-1] == n - d and min(values) > 0
                        )
                        if debt > 0:
                            height_cases += 1
                            height &= max(values) <= Fraction(3, 2) ** r * (x + 1) - 1
    check.check(
        'carry formula versus branchwise inverse, including signed debts', identities
    )
    check.check('actual parity guards and positive integer endpoints', guards)
    check.check(
        'every intermediate state of a decreasing accepted block has the stated bound',
        height
        and height_cases > 0
        and 37 < max(literal(35, 5)[0]) <= Fraction(3, 2) ** 2 * (37 + 1) - 1,
    )
    check.check('both shortcut clocks and odd counts are retained', clocks)
    check.check(
        'finite domain includes both guard outcomes and both debt signs',
        all(counts.values()),
    )


def unit_cases(check):
    classification = valuations = copied = True
    for r in range(2, 11):
        for b in range(1, 33):
            for t in range(b):
                debt = transferred_debt(r, b, t, 1)
                accepted = debt.denominator == 1 and debt > 0
                classification &= accepted == (r == 2 and t % 6 == 3)
                if accepted:
                    valuations &= valuation3(int(debt)) == valuation3(t) - 1
                    for s in range(6):
                        # Exponents vary: integrality depends only on the odd count.
                        total_clock = sum(range(1, s + 1))
                        earlier = debt * Fraction(2**total_clock, 3**s)
                        condition = t % (2 * 3 ** (s + 1)) == 3 ** (s + 1)
                        copied &= (earlier.denominator == 1) == condition
    check.check(
        'unit classification over every t in the declared r,b domain', classification
    )
    check.check('ternary valuation of every positive integral unit case', valuations)
    check.check(
        'further copied odd steps have the claimed divisibility boundary', copied
    )


def family_cases(check):
    # Values are retained witnesses, recomputed and then executed literally.
    expected = (
        (3, 5, 11, 37, 35, 2),
        (9, 12, 29, 4323, 4247, 76),
        (27, 31, 83, 2187251863, 2173995791, 13256072),
        (
            81,
            86,
            245,
            77848852779134639200832271,
            77689652671201848527619935,
            159200107932790673212336,
        ),
    )
    family = True
    for s, wanted in enumerate(expected):
        t, q = 3 ** (s + 1), 3 ** (s + 2)
        length = s + t + 2
        debt = Fraction(2 ** (s + 1) * (2**t + 1), q)
        n, m = 2**length - 1 + 3 * debt, 2**length - 1 + 2 * debt
        family &= debt.denominator == n.denominator == m.denominator == 1
        family &= (t, length, q + 2, n, m, debt) == wanted
        old, new = (1,) * (s + 1) + (0,) * t + (1,), (1,) * (s + 2) + (0,) * t
        xs, bs = literal(int(n), length)
        ys, cs = literal(int(m), length)
        family &= bs == old and cs == new and xs[-1] == q + 2 and ys[-1] == q + 1
        family &= n > m > 0 and min(xs) > 0 and min(ys) > 0
        family &= xs[-2] != q + 2 and ys[-2] != q + 1
    check.check(
        'four positive integer families: exact words, endpoints and clocks', family
    )
    old, new = block_words(2, 4, 3)
    correct = transferred_debt(2, 4, 3, 1)
    omitted_one = Fraction(2 ** len(old), 3 ** sum(new))
    check.check(
        'dropping the literal one changes the accepted debt',
        correct == 2 and omitted_one != correct,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    finite_acceptance(check)
    unit_cases(check)
    family_cases(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
