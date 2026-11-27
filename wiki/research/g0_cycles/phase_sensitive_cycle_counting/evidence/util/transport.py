"""Exact integer transport and complete finite windows.

NumPy uses int64 only after checking a worst-case intermediate bound.
All theorem checks use the shared optimization-immune Checker.
"""
from functools import lru_cache
import numpy as np
from .exact import check, rho, path, words, literal_controls


def window_cell(n, k, multiplier=3, forcing=1):
    """Height window, displacement bound and consistency depth of one signed cell."""
    D = forcing*(2**n-multiplier**k)
    top = 2**(n-k)*(multiplier**k-2**k)//(multiplier-2)
    B = top//D+1
    R = max(top, D*(B-1))//2**n
    J = R.bit_length()
    return D, B, R, J


@lru_cache(maxsize=None)
def window_paths(n, k, B, multiplier=3, forcing=1):
    """All a in [1,B) with weight k among n parities and all n+1 states in [1,B)."""
    upper = B-1
    for _ in range(n):
        check(multiplier*upper+abs(forcing) < 2**63, 'int64 intermediate arithmetic bound')
        upper = (multiplier*upper+abs(forcing))//2
    x = np.arange(1, B, dtype=np.int64)
    start, weight = x.copy(), np.zeros_like(x)
    keep = np.ones(len(x), dtype=bool)
    for _ in range(n):
        odd = (x & 1).astype(bool)
        weight += odd
        x = np.where(odd, (multiplier*x+forcing)//2, x//2)
        keep &= (x >= 1) & (x < B)
    keep &= weight == k
    return dict(zip(start[keep].tolist(), (x-start)[keep].tolist()))


def step(a, multiplier=3, forcing=1):
    return (multiplier*a+forcing)//2 if a & 1 else a//2


def transport_cell(n, k, multiplier=3, forcing=1):
    D, B, R, J = window_cell(n, k, multiplier, forcing)
    S = window_paths(n, k, B, multiplier, forcing)
    check(all(abs(d) <= R for d in S.values()) and 2**J > R, 'compact displacement band')
    images, all_images = set(), set()
    for a, d in S.items():
        t = step(a, multiplier, forcing)
        check(t not in all_images, 'T is injective on S including images outside S')
        all_images.add(t)
        check((t in S) == (d % 2 == 0), 'forward transport iff even displacement')
        if t in S:
            check(S[t]*2 == multiplier**(a & 1)*d, 'forward class rule')
            check(t not in images, 'transport injective on the window')
            images.add(t)
        last = path(a, n-1, multiplier, forcing)[0][-1] & 1
        if multiplier == 3 and forcing == 1:
            rule = (last == 0 and 2*a < B) or (last == 1 and a % 3 == 2)
            check(rule == (a in images or (2*a in S) or ((2*a-1) % 3 == 0 and (2*a-1)//3 in S)),
                  'backward transport rule')
    current, profile = {a: a for a in S}, [len(S)]
    for _ in range(J):
        current = {a: step(y, multiplier, forcing) for a, y in current.items()
                   if step(y, multiplier, forcing) in S}
        profile.append(len(current))
    survivors = sorted(current)
    for m, size in enumerate(profile):
        check(size == sum(1 for d in S.values() if d % 2**m == 0), 'survival equals valuation count')
    check(survivors == sorted(a for a, d in S.items() if d == 0), 'depth-J survivors are the zero fibre')
    return dict(N=n, K=k, multiplier=multiplier, forcing=forcing, B=B, R=R, J=J,
                window=len(S), profile=profile, survivors=survivors), S


def criterion_count(n, k, B, J):
    """Number of weight-k words whose period-n extension of length n+J has residue in [1,B)."""
    modulus, hits = 2**(n+J), []
    for w in words(n, k):
        v = w+w[:J]
        a = (-rho(v)*pow(3**sum(v), -1, modulus)) % modulus
        if 1 <= a < B:
            hits.append(a)
    return sorted(hits)


def transport():
    rows = {}
    for n, k in ((8, 5), (16, 10), (21, 13), (27, 17), (46, 29)):
        rows[(n, k)], S = transport_cell(n, k)
        check(not rows[(n, k)]['survivors'], 'no 3x+1 cycle point survives')
    check(rows[(16, 10)]['profile'] == [30, 16, 6, 3, 1, 0, 0], '(16,10) survival exclusion')
    check(rows[(27, 17)]['profile'] == [482, 235, 111, 48, 17, 7, 3, 1, 0, 0, 0], '(27,17) survival exclusion')
    big = rows[(46, 29)]
    check(big['profile'] == [28037, 14079, 7060, 3504, 1753, 878, 444, 224, 113, 61, 32, 16, 8, 4, 1, 0, 0, 0],
          '(46,29) whole-window survival profile')
    groups = {}
    for a, d in S.items():
        groups.setdefault(d, []).append(a)
    from collections import Counter
    spectrum = dict(Counter(map(len, groups.values())))
    check(spectrum == {1:18529, 2:3554, 3:622, 4:99, 5:25, 6:1, 7:1},
          'complete multiplicity spectrum')
    check(len(groups[-431]) == 6 and sum(2*a in S for a in groups[-431]) == 5,
          'six terminal starts and five even predecessors')
    check(max(map(len, groups.values())) == 7 and sorted(groups[-1864]) ==
          [75870, 76664, 76746, 77112, 77193, 77621, 80595], '(46,29) whole-window maximum multiplicity')
    check(sum(len(v)*(len(v)-1) for v in groups.values()) == 12600, '(46,29) whole-window collisions')
    D = 2**46-3**29
    pair_checks = 0
    for starts in groups.values():
        paths = {a: path(a, 46) for a in starts}
        for i, a in enumerate(starts):
            for other in starts[i+1:]:
                diff = a-other
                j = (abs(diff) & -abs(diff)).bit_length()-1
                states, w = paths[a]
                other_states, v = paths[other]
                check(j < 46 and w[:j] == v[:j] and w[j] != v[j],
                      'equal-displacement pair branches at its exact two-adic depth')
                check(states[j]-other_states[j] == 3**sum(w[:j])*diff//2**j,
                      'common-prefix affine difference')
                check(rho(w[j:])-rho(v[j:]) == D*diff//2**j,
                      'equal-displacement suffix numerator identity')
                pair_checks += 1
    check(pair_checks == 6300, 'every full-window common-displacement pair checked')
    branches = {}
    for a in groups[-1864]:
        x, u = a, ''
        for _ in range(3):
            u += str(x & 1)
            x = step(x)
        check(S[x] == 3**u.count('1')*(-1864)//8, 'branch lands in its odd terminal class')
        branches.setdefault(u, []).append(a)
    check(sorted(map(len, branches.values())) == [1, 1, 1, 1, 1, 2] and '111' not in branches,
          'seven-start branch decomposition')
    for n, k in ((8, 5), (13, 8), (16, 10), (21, 13)):
        D, B, R, J = window_cell(n, k)
        check(criterion_count(n, k, B, J) == [], 'word-level two-adic criterion has no 3x+1 hit')
    small = window_paths(8, 5, 130)
    check(18 in small and 7 in small and 14 not in small and small[18] == 2
          and path(18, 3)[0] == [18, 9, 14, 7],
          'endpoint-only membership is insufficient: all intermediate states are required')
    controls = []
    for n, k, m, c, cycle in ((3, 2, 3, -1, [5, 7, 10]),
                              (11, 7, 3, -1, [17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136]),
                              (7, 3, 5, 1, [13, 17, 26, 27, 33, 34, 43, 52, 54, 68, 83, 104, 108, 208])):
        row, _ = transport_cell(n, k, m, c)
        check(row['survivors'] == cycle, 'transport detects the control cycles')
        controls.append(row)
    literal_controls()  # Includes the negative 3x+1 cycle through -17.
    return dict(cells=[rows[c] | dict(survivors=len(rows[c]['survivors'])) for c in rows if c != (46, 29)],
                big=dict(window=big['window'], profile=big['profile'], max_multiplicity=7, collisions=12600,
                         branches={u: v for u, v in sorted(branches.items())}),
                controls=controls)
