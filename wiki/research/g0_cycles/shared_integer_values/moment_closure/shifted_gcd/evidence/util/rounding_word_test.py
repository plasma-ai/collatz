"""Complete arbitrary-height test at a fixed period, via a proved core bound.

Every possible exponent word is rotated to a maximum of K*S_j-E*j, so its
prefix walk is nonpositive. From the positive inverse of the cyclic recurrence,
the odd core at this start is strictly below Z/(2^L D), Z=(C+D)/2. This bounds
all integer starts without a height cutoff. It does not bound the period.
"""
from .support import require
from collections import Counter
import json
import sys

def run(K):
    counts = Counter()
    max_core_bound = 0
    hits = []
    for E in range((3 ** K).bit_length(), 2 * K):
        D = 2 ** E - 3 ** K
        w = []

        def visit(j, S, C, L):
            nonlocal max_core_bound
            if j == K:
                if S != E:
                    return
                counts['words'] += 1
                Z = (C + D) // 2
                den = 2 ** L * D
                upper = (Z - 1) // den
                max_core_bound = max(max_core_bound, upper)
                if upper < 1:
                    counts['size_excluded'] += 1
                    return
                counts['needs_core_test'] += 1
                for c in range(1, upper + 1, 2):
                    counts['cores_tested'] += 1
                    u0 = u = 2 ** L * c
                    us = []
                    for a in w:
                        us.append(u)
                        if a == 1:
                            if u % 2:
                                break
                            u = 3 * u // 2
                        else:
                            if not u % 2:
                                break
                            v = (3 * u + 2 ** a - 1) // 2 ** a
                            R = 2 ** a * v - 3 * u
                            if not 0 < R < 2 ** (a - 1) - 1:
                                break
                            u = v
                    else:
                        if u == u0:
                            hits.append(dict(word=list(w), u=us))
                return
            cap = min(E - S - (K - j - 1), (j + 1) * E // K - S)
            for a in [1] + list(range(3, cap + 1)):
                if a > cap:
                    continue
                w.append(a)
                visit(j + 1, S + a, 3 * C + 2 ** S, L + 1 if j == L and a == 1 else L)
                w.pop()
        visit(0, 0, 0, 0)
    out = dict(K=K, counts=dict(counts), largest_odd_core_ceiling=max_core_bound, hits=hits)
    print(json.dumps(out), flush=True)
    require(not hits, 'rounding_word_test: not hits')
