"""Replay the ordinary minimum witness with a noncontracting completed reset.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L8613_noncontracting_minimum_reset/evidence/main.py
Runtime is a few seconds or less. Exact arithmetic reconstructs one cylinder,
its full native source and target paths, both phases and the minimum guard.
This does not test or assert convergence of an infinite intercept family.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def valuation(x: F) -> int:
    """Dyadic valuation of a nonzero rational."""
    if not x:
        raise ValueError('zero has no finite valuation')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def intercept_word(initial: int, check: Checker) -> tuple[int, ...]:
    """Reconstruct the specified finite orbit, failing if it does not arrive."""
    value = F(initial)
    word: list[int] = []
    for _ in range(1000):
        if value == 1:
            break
        exponent = valuation(3 * value + 1)
        value = (3 * value + 1) / 2**exponent
        word.append(exponent)
    check.check('finite intercept reaches one', value == 1)
    return tuple(word)


def main() -> int:
    """Reconstruct all source and target obligations without cached output."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    labels = (2,) * 64 + (0,) + (2,) * 5 + (0,) * 24
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * (0, 1, 5)[s]
        k += s + 2
        a += s + 4
    check.check('complete source counts', (k, a) == (326, 514))
    modulus = 2**a
    w0 = (-d * pow(3**k, -1, modulus)) % modulus + modulus
    x0 = F(18 * w0 + 1)
    x, w = x0, F(w0)
    multiplier = F(1)
    minimum = F(2)
    before_zeros = F(0)
    for i, s in enumerate(labels):
        for e in (1,) * s + (2, 2):
            check.check('native source exponent', valuation(3 * x + 1) == e)
            x = (3 * x + 1) / 2**e
            multiplier *= F(3, 2**e)
            minimum = min(minimum, multiplier)
            check.check(
                'ordinary positive strict source minimum', x.denominator == 1 and x > x0
            )
        w = (3 ** (s + 2) * w + (0, 1, 5)[s]) / 2 ** (s + 4)
        check.check('integer source boundary', w.denominator == 1 and x == 18 * w + 1)
        if i == 69:
            before_zeros = w
    check.check('exact homogeneous minimum', minimum == F(81, 64))
    check.check('isolated-zero minimum guard', F(81, 64) ** 64 * F(9, 16) > F(81, 64))
    check.check(
        'final-zero minimum guard', F(81, 64) ** 69 * F(9, 16) ** 25 > F(81, 64)
    )

    tail = intercept_word(8201, check)
    check.check('8201 reset counts', (len(tail), sum(tail)) == (39, 75))
    prefix = (2, 1, 2, 1) * 64 + (1, 6, 1, 1, 1) + (1,) * 16
    word = prefix + (1,) * 8 + (3,) + tail
    y = F(34 * w0 + 3)
    for i, e in enumerate(word):
        check.check('native target exponent', valuation(3 * y + 1) == e)
        y = (3 * y + 1) / 2**e
        check.check(
            'ordinary positive target', y.denominator == 1 and y > 0 and int(y) % 2 == 1
        )
        if i + 1 == len(prefix):
            check.check(
                'incoming W4 chart', y == F(17 * 2**9, 3) * before_zeros + F(2557, 3)
            )
    check.check('complete H19 endpoint', y == F(17 * 2**19, 3) * w + 1)
    check.check('both complete clock debts', (len(word), sum(word)) == (k - 1, a - 18))
    check.check('noncontracting reset', 4 * 4 + 2 * len(tail) - sum(tail) == 19 > 9)
    check.check('family intercept at t4', (5 * 9**4 - 1) // 4 == 8201)
    check.check('conditional inequality base', 5 * 9**3 - 1 < 16**3)
    for initial, expected in ((11, (4, 10)), (101, (7, 18))):
        v = intercept_word(initial, check)
        check.check('small reset counts', (len(v), sum(v)) == expected)
    for multiplier, forcing, initial in (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ):
        value = F(initial)
        seen: set[F] = set()
        for _ in range(100):
            if value in seen:
                break
            seen.add(value)
            n = multiplier * value + forcing
            value = n / 2 ** valuation(n)
        check.check('native control closes', value == initial)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
