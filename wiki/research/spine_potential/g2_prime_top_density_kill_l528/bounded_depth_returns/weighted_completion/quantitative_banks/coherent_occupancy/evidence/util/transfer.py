"""Exact finite tests for a causal ternary transfer envelope.

The higher groups may choose their signs as functions of the future
tripling coordinate. This relaxation includes a legal lowest two-row
plateau, but it is not a finite original integer orbit.
"""
from __future__ import annotations

from fractions import Fraction

from .checks import need


def codes(depth):
    return [
        sum((j // 3 ** (depth - 1 - k) % 3 % 2 << k for k in range(depth)))
        for j in range(3**depth)
    ]


def envelope(depth, shift):
    """Maximum with every higher sign chosen causally, counting leaves."""
    n = 3**depth
    c = codes(depth)
    labels = [c[j] ^ c[(2 * j + shift) % n] for j in range(n)]
    weights = [1] * n
    for level in range(depth):
        size = len(weights) // 3
        new = []
        for j in range(size):
            tally = [0, 0]
            for b in range(3):
                idx = j + b * size
                tally[labels[idx] >> level & 1] += weights[idx]
            new.append(max(tally))
        weights = new
        labels = labels[:size]
    return weights[0]


def run():
    rows = []
    expected = [3, 7, 17, 41, 99, 239]
    for depth in range(1, 7):
        vals = [envelope(depth, shift) for shift in range(3**depth)]
        best = max(vals)
        need(best == expected[depth - 1], 'transfer: best == expected[depth - 1]')
        rows.append(
            dict(
                depth=depth,
                numerator=best,
                denominator=3**depth,
                maximum=str(Fraction(best, 3**depth)),
                attaining_shifts=[i for i, v in enumerate(vals) if v == best],
            )
        )
    c = codes(3)
    fiber = [j for j in range(27) if c[j] == c[(2 * j + 14) % 27]]
    need(
        fiber == [2, 4, 6, 7, 11, 13, 15, 19, 20, 22, 24],
        'transfer: fiber == [2, 4, 6, 7, 11, 13, 15, 19, 20, 22, 24]',
    )
    need(len(fiber) == 11, 'transfer: len(fiber) == 11')
    c2 = codes(2)
    for shift in range(9):
        best = 0
        for policy in range(16):
            total = 0
            for j in range(9):
                labels = c2[j] ^ c2[(2 * j + shift) % 9]
                if (
                    labels & 1 == policy >> j % 3 & 1
                    and labels >> 1 & 1 == policy >> 3 & 1
                ):
                    total += 1
            best = max(best, total)
        need(best == envelope(2, shift), 'transfer: best == envelope(2, shift)')
    return dict(causal_envelopes=rows, conditional_pair_counterexample=fiber)
