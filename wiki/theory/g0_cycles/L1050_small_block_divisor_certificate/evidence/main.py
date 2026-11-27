"""Exact author evidence for L1050.

Checks the exact cutoff and monotonicity inequalities, all one-block cells with K<100 and two-block cells with K<320 after proved filters, the sole integral solutions, and the specified sign/multiplier control cycles.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1050_small_block_divisor_certificate/evidence/main.py
The associated proof supplies every infinite reduction; these checks
alone do not establish an infinite theorem or independent verification.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    """Record obligations without optimization-sensitive asserts."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def data(word, multiplier=3, offset=1):
    rho = 0
    power = 1
    for e in word:
        rho = multiplier * rho + offset * power
        power <<= e
    return (rho, power - multiplier ** len(word))


def blocks_word(blocks):
    return [e for k, ell in blocks for e in [1] * (k - 1) + [ell + 1]]


def small_m():
    require(2**1000 > 1080**10 * 100**133, '2 ** 1000 > 1080 ** 10 * 100 ** 133')
    require(2**10 * 100**133 > 101**133, '2 ** 10 * 100 ** 133 > 101 ** 133')
    require(2**16000 > 2160**130 * 320**1729, '2 ** 16000 > 2160 ** 130 * 320 ** 1729')
    require(2**50 * 320**1729 > 321**1729, '2 ** 50 * 320 ** 1729 > 321 ** 1729')
    answers = {1: [], 2: []}
    cells = {1: [], 2: []}
    counts = {1: 0, 2: 0}
    for m, cutoff in ((1, 100), (2, 320)):
        for k_total in range(m, cutoff):
            p3 = 3**k_total
            for a in range(p3.bit_length(), p3.bit_length() + m):
                delta = 2**a - p3
                if m == 1 and delta * 2**k_total >= 2**a:
                    continue
                if m == 2 and delta**13 * 2 ** (5 * k_total) >= 2 ** (13 * (a + 1)):
                    continue
                ell_total = a - k_total
                if ell_total < m:
                    continue
                cells[m].append((k_total, a))
                splits = (
                    ([(k_total, ell_total)],)
                    if m == 1
                    else (
                        [(k0, l0), (k_total - k0, ell_total - l0)]
                        for k0 in range(1, k_total)
                        for l0 in range(1, ell_total)
                    )
                )
                for blocks in splits:
                    counts[m] += 1
                    rho, d = data(blocks_word(blocks))
                    require(d == delta, 'd == delta')
                    if rho % d == 0:
                        answers[m].append((blocks, rho // d))
    require(answers[1] == [([(1, 1)], 1)], 'answers[1] == [([(1, 1)], 1)]')
    require(
        answers[2] == [([(1, 1), (1, 1)], 1)], 'answers[2] == [([(1, 1), (1, 1)], 1)]'
    )
    print('small-m cells', cells)
    print('small-m candidates', counts)
    print('small-m solutions', answers)
    require(counts == {1: 1, 2: 132}, 'complete split counts')
    require(
        cells
        == {
            1: [(1, 2)],
            2: [
                (2, 4),
                (2, 5),
                (3, 5),
                (3, 6),
                (4, 7),
                (4, 8),
                (5, 8),
                (5, 9),
                (6, 10),
                (8, 13),
                (10, 16),
            ],
        },
        'exact surviving cells',
    )


def controls():
    cases = [
        (3, -1, [1], 1),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for a, c, word, start in cases:
        rho, delta = data(word, a, c)
        require(Fraction(rho, delta) == start, 'Fraction(rho, delta) == start')
        x = start
        orbit = []
        for e in word:
            require(x % 2 == 1, 'x % 2 == 1')
            orbit.append(x)
            require((a * x + c) % (1 << e) == 0, '(a * x + c) % (1 << e) == 0')
            x = (a * x + c) // (1 << e)
        require(x == start, 'x == start')
        print('control', a, c, word, orbit, 'Delta', delta)


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    small_m()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
