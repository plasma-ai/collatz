"""Exact finite checks for the rotation and context qualifications.

The proofs are on rotation_and_contexts.md; these finite checks are examples,
not uniform counting or exclusion arguments.
"""
from fractions import Fraction

from .circuits import cycle, need


def run():
    """Check the noncoprime counterexample and the four declared context counts."""
    w = (2, 1, 2, 1, 1, 3)
    xs, us, _ = cycle(w)
    need(xs == [Fraction(n, 295) for n in (1391, 1117, 1823, 1441, 2309, 3611)],
         'literal noncoprime counterexample')
    order = sorted(range(len(w)), key=us.__getitem__)
    ranks = {i: r for r, i in enumerate(order)}
    increments = {(ranks[(i+1) % len(w)]-ranks[i]) % len(w) for i in range(len(w))}
    need(increments == {3, 4, 5}, 'noncoprime rank rotation fails')
    need(10*2-6*3 == 2 and 3**2 > 2**3, 'specified clustered near condition')
    from .circuits import ROOT
    import json
    raw = json.loads((ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json').read_text())
    words = []
    for n, c in ((105, 43), (32927, 13481)):
        word = tuple(a for i in range(n)
                     for a in ((1, 3, 1) if (i+1)*c//n-i*c//n else (1, 2)))
        words.append((f'mechanical_{n}', word))
    words.extend((('changing_drop', (1, 12)+(1,)*17+(1, 14)+(1,)*20),
                  ('seed_2', tuple(raw['generic']['seed_2']))))
    expected = ((253, 125, 128), (79335, 246, 249), (41, 87, 41), (306, 129, 306))
    rows = []
    for (name, word), row in zip(words, expected):
        K = len(word)
        L = 0
        while 3**L <= (1 << 14)*K**23:
            L += 1
        extended = word*((K+L-1)//K+1)
        count = len({extended[i:i+L] for i in range(K)})
        need((K, L, count) == row, 'complete specified overlapping context count')
        rows.append({'word': name, 'K': K, 'L': L, 'distinct_contexts': count})
    return {'noncoprime_rank_increments': sorted(increments), 'context_counts': rows}
