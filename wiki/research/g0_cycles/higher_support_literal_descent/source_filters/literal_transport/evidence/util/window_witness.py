"""Decode the enlarged source filter, and test the unit-forcing boundary."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q

from . import window_decode as decoder
from .lap_algebra import literal, need, prefixes


def run():
    w = (1, 1, 3, 1, 1, 2, 1, 3)
    K, A = len(w), sum(w)
    S = prefixes(w)
    # Fixed exact input for the source-first decoder.  This vector was found by
    # the all-label construction, not supplied by a uniform rule for all words.
    nums = (354, 1731, 27828, 25648, 10624, 183936, 129792, 12782592)
    decoder.cols = [[2 ** (S(j - t) + A) for j in range(K)] for t in range(K)]
    stats = Counter()
    r = decoder.decode(
        w, 3, 1, list(enumerate(nums)), literal(w, 3, 1), stats, list(range(K))
    )
    need(
        r is not None and r['accepted'],
        'the enlarged alphabet actually decodes a descent',
    )
    need(r['target'] == [1, 2, 2, 2, 1, 2, 1, 2], 'exact decoded target word')
    need(
        r['normalization_odd'] == 31 and r['normalization_two_exponent'] == 8,
        'exact coefficient normalizer',
    )
    need(r['carries'] == [3, 0, 6, 3, 5, 7, 4, 4], 'exact decoded carries')
    # The same positive span-two relation has increasing maxima after changing
    # the forcing to 101.  Thus ordinary integrality alone does not replace b=1.
    u = (2, 2, 3)
    v = (1, 3, 3)
    c = (1, 0, 2)
    B = (Q(3, 16), Q(1), Q(2))
    Su, H = prefixes(u), prefixes(v)
    X, Y = literal(u, 3, 101), literal(v, 3, 101)
    need([Q(37), Q(53), Q(65)] == X, 'ordinary offset source')
    need([Q(31), Q(97), Q(49)] == Y, 'ordinary offset target')
    E = []
    for j in range(3):
        U = Q(3) ** c[j] * Q(2) ** H(j - c[j])
        need(sum(B[t] * Q(2) ** Su(j - t) for t in range(3)) == U, 'offset windows')
        avg = sum(B[t] * Q(2) ** Su(j - t) * X[(j - t) % 3] for t in range(3)) / U
        E.append((Y[(j - c[j]) % 3] - avg) / 101)
    need([Q(0), Q(1, 2), Q(-2, 9)] == E, 'offset crossing forcing is multiplied by b')
    need(max(Y) > max(X), 'unit-forcing omission is false')
    data = dict(
        source_first_repair=r,
        repair_statistics=dict(stats),
        unit_forcing_counterexample=dict(
            source=u,
            target=v,
            m=3,
            b=101,
            B=list(map(str, B)),
            carries=c,
            E=list(map(str, E)),
            source_values=list(map(str, X)),
            target_values=list(map(str, Y)),
        ),
    )
    return data
