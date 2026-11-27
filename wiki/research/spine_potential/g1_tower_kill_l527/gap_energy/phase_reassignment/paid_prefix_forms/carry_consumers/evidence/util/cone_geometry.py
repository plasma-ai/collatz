"""Exact positive-cone search, with an explicit finite coefficient bound."""
from flint import fmpz_mat
from support import require

def positive_minimum(residue, V):
    M = 1 << V
    reduced = fmpz_mat([[1, -residue], [0, M]]).lll()
    v = [int(reduced[0, j]) for j in range(2)]
    w = [int(reduced[1, j]) for j in range(2)]
    require(abs(v[0] * w[1] - v[1] * w[0]) == M, 'abs(v[0] * w[1] - v[1] * w[0]) == M')

    def fixed(k):
        lo = hi = None
        for a, b in zip(v, w):
            c = k * b
            if a > 0:
                t = -((c - 1) // a)
                lo = t if lo is None else max(lo, t)
            elif a < 0:
                t = (1 - c) // a
                hi = t if hi is None else min(hi, t)
            elif c < 1:
                return None
        if lo is not None and hi is not None and (lo > hi):
            return None
        ts = {0}
        if lo is not None:
            ts.add(lo)
        if hi is not None:
            ts.add(hi)
        if v[0] != v[1]:
            cross = k * (w[1] - w[0]) // (v[0] - v[1])
            ts.update((cross, cross + 1))
        ans = []
        for t in ts:
            if lo is not None:
                t = max(t, lo)
            if hi is not None:
                t = min(t, hi)
            A = k * w[0] + t * v[0]
            B = k * w[1] + t * v[1]
            if A > 0 and B > 0:
                ans.append((max(A, B), A, B, k, t))
        return min(ans) if ans else None
    first = [x for k in range(-8, 9) if (x := fixed(k)) is not None]
    require(first, 'first')
    best = min(first)
    bound = best[0] * (abs(v[0]) + abs(v[1])) // M
    require(bound < 1000, 'positive-cone enumeration is explicitly bounded')
    for k in range(-bound, bound + 1):
        x = fixed(k)
        if x is not None:
            best = min(best, x)
    _, A, B, k, t = best
    require((A * residue + B) % M == 0, '(A * residue + B) % M == 0')
    return (A, B, dict(k_bound=bound, basis=[v, w], chosen=[k, t]))
