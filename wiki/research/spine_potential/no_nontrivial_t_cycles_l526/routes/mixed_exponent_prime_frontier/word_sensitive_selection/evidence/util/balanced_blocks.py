"""Exact whole-conductor checks for balanced orderings of two legal blocks.

The finite tests corroborate the adjacent-intercept identity. The 30-cell
remainder is a complete finite part of the qualified (5,8)/(7,11) theorem.
The owning main.py is the only evidence entry point.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd
from typing import Any

from util.repeated_factors import (
    cancellation,
    cyclic_factor,
    local_orders,
    local_rule,
    original_data,
)
from util.structural_selectors import compositions, need, rho

from tools import Checker


def balanced_data(blocks: list[list[int]], m: int, n: int) -> dict[str, Any]:
    """Construct both adjacent intercepts as rotations of the original word."""
    need(m >= 1 and n >= 1 and gcd(m, n) == 1, 'coprime positive block counts')
    u, v = (tuple(block) for block in blocks)
    total = m + n
    labels = tuple((i + 1) * n // total - i * n // total for i in range(total))
    chunks = [v if label else u for label in labels]
    word = sum(chunks, ())
    data = original_data(word)
    first_label = (n - 1) * pow(n, -1, total) % total
    i, j = sum(map(len, chunks[:first_label])), len(chunks[0])
    length = len(word) - len(u) - len(v)
    common = cyclic_factor(word, i, length)
    need(common == cyclic_factor(word, j, length), 'common actual prefix')
    need(cyclic_factor(word, i + length, len(u) + len(v)) == u + v, 'UV tail')
    need(cyclic_factor(word, j + length, len(u) + len(v)) == v + u, 'VU tail')
    fu, fv = 2 ** sum(u) - 3 ** len(u), 2 ** sum(v) - 3 ** len(v)
    commutator = fu * rho(v) - fv * rho(u)
    need(commutator % 2 == 0, 'even commutator')
    if length:
        data = cancellation(data, i, j, length)
    else:
        gap = cyclic_factor(word, i, (j - i) % len(word))
        data.update(
            i=i,
            j=j,
            n=0,
            b=0,
            s=len(gap),
            c=sum(gap),
            F=2 ** sum(gap) - 3 ** len(gap),
            T=(data['rotated'][i] - data['rotated'][j]) // 2,
        )
        need(
            data['F'] * data['rotated'][i]
            == 2 ** (data['c'] + 1) * data['T'] + data['delta'] * rho(gap),
            'empty-prefix gap identity',
        )
    need(data['T'] == commutator // 2, 'constant whole-gcd mismatch')
    need(data['T'] % data['g'] == 0, 'original whole gcd retained')
    determinant = sum(u) * len(v) - len(u) * sum(v)
    need(
        data['A'] * data['s'] - data['K'] * data['c'] == -determinant,
        'adjacent-intercept Bezout determinant',
    )
    h = gcd(data['D'], commutator)
    need(h == data['g'] * gcd(data['q'], data['F']), 'exact full-gcd transfer')
    if abs(determinant) == 1:
        need(gcd(data['D'], data['F']) == 1, 'unimodular gap is a unit')
        need(data['g'] == h, 'exact unimodular gcd formula')
    data.update(C=commutator, determinant=determinant, labels=labels)
    return data


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Retain word-sensitive lifts and test the complete stated small domains."""
    for case in controls['cases']:
        data = balanced_data(case['blocks'], *case['counts'])
        for key in ('K', 'A', 'delta', 'rho', 'g', 'C', 'T', 'F', 'i', 'j', 'n'):
            need(data[key] == case[key], f'retained balanced {key}')
        need(local_rule(data, case['p']) == case['valuations'], 'exact local valuation')
        for precision, expected in case['orders']:
            need(local_orders(data, case['p'], precision) == expected, 'actual orders')
    case = controls['twin']
    twin = balanced_data(case['blocks'], *case['counts'])
    for key in ('delta', 'rho', 'C', 'T', 'g'):
        need(twin[key] == case[key], f'balanced attained twin {key}')
    need(twin['g'] == twin['D'] == abs(twin['T']), 'attained strict-size boundary')
    case = controls['unbalanced']
    unbalanced = cancellation(original_data(case['word']), *case['repeat'])
    for key in ('K', 'A', 'delta', 'rho', 'g', 'T', 'F'):
        need(unbalanced[key] == case[key], f'unbalanced original {key}')
    need(
        unbalanced['A'] * unbalanced['s'] - unbalanced['K'] * unbalanced['c'] == 1
        and gcd(unbalanced['D'], unbalanced['F']) == 1,
        'an actual unimodular gap still exists',
    )
    need(unbalanced['g'] > gcd(unbalanced['D'], -2), 'ordering cannot be dropped')
    balanced = balanced_data([[1], [2]], 3, 5)
    need(
        balanced['D'] == unbalanced['D'] and balanced['g'] == 1, 'same-cell comparison'
    )
    checker.check(
        'balanced blocks: original selections, nonunit lift, and ordering boundary',
        True,
    )

    prototypes = controls['prototypes']
    count = units = zeros = 0
    for u in prototypes:
        for v in prototypes:
            for m in range(1, 7):
                for n in range(1, 7):
                    if gcd(m, n) != 1:
                        continue
                    data = balanced_data([u, v], m, n)
                    count += 1
                    units += abs(data['determinant']) == 1
                    zeros += data['C'] == 0
    need(count == controls['small_count'], 'complete ordered prototype/count domain')
    need(
        units == controls['unit_count'] and zeros == controls['zero_count'],
        'subdomains',
    )
    checker.check(
        'balanced blocks: complete small adjacent-swap and gcd identities', True
    )

    # Cell maxima, exact finite remainder, and elementary large-range arithmetic.
    max_u = max(rho(w) for w in compositions(5, 8))
    max_v = max(rho(w) for w in compositions(7, 11))
    bound = 13 * max_v + 139 * max_u
    need((max_u, max_v, bound) == (1121, 22009, 441936), 'all-prototype envelope')
    remaining = []
    for m in range(1, 16):
        for n in range(1, 12):
            a, k = 8 * m + 11 * n, 5 * m + 7 * n
            if a >= 128 or gcd(m, n) != 1:
                continue
            delta = 2**a - 3**k
            if delta > 0:
                need(delta > bound, 'finite remainder closed for every prototype')
                remaining.append((delta, m, n))
    need(
        len(remaining) == 30 and min(remaining) == (5077565, 2, 1), 'complete remainder'
    )
    need(bound < 2**20, 'qualified width endpoint at A=128')
    need(Fraction(28, 128) < 1, 'positive derivative using log(2)>1/2')
    checker.check(
        'balanced blocks: qualified uniform mixed-cell family and 30-cell remainder',
        True,
    )
