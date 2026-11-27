#!/usr/bin/env python3
"""Check the size-twisted first crossing and exact core coefficient formulas.

Enumerate all positive words of length at most five and total height at most
ten for the phase/size reset. Cyclotomic reduction checks 66 column sums,
90 doubling coefficients, and 198 inverse-dyadic tail coefficients. An
additional rational model checks 100 telescoping columns. Exact integer and
rational arithmetic; full and quick mode have identical small domains and
expected runtime under ten seconds, memory below 100 MiB. No numerical
result is used to infer uniform or asymptotic decay.
"""

from __future__ import annotations

import sys
from collections import Counter
from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser


def compositions(total: int) -> Iterator[tuple[int, ...]]:
    """Generate every positive composition of the given total."""
    if total == 0:
        yield ()
        return
    for first in range(1, total + 1):
        for rest in compositions(total - first):
            yield (first, *rest)


def offset(word: tuple[int, ...]) -> int:
    """Compute the reversed offset of one positive valuation word."""
    q = 3 ** len(word)
    total = 0
    result = 0
    for j, a in enumerate(word):
        total += a
        result += 3**j * pow(2, -total, q)
    return result % q


def reduce_root(poly: dict[int, int], A: int) -> dict[int, int]:
    """Reduce at a primitive (4*3**A)-th root of unity.

    Put d=2*3**(A-1), y=x**d.  Then y**2-y+1=0 and
    x**(2*d)-x**d+1 is Phi_(4*3**A).
    """
    d = 2 * 3 ** (A - 1)
    rules = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    answer = Counter()
    for exponent, coefficient in poly.items():
        k, r = divmod(exponent % (6 * d), d)
        a, b = rules[k]
        answer[r] += a * coefficient
        answer[r + d] += b * coefficient
    return {k: v for k, v in answer.items() if v}


def sumrule_checks() -> tuple[int, int]:
    """Check the fixed-height column rule by exact cyclotomic reduction."""
    count = 0
    words_count = 0
    for A in range(1, 12):
        words = list(compositions(A))
        words_count += len(words)
        for u in (1, 5, 7, 13, 31, 101):
            total = Counter()
            for word in words:
                j = len(word)
                X = offset(word)
                exponent = u * (3**j - 1 - 4 * X) * 3 ** (A - j)
                total[exponent] += 1
            if A == 1:
                total[0] += 1
            if not reduce_root(total, A) == {}:
                raise ArithmeticError(
                    'Failed exact obligation: reduce_root(total, A) == {}'
                )
            count += 1
    return (count, words_count)


def exact_doubling_checks() -> int:
    """Compare coefficients as integer sums of 3**n-th roots."""
    count = 0
    for n in range(2, 7):
        Q = 3**n
        q = Q // 3
        for A in range(n, 10):
            words = [w for w in compositions(A) if len(w) == n]
            same = [w for w in compositions(A - 1) if len(w) == n]
            shorter = [w for w in compositions(A - 1) if len(w) == n - 1]
            for u in (1, 5, 13):
                total = Counter()
                for w in words:
                    total[-2 * u * offset(w) % Q] += 1
                for w in same:
                    total[-u * offset(w) % Q] -= 1
                for w in shorter:
                    total[(-u - 3 * u * offset(w)) % Q] -= 1
                reduced = Counter()
                for exponent, coefficient in total.items():
                    k, r = divmod(exponent, q)
                    if k < 2:
                        reduced[r + k * q] += coefficient
                    else:
                        reduced[r] -= coefficient
                        reduced[r + q] -= coefficient
                if not all(v == 0 for v in reduced.values()):
                    raise ArithmeticError(
                        'Failed exact obligation: all((v == 0 for v in reduced.values()))'
                    )
                count += 1
    return count


def exact_inverse_tail_checks() -> int:
    """Independent word sums for (P5), with a common cyclotomic conductor."""
    count = 0
    for A in range(1, 8):
        M = A + 1
        Q = 3**M
        q = Q // 3
        words_A = list(compositions(A))
        words_next = list(compositions(A + 1))
        for n in range(1, min(A, 4) + 1):
            for h in (1, 2, 3):
                for u in (1, 5, 13):
                    v = {j: u * pow(2, -h, 3**j) % 3**j for j in range(1, M + 1)}
                    total = Counter()
                    for w in words_A:
                        if len(w) == n:
                            exponent = -v[n] * offset(w) * 3 ** (M - n)
                            total[exponent % Q] += 1
                    phase = 0
                    for j in range(n + 1, M + 1):
                        phase += v[j] * 3 ** (M - j)
                        sign = -1 if j - n & 1 else 1
                        for w in words_next:
                            if len(w) == j:
                                exponent = phase - 2 * v[j] * offset(w) * 3 ** (M - j)
                                total[exponent % Q] += sign
                    reduced = Counter()
                    for exponent, coefficient in total.items():
                        k, r = divmod(exponent, q)
                        if k < 2:
                            reduced[r + k * q] += coefficient
                        else:
                            reduced[r] -= coefficient
                            reduced[r + q] -= coefficient
                    if not all(v == 0 for v in reduced.values()):
                        raise ArithmeticError(
                            'Failed exact obligation: all((v == 0 for v in reduced.values()))'
                        )
                    count += 1
    return count


def model_checks() -> int:
    """An exact rational proxy for the column cancellation construction.

    The retained text uses b_j=exp(-sqrt(j))/(8*j*j) for a superpolynomial,
    nonexponential model.  Any sequence 0<b_j<=1/(8*j*j) has the same exact
    column cancellation.  Rational b_j are used here to check the indexing.
    """
    from math import comb

    b = lambda j: Fraction(1, 8 * j * j)
    N = 100
    columns = Counter()
    columns[1] = Fraction(-1, 2)
    columns[2] = b(1)
    for j in range(2, N + 1):
        columns[2 * j] += b(j)
        columns[2 * j - 2] -= b(j - 1)
    if not {k: v for k, v in columns.items() if v} == {1: Fraction(-1, 2), 2 * N: b(N)}:
        raise ArithmeticError(
            'Failed exact obligation: {k: v for k, v in columns.items() if v} == {1: Fraction(-1, 2), 2 * N: b(N)}'
        )
    for j in range(1, N + 1):
        p = Fraction(comb(2 * j - 1, j - 1), 2 ** (2 * j))
        if not b(j) <= p:
            raise ArithmeticError('Failed exact obligation: b(j) <= p')
        if not p == Fraction(comb(2 * j - 1, j), 2 ** (2 * j)):
            raise ArithmeticError(
                'Failed exact obligation: p == Fraction(comb(2 * j - 1, j), 2 ** (2 * j))'
            )
    return N


def renewal_checks() -> int:
    """Check the exact phase and size reset on every retained geometric word."""

    def words(length: int, budget: int) -> Iterator[tuple[int, ...]]:
        if length == 0:
            yield ()
            return
        for a in range(1, budget - length + 2):
            for suffix in words(length - 1, budget - a):
                yield (a, *suffix)

    def phase(word: tuple[int, ...], u: int, q: int) -> int:
        height = 0
        value = 0
        for j, a in enumerate(word):
            height += a
            value += u * 3**j * pow(2, -height, q)
        return value % q

    tested = 0
    for n in range(1, 6):
        q = 3**n
        for word in words(n, 10):
            heights = []
            height = 0
            for a in word:
                height += a
                heights.append(height)
            for u in (1, 5, 13):
                for k in range(7):
                    left = phase(word, u * (1 << k), q)
                    t = next((j for j, A in enumerate(heights) if k < A), n)
                    prefix = sum(u * 3**j * (1 << k - heights[j]) for j in range(t))
                    if t == n:
                        if not left == prefix % q:
                            raise ArithmeticError(
                                'Failed exact obligation: left == prefix % q'
                            )
                    else:
                        reset_word = (heights[t] - k, *word[t + 1 :])
                        right = prefix + 3**t * phase(reset_word, u, 3 ** (n - t))
                        if not left == right % q:
                            raise ArithmeticError(
                                'Failed exact obligation: left == right % q'
                            )
                        if not sum(word) == k + sum(reset_word):
                            raise ArithmeticError(
                                'Failed exact obligation: sum(word) == k + sum(reset_word)'
                            )
                    tested += 1
    return tested


def main() -> int:
    """Run the declared finite obligations and return their combined status."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check(
        '13,377 exact first-crossing phase and size resets', renewal_checks() == 13377
    )
    checker.check(
        '66 column identities using 2,047 composition words per core',
        sumrule_checks() == (66, 2047),
    )
    checker.check('90 exact doubling coefficients', exact_doubling_checks() == 90)
    checker.check(
        '198 exact inverse-dyadic tail coefficients', exact_inverse_tail_checks() == 198
    )
    checker.check(
        '100 rational model columns and size-envelope checks', model_checks() == 100
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
