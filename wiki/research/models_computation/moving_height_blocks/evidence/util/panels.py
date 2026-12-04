"""Finite, deterministic shadow panels; each lift is checked edge by edge."""

from collections import Counter

from util.blocks import lift, require, step, trace

SOURCES = [
    1723519,
    1224961663,
    2081751768559,
    6852539645233079741799,
    7219136416377236271195,
    (1 << 3000) - 1,
]
PREFIX_SEEDS = SOURCES[:5] + [4934522710657]
MAPS = [(3, 1), (3, -1), (5, 1)]


def periodic_words():
    words = [
        [1], [1, 1, 2], [1, 2], [1, 1, 1, 2], [1, 1, 1, 1, 2],
        [1, 1, 2, 1, 2], [1, 1, 1, 2, 2], [1, 1, 1, 1, 3],
        [1, 1, 1, 1, 1, 1, 3], [1] * 15 + [2], [1] * 31 + [2],
    ]
    return sorted({tuple(w[i:] + w[:i])
                   for w in words for i in range(len(w))})


def prefix_words():
    for seed in PREFIX_SEEDS:
        n, A, word = seed, 0, []
        for length in range(1, 513):
            n, a = step(n)
            A += a
            word.append(a)
            if length >= 16 and length % 8 == 0 and 3 ** length > (1 << A):
                yield tuple(word)


def panel(family, d, c):
    if family == 'periodic':
        words = periodic_words()
        repeats, translates = [1, 2, 4, 8, 16, 32], [0, 1, 3]
    else:
        require(family == 'prefix', 'named family')
        words = list(prefix_words())
        repeats = [1] if d == 5 else [1, 2, 3, 4, 8]
        translates = [0] if d == 5 else [0, 1]
    histogram = Counter()
    distinct = set()
    endpoint_failures = max_bits = max_V = max_shadow_blocks = 0
    for word in words:
        require(d ** len(word) > (1 << sum(word)), 'expanding word')
        for r in repeats:
            for t in translates:
                x, spec = lift(word, r, d, c, t)
                if x == 1:
                    continue
                actual = trace(x, d, c, stop_on_descent=(d, c) != (3, 1))
                histogram[actual['first_descent'] or 17] += 1
                distinct.add(x)
                max_bits = max(max_bits, x.bit_length())
                max_V = max(max_V, spec['V'])
                if (d, c) == (3, 1):
                    endpoint_failures += not actual['final_below_source']
                    max_shadow_blocks = max(max_shadow_blocks, sum(
                        row['complete'] and row['total_A'] <= spec['V']
                        for row in actual['rows']
                    ))
    return dict(histogram=dict(histogram), distinct_sources=len(distinct),
                max_bits=max_bits, max_V=max_V,
                endpoint_failures=endpoint_failures,
                max_shadow_blocks=max_shadow_blocks)
