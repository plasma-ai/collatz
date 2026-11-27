"""Certify the finite minimum search cutoffs using integer powers only."""

from math import gcd
from pathlib import Path

from . import literal as C

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def cutoff(q, k):
    a = (3**k).bit_length()
    d = (1 << a) - 3**k
    hi = (q * k * (1 << a) + 3 * d - 1) // (3 * d) + 1

    def excludes(x):
        return (3 * x + q) ** k < (1 << a) * x**k

    C.need(excludes(hi), 'exact upper cutoff inequality')
    lo = 0
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if excludes(mid):
            hi = mid
        else:
            lo = mid
    C.need(excludes(hi), 'certified finite cutoff')
    return hi


def canonical(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def verify(word):
    d = C.det(word)
    q = d // gcd(d, C.carry(word))
    kmax = len(word)
    bounds = [cutoff(q, k) for k in range(1, kmax + 1)]
    B = max(bounds)
    best = None
    found = set()
    for x0 in range(1, B, 2):
        x = x0
        w = []
        peak = x
        for _ in range(kmax):
            z = 3 * x + q
            a = (z & -z).bit_length() - 1
            x = z >> a
            w.append(a)
            peak = max(peak, x)
            if x <= x0:
                break
        if x != x0 or w == [2]:
            continue
        w = canonical(tuple(w))
        found.add(w)
        rank = (len(w), peak)
        if best is None or rank < best[0]:
            best = (rank, w)
    C.need(best is not None and best[1] == canonical(word), 'exact class-minimal word')
    record = dict(
        word=word,
        actual_conductor=q,
        cutoffs=bounds,
        number_cycles=len(found),
        least_rank=[best[0][0], str(C.F(best[0][1], q))],
    )
    print('certified', q, kmax, 'cutoff', B, 'cycles', len(found), flush=True)
    return record
