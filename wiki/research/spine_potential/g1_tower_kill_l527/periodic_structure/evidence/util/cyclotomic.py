"""Exact factor-correlation tests, not an orbit census.

Complete small two-block alphabets test partial factor cancellation separately
from repetition and complete closure. The native product-clock filters are
exact integer inequalities. All candidate sets are specified before counting.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'

OUTFILE = OUT / 'cyclotomic.json'


def compositions(n, t, h=1):
    if t == 1:
        if n >= h:
            yield (n,)
        return
    for k in range(h, n - h * (t - 1) + 1):
        for w in compositions(n - k, t - 1, h):
            yield ((k,) + w)


def numerator(Q, w):
    a, S = (0, 0)
    for k in w:
        S = Q * S + (1 << a)
        a += k
    return S


def point(Q, s, w):
    return Fraction(s * numerator(Q, w), (1 << sum(w)) - Q ** len(w))


def two_block(Q, s, u, n, h):
    R, V = (1 << n, Q**u)
    check(
        V < R <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= R < V,
        'V < R <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= R < V',
    )
    P = R + V
    D = R * R - V * V
    seeds = [(w, numerator(Q, w)) for w in compositions(n, u, h)]
    counts = Counter()
    examples = []
    for a, sa in seeds:
        for b, sb in seeds:
            S = V * sa + R * sb
            check(numerator(Q, a + b) == S, 'S == numerator(Q, a + b)')
            check(
                (S % P == 0) == ((sa - sb) % P == 0),
                '(S % P == 0) == ((sa - sb) % P == 0)',
            )
            same = a == b
            counts['pairs'] += 1
            counts['repeated' if same else 'distinct'] += 1
            if S % P == 0:
                counts['factor_repeated' if same else 'factor_distinct'] += 1
                if not same and len(examples) < 3:
                    examples.append(
                        dict(a=a, b=b, sa=sa, sb=sb, difference=(sa - sb) // P)
                    )
            if S % abs(D) == 0:
                counts['closed_repeated' if same else 'closed_distinct'] += 1
    return dict(
        Q=Q,
        s=s,
        u=u,
        n=n,
        h=h,
        seeds=len(seeds),
        factor=P,
        delta=D,
        counts=dict(counts),
        random_distinct=float(Fraction(len(seeds) * (len(seeds) - 1), P)),
        examples=examples,
    )


def arbitrary_split(Q, s, t, N, h):
    check(gcd(t, N) == 2, 'gcd(t, N) == 2')
    u, n = (t // 2, N // 2)
    R, V = (1 << n, Q**u)
    P = R + V
    D = R * R - V * V
    check(
        Q**t < 1 << N <= (Q + 1) ** t if s == 1 else (Q - 1) ** t <= 1 << N < Q**t,
        'Q ** t < 1 << N <= (Q + 1) ** t if s == 1 else (Q - 1) ** t <= 1 << N < Q ** t',
    )
    counts = Counter()
    examples = []
    for w in compositions(N, t, h):
        S = numerator(Q, w)
        same = w[:u] == w[u:]
        counts['words'] += 1
        if S % P == 0:
            counts['factor_repeated' if same else 'factor_distinct'] += 1
            if not same and len(examples) < 3:
                examples.append(dict(word=w, numerator=S, cofactor=S // P))
        if S % abs(D) == 0:
            counts['closed_repeated' if same else 'closed_distinct'] += 1
    check(
        counts['words'] == comb(N - (h - 1) * t - 1, t - 1),
        "counts['words'] == comb(N - (h - 1) * t - 1, t - 1)",
    )
    return dict(
        Q=Q,
        s=s,
        t=t,
        N=N,
        h=h,
        factor=P,
        delta=D,
        counts=dict(counts),
        examples=examples,
    )


def main():
    cases = [
        (9, 1, 4, 13, 1),
        (9, 1, 4, 13, 2),
        (27, 1, 5, 24, 3),
        (3, -1, 2, 3, 1),
        (9, -1, 1, 3, 1),
        (5, 1, 3, 7, 1),
    ]
    result = {
        'equal_clock_pairs': [two_block(*c) for c in cases],
        'arbitrary_splits': [
            arbitrary_split(9, 1, 8, 26, 1),
            arbitrary_split(9, 1, 8, 26, 2),
        ],
    }
    OUTFILE.write_text(json.dumps(result, indent=2) + '\n')
    for row in result['equal_clock_pairs'] + result['arbitrary_splits']:
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
