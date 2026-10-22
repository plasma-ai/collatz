"""Exact controls for dyadic normalization and denominator recovery.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence/main.py

The default runs the full deterministic check in a few seconds, using only
Python exact integers/rationals and the repository Checker. It also works
under python -O. The general identities and infinite-family conclusions
are proved on the owning page; finite controls do not certify them or
exclude any positive integer cycle.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def numerator(word, carries=None):
    """Constant numerator of the full affine composition."""
    if carries is None:
        carries = (1,) * len(word)
    value, power = 0, 1
    for exponent, carry in zip(word, carries, strict=True):
        value = 3 * value + power * carry
        power <<= exponent
    return value


def primitive(word):
    return all(
        len(word) % d or word != word[:d] * (len(word) // d)
        for d in range(1, len(word))
    )


def cycle(word):
    delta = (1 << sum(word)) - 3 ** len(word)
    if delta <= 0:
        raise ValueError("The positive rational domain requires Delta > 0.")
    values = [Fraction(numerator(word), delta)]
    for exponent in word:
        values.append((3 * values[-1] + 1) / (1 << exponent))
    if values.pop() != values[0]:
        raise ValueError("Affine composition did not close.")
    return delta, tuple(values)


def log_floor(x):
    """Exact floor(log2(x)) for rational x >= 1."""
    if x < 1:
        raise ValueError("The normalized domain requires x >= 1.")
    height = x.numerator.bit_length() - x.denominator.bit_length()
    return height - int(x.numerator < (x.denominator << height))


def normalize(word, values, h):
    heights = tuple(log_floor(x) - h + 1 for x in values)
    if min(heights) < 0:
        raise ValueError("The width exceeds the least-row width.")
    rows = tuple(int(x / (1 << b)) for x, b in zip(values, heights, strict=True))
    remainders = tuple(
        x - (1 << b) * q for x, b, q in zip(values, heights, rows, strict=True)
    )
    slopes = tuple(
        word[i] + heights[(i + 1) % len(word)] - heights[i]
        for i in range(len(word))
    )
    carries = tuple(
        (1 << slopes[i]) * rows[(i + 1) % len(word)] - 3 * rows[i]
        for i in range(len(word))
    )
    return heights, rows, remainders, slopes, carries


def invariants(word, values, h, delta):
    b, q, r, a, carries = normalize(word, values, h)
    size = len(word)
    signed_numerator = numerator(a, carries)
    rho = numerator(word)
    return {
        "width and remainder domains": all(
            1 << (h - 1) <= q[i] < 1 << h and 0 <= r[i] < 1 << b[i]
            for i in range(size)
        ),
        "two-letter slopes and unchanged exponent sum": (
            all(t in (1, 2) for t in a) and sum(a) == sum(word)
        ),
        "local signed-carry recovery": all(
            (1 << b[i]) * carries[i]
            == 3 * r[i] + 1 - (1 << word[i]) * r[(i + 1) % size]
            for i in range(size)
        ),
        "bounded rational carries": all(
            1 - (1 << t) <= c <= 3 for t, c in zip(a, carries, strict=True)
        ),
        "integral quotient closure": signed_numerator == delta * q[0],
        "original numerator recovery": (
            rho == (1 << b[0]) * signed_numerator + delta * r[0]
        ),
        "exact denominator retention": (
            r[0].denominator == delta // gcd(delta, rho)
        ),
        "least-row zero-remainder criterion": (
            h != log_floor(values[0]) + 1
            or (b[0] == 0 and ((r[0] == 0) == (rho % delta == 0)))
        ),
    }


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    totals = {}
    count = 0
    for size in range(1, 9):
        for word in product(range(1, 5), repeat=size):
            if not primitive(word) or (1 << sum(word)) <= 3**size:
                continue
            delta, values = cycle(word)
            if min(values) < 1:
                continue
            cut = values.index(min(values))
            word = word[cut:] + word[:cut]
            delta, values = cycle(word)
            for h in sorted({1, log_floor(values[0]) + 1}):
                for name, passed in invariants(word, values, h, delta).items():
                    totals[name] = totals.get(name, True) and passed
                count += 1
    check.check("complete bounded domain: 3948 quotient instances", count == 3948)
    for name, passed in totals.items():
        check.check(name, passed)

    word = (1, 1, 1, 2, 1, 4)
    delta, values = cycle(word)
    b, q, r, a, carries = normalize(word, values, 2)
    check.check(
        "primitive false-period witness: original data",
        primitive(word)
        and (delta, numerator(word), gcd(delta, numerator(word))) == (295, 745, 5)
        and values == tuple(Fraction(t, 59) for t in (149, 253, 409, 643, 497, 775)),
    )
    check.check(
        "primitive false-period witness: exact normalized data",
        b == (0, 1, 1, 2, 2, 2)
        and q == (2, 2, 3, 2, 2, 3)
        and a == (2, 1, 2, 2, 1, 2)
        and carries == (2, 0, -1, 2, 0, -1)
        and r == tuple(Fraction(t, 59) for t in (31, 17, 55, 171, 25, 67)),
    )
    check.check(
        "quotient period deletion loses full-state matching",
        all(v[:3] == v[3:] for v in (q, a, carries))
        and b[:3] != b[3:]
        and r[:3] != r[3:]
        and (1 << sum(a[:3])) - 3**3 == 5
        and numerator(a[:3], carries[:3]) == 10
        and r[0].denominator == 59,
    )
    check.check(
        "omitting the remainder breaks numerator recovery",
        numerator(word) != (1 << b[0]) * numerator(a, carries)
        and numerator(word) == (1 << b[0]) * numerator(a, carries) + delta * r[0],
    )
    altered = (carries[0] + 1,) + carries[1:]
    check.check(
        "carry mutation breaks closure and local recovery",
        numerator(a, altered) != delta * q[0]
        and (1 << b[0]) * altered[0] != 3 * r[0] + 1 - (1 << word[0]) * r[1],
    )

    family_ok = True
    for size in range(8, 257):
        word = (1,) + (2,) * (size - 1)
        delta, values = cycle(word)
        exponent_sum = 2 * size - 1
        rho = (1 << exponent_sum) - 3 ** (size - 1)
        eta = Fraction(2 * 3 ** (size - 1), delta)
        b, q, r, a, carries = normalize(word, values, 1)
        explicit = (1 + eta,) + tuple(
            1 + Fraction(3, 4) ** (i - 1) * (1 + Fraction(3, 2) * eta)
            for i in range(1, size)
        )
        family_ok &= (
            primitive(word)
            and primitive(a)
            and numerator(word) == rho
            and gcd(delta, rho) == 1
            and delta > 1 << (exponent_sum - 1)
            and 0 < eta < Fraction(2, 9)
            and values == explicit
            and min(values) == values[0]
            and b == (0, 1) + (0,) * (size - 2)
            and q == (1,) * size
            and a == (2, 1) + (2,) * (size - 2)
            and carries == (1, -1) + (1,) * (size - 2)
            and numerator(a, carries) == delta
            and r[0] == eta
            and eta.denominator == delta
        )
    check.check("one-bit family: 249 exact controls for K=8,...,256", bool(family_ok))

    negative_ok = True
    for j in range(2, 65):
        m = 1 << j
        x, y = 2 * m - 1, 3 * m - 1
        q, next_q = x, y // 2
        negative_ok &= (
            x % 2 == y % 2 == 1
            and 3 * x + 1 == 2 * y
            and (log_floor(Fraction(x)) - j, log_floor(Fraction(y)) - j) == (0, 1)
            and next_q == 3 * m // 2 - 1
            and 4 * next_q - 3 * q == -1
        )
    check.check("negative carry on 63 actual integer steps", bool(negative_ok))

    values, word, b, q = (23, 35, 53, 5), (1, 1, 5), (2, 3, 3, 0), (5, 4, 6, 5)
    a = tuple(word[i] + b[i + 1] - b[i] for i in range(3))
    carries = tuple((1 << a[i]) * q[i + 1] - 3 * q[i] for i in range(3))
    check.check(
        "first-return quotient closes without full endpoint closure",
        all(3 * values[i] + 1 == (1 << word[i]) * values[i + 1] for i in range(3))
        and all(log_floor(Fraction(x)) - 2 == t for x, t in zip(values, b, strict=True))
        and all(x // (1 << t) == z for x, t, z in zip(values, b, q, strict=True))
        and (a, carries) == ((2, 1, 2), (1, 0, 2))
        and q[0] == q[-1]
        and values[0] != values[-1]
        and sum(a) == sum(word) + b[-1] - b[0] == 5,
    )
    delta, values = cycle((2,))
    check.check(
        "trivial integral cycle has exact zero remainder",
        delta == 1
        and values == (Fraction(1),)
        and normalize((2,), values, 1) == ((0,), (1,), (Fraction(0),), (2,), (1,)),
    )
    print(f"Checked {count} bounded quotient instances and 249 family controls.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
