from fractions import Fraction
from itertools import combinations

from .arithmetic import core, vals_of


def exact_select(P, Q, idx, r, bits=36, prime=3):
    sums = {}
    total = 0
    for inds in combinations(idx, r):
        total += 1
        sums.setdefault(sum((P[i] for i in inds)), inds)
    values = sorted(sums)
    best = None
    nmod = 0
    for s in range(1, bits + 1):
        M = 1 << s
        t = 0
        while M <= 1 << bits:
            nmod += 1
            seen = {}
            gap_best = None
            for v in values:
                residue = v % M
                if residue in seen:
                    u = seen[residue]
                    gap = v - u
                    if gap_best is None or gap < gap_best[0]:
                        gap_best = (gap, u, v)
                seen[residue] = v
            if gap_best is not None:
                gap, u, v = gap_best
                ratio = Fraction(gap, Q * M)
                if best is None or ratio < best[0]:
                    best = (ratio, sums[v], sums[u], s, t, gap)
            M *= prime
            t += 1
    result = {'total_subsets': total, 'distinct_sums': len(sums), 'moduli': nmod}
    if best:
        ratio, A, B, s, t, gap = best
        result.update(
            {
                'minimum_on_grid': str(ratio),
                'decimal': float(ratio),
                'A': A,
                'B': B,
                's': s,
                't': t,
                'full_core_ratio': str(Fraction(core(gap, prime), Q)),
                'valuations': vals_of(gap, prime),
            }
        )
    return result
