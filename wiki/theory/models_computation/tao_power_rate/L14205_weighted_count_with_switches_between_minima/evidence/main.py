"""Check the weighted count for projected lists with switches.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/main.py
Allow a few seconds. Use only integers, rational numbers and the repository
harness, with no data files. Full mode tests all direct words through length
eleven against the six inverse costs, constructs the automaton and verifies
the rounded weights. With --quick stop at length six and omit the automaton.
Both modes check the scalar bounds. The projection of stabilized minima and
the interval estimate require the proof.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

DIRECT = (1, 2, 4)
ROWS = ((1, 6), (2, 5), (3, 4))
SCALE = 1 << 66
A = Fraction(11487, 20000)
L = [(4 ** (d // 2) - 1) // 3 for d in range(7)]
C = [3 * L[d] + 3 - 2**d for d in range(7)]
Word = tuple[int, ...]


def inverse_maxima(previous: list[int]) -> list[int]:
    """Compute the best scaled offset at each terminal trit class."""
    result = []
    for y in range(3 * len(previous)):
        scores = []
        for d in ROWS[y % 3]:
            x, mod = divmod(2**d * y - L[d], 3)
            value, rem = divmod(3 * previous[x % len(previous)] + C[d] * SCALE, 2**d)
            if mod or rem:
                raise ArithmeticError(f'Inexact inverse comparison at {y}, cost {d}')
            scores.append(value)
        result.append(max(scores))
    return result


def affine(word: Word) -> tuple[int, int]:
    """Return q and b in q Y = 3^k x + b for k costs in forward order."""
    q, b = 1, 0
    for d in word:
        b = 3 * b + q * L[d]
        q *= 2**d
    return q, b


def exclusions(checker: Checker, depth: int) -> set[Word]:
    """Test all direct words and retain the minimal forbidden factors."""
    expected = [0, 0, 2, 2, 2, 8, 16, 30, 69, 142, 302]
    best = [0]
    good = {()}
    banned = set()
    for k in range(1, depth + 1):
        best = inverse_maxima(best)
        modulus = 3**k
        inverse = {2**j: pow(2**j, -1, modulus) for j in range(k, 4 * k + 1)}
        allowed = set()
        new = set()
        count = 0
        for word in product(DIRECT, repeat=k):
            q, b = affine(word)
            y = b * inverse[q] % modulus
            score, rem = divmod((3 * b + modulus - q) * SCALE, q)
            if rem or score > best[y]:
                raise ArithmeticError(f'Invalid direct offset at {word}')
            count += 1
            # Every proper factor lies in the prefix or suffix of length k-1.
            if word[:-1] in good and word[1:] in good:
                if score == best[y]:
                    allowed.add(word)
                else:
                    new.add(word)
        checker.check(
            f'Length {k}, {count} direct words, {len(new)} new exclusions',
            count == len(best) == modulus and len(new) == expected[k - 1],
        )
        if k == 3:
            checker.check(
                'First two exclusions and the optimum at terminal 53',
                new == {(1, 4, 4), (4, 4, 4)}
                and affine((1, 4, 4)) == (512, 190)
                and affine((2, 1, 3)) == (64, 17)
                and best[53 % modulus] == 7 * SCALE // 32,
            )
        banned.update(new)
        good = allowed
    return banned


def check_weights(checker: Checker, banned: set[Word]) -> None:
    """Build the suffix automaton and check the contraction at every state."""
    states = {word[:i] for word in banned for i in range(len(word))}
    scale = A.denominator**4
    coefficients = {d: A.numerator**d * A.denominator ** (4 - d) for d in DIRECT}
    edges = {}
    for u in sorted(states):
        row = []
        for d in DIRECT:
            word = u + (d,)
            suffixes = [word[i:] for i in range(len(word) + 1)]
            if banned.isdisjoint(suffixes):
                v = next(suffix for suffix in suffixes if suffix in states)
                row.append((coefficients[d], v))
        edges[u] = row
    checker.check(
        '573 forbidden factors, 1030 states and 2422 labeled edges',
        len(banned) == 573
        and len(states) == 1030
        and sum(map(len, edges.values())) == 2422,
    )

    weights = dict.fromkeys(states, 2**64)
    for _ in range(20):
        previous = weights
        weights = {}
        for u, row in edges.items():
            total = sum(c * previous[v] for c, v in row)
            weights[u] = (total + scale - 1) // scale
    low, high = min(previous.values()), max(previous.values())
    gap = min(previous[u] - weights[u] for u in states)
    checker.check(
        'Extremes at iteration 19 and minimum decrease to iteration 20',
        (low, high, gap) == (8872596776398608201, 19223421907760836963, 119822100708035),
    )
    checker.check(
        'Weight ratio below 5/2 and direct slack above 1/200000 at every state',
        0 < 2 * high < 5 * low and 200000 * gap > high,
    )


def main() -> int:
    """Run the integer comparisons and the rational switch bound."""
    args = evidence_parser('Check the weighted count with switches.').parse_args()
    checker = Checker()
    checker.check(
        'Integral parent costs by terminal class and their price offsets',
        all(
            tuple(d for d in range(1, 7) if (2**d * y - L[d]) % 3 == 0) == row
            for y, row in enumerate(ROWS)
        )
        and C[1:] == [1, 2, -2, 2, -14, 2],
    )
    t = Fraction(1, 2**20) / A
    checker.check('Exponent below 4/5', 0 < A < 1 and 16 * A**5 > 1)
    checker.check(
        'Total switch weight below 1/200000',
        0 < t < Fraction(1, 2**19)
        and 5 * t / (2 * (1 - t) * (1 - 2 * t)) < Fraction(1, 200000),
    )
    banned = exclusions(checker, 6 if args.quick else 11)
    if not args.quick:
        check_weights(checker, banned)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
