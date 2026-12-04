"""Independent author implementation: integer-only PS_3 exclusion.

Indices i<j<k are ordered by exact coordinate value. Up to overall sign,
ck is positive. In the low-valuation branch, if the two largest coordinates
have positive coefficients, every allowed odd form is >= a_k, including
when ci is negative. Otherwise the largest two have opposite signs; only
nearby height ranks can cancel. All real windows here use integer bisection.
The high-valuation branch exhausts exact congruences independently.
"""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import argparse
import bisect
import itertools
import json
import math
import os
import time
from pathlib import Path

import numpy as np


def build(w):
    # Compose the affine map forward, independently of source()'s numerator sum.
    K = len(w)
    mult, carry, scale = 1, 0, 1
    for e in w:
        carry = 3 * carry + scale
        mult *= 3
        scale <<= e
    D = scale - mult
    require((D > 0), 'replay_integer: 31')
    rho, rs = carry, []
    for e in w:
        rs.append(rho)
        z, r = divmod(3 * rho + D, 1 << e)
        require((r == 0), 'replay_integer: 36')
        rho = z
    require((rho == rs[0]), 'replay_integer: 38')
    a = [(N, f'x{i}') for i, N in enumerate(rs)]
    starts = [(i + 1) % K for i, e in enumerate(w) if e > 1]
    for s in starts:
        k = 1
        while w[(s + k - 1) % K] == 1:
            k += 1
        q, r = divmod(rs[s] + D, 1 << k)
        require((r == 0 and q & 1), 'replay_integer: 46')
        a.append((q, f'q{s}'))
    a.sort()
    require((all(N > 0 and N & 1 for N, l in a)), 'replay_integer: 49')
    return D, [N for N,l in a], [l for N,l in a]


def test(N, D):
    require((N & 1), 'replay_integer: 54')
    N = abs(N)
    while N % 3 == 0:
        N //= 3
    return N < D


def run(w, T=17):
    D, ns, labels = build(w)
    n, B, M = len(ns), 3 ** (T-1), 3 ** T
    BD = B * D
    clock = time.monotonic()
    stats = dict(single=0, double=0, low=0, high=0, large_pairs=0,
                 unit_reductions=0)
    print('built', len(w), sum(w), n, 'all integer arithmetic', flush=True)
    # Singletons and all two-coordinate forms; direct modular/real filters.
    rr = np.array([N % M for N in ns], dtype=np.int64)
    for i, N in enumerate(ns):
        stats['single'] += 1
        require((not test(N, D)), ('single', labels[i]))
        for c in (-2, 2):
            # Congruence candidates plus exact integer low-height interval.
            target = (-int(rr[i])) % M
            if c < 0:
                target = (-target) % M
            target = (target + (target & 1) * M) // 2
            hits = np.flatnonzero(rr == target)
            if c > 0:
                left = bisect.bisect_right(ns, (-BD - N) // 2)
                right = bisect.bisect_left(ns, (BD - N + 1) // 2)
            else:
                left = bisect.bisect_right(ns, (N - BD) // 2)
                right = bisect.bisect_left(ns, (N + BD + 1) // 2)
            for j in set(map(int, hits)).union(range(left, right)):
                if i == j:
                    continue
                stats['double'] += 1
                require((not test(N + c * ns[j], D)), ('double', labels[i], labels[j], c))
    print('singles/doubles', stats, flush=True)
    # Small maximum: every low-band form lies in this explicit finite set.
    small_end = bisect.bisect_left(ns, BD)
    magnitudes = ((1,1,1), (1,2,2), (2,1,2), (2,2,1))
    for i,j,k in itertools.combinations(range(small_end), 3):
        for ai,aj,ak in magnitudes:
            for si,sj in itertools.product((-1,1), repeat=2):
                N = si*ai*ns[i] + sj*aj*ns[j] + ak*ns[k]
                if abs(N) < BD:
                    stats['low'] += 1
                    require((not test(N,D)), ('small',i,j,k,si*ai,sj*aj,ak))
    # Large maximum: cj<0, ck>0 is necessary. Explicit rank bound follows
    # from |ci*a_i| <= 2*a_j: ck*a_k < (|cj|+2)*a_j + B.
    # Exact repeated unit values are cached after actual numerator equality.
    cache = {}
    for k in range(small_end, n):
        for ci,cj,ck in magnitudes:
            lowj = bisect.bisect_right(ns, (ck*ns[k]-BD)//(cj+ci), 0, k)
            for j in range(lowj, k):
                stats['large_pairs'] += 1
                R = ck*ns[k]-cj*ns[j]
                if R in (D, -D):
                    # R +/- ci*a_i depends only on i, ci and sign(R).
                    key = (ci, R == D)
                    if key not in cache:
                        cache[key] = next((i for i,N in enumerate(ns)
                                           if any(test(R+si*ci*N,D) for si in (-1,1))), n)
                    require((cache[key] >= j), 'replay_integer: 119')
                    stats['unit_reductions'] += 1
                    continue
                for sign in (-1, 1):
                    if sign > 0:
                        left = bisect.bisect_right(ns, (-BD-R)//ci, 0, j)
                        right = bisect.bisect_left(ns, (BD-R+ci-1)//ci, 0, j)
                    else:
                        left = bisect.bisect_right(ns, (R-BD)//ci, 0, j)
                        right = bisect.bisect_left(ns, (R+BD+ci-1)//ci, 0, j)
                    for i in range(left, right):
                        N = R+sign*ci*ns[i]
                        require((abs(N)<BD), 'replay_integer: 131')
                        stats['low'] += 1
                        require((not test(N,D)), ('large',i,j,k,sign*ci,-cj,ck))
        if k % 4000 == 0:
            print('low ranks',k,stats,round(time.monotonic()-clock,2),flush=True)
    print('low branch complete',stats,round(time.monotonic()-clock,2),flush=True)
    # Independent canonical high-band enumeration. For each j<k, test all
    # eight signs/magnitudes at j,k and both signs of ci. Enforce i<j.
    order = np.argsort(rr,kind='stable')
    sr = rr[order]
    ix = np.arange(n)
    for k in range(n):
        js = ix[:k]
        for ci,cj,ck in magnitudes:
            for sj in (-1,1):
                rem = (ck*rr[k]+sj*cj*rr[:k])%M
                for si in (-1,1):
                    target = ((-rem) if si>0 else rem)%M
                    if ci==2:
                        target = (target+(target&1)*M)//2
                    ats = np.searchsorted(sr,target,side='left')
                    valid = ats<n
                    valid[valid] &= sr[ats[valid]]==target[valid]
                    for j in np.flatnonzero(valid):
                        at=int(ats[j])
                        while at<n and sr[at]==target[j]:
                            i=int(order[at]); at+=1
                            if i>=j:
                                continue
                            N=si*ci*ns[i]+sj*cj*ns[int(j)]+ck*ns[k]
                            require((N%M==0), 'replay_integer: 161')
                            stats['high']+=1
                            require((not test(N,D)), ('high',i,int(j),k,si*ci,sj*cj,ck))
        if k%4000==0:
            print('high ranks',k,stats,round(time.monotonic()-clock,2),flush=True)
    return dict(PS_3=False, complete=True, integer_only=True, T=T, K=len(w),
                A=sum(w), n=n, Dbits=D.bit_length(), stats=stats,
                seconds=time.monotonic()-clock)


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('word'); p.add_argument('--out',required=True)
    p.add_argument('--T',type=int,default=17)
    a=p.parse_args()
    print('pid',os.getpid(),flush=True)
    w=json.loads(Path(a.word).read_text())
    result=run(w,T=a.T)
    Path(a.out).write_text(json.dumps(result,indent=2))
    print(json.dumps(result),flush=True)
