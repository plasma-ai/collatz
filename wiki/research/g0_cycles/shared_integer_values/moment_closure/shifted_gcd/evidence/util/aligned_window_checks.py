"""Replay the aligned-window counterexamples and their exact pair reduction.

All arithmetic is integral. The long input is the existing union witness;
no search log or derived large-integer table is needed.
"""

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import gcd
from pathlib import Path

from util.support import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def strip(n):
    n = abs(n)
    if not n:
        return 0
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n


def aligned(delta, ks):
    B = 2**delta
    M = B - 1
    es = [1 + delta*k for k in ks]
    D = 2**sum(es) - 3**len(es)
    require(D > 0, 'positive cyclic denominator')
    S = W = 0
    for e in es:
        W = 3*W + 2**S
        S += e
    ws = []
    for e in es:
        ws.append(W)
        require((3*W+D) % 2**e == 0, 'exact numerator row')
        W = (3*W+D) // 2**e
    require(W == ws[0], 'full closing row')
    ts = [(w+D)//(2*M) for w in ws]
    require(all(2*M*t == w+D for w, t in zip(ws, ts)), 'shifted numerator integrality')
    hs = []
    for w in ws:
        h = (w.bit_length()-D.bit_length()) // delta
        while w << (delta*max(0, -h)) < D << (delta*max(0, h)):
            h -= 1
        while w << (delta*max(0, -h-1)) >= D << (delta*max(0, h+1)):
            h += 1
        hs.append(h)
    top = max(hs)
    vals = [w << (delta*(top-h)) for w, h in zip(ws, hs)]
    moved = [(3*w+D) << (delta*(top-h)) for w, h in zip(ws, hs)]
    order = sorted(range(len(es)), key=vals.__getitem__)
    require(len(set(vals)) == len(vals), 'distinct circle positions')
    crossing_free = all(moved[s] < moved[t] for s, t in zip(order, order[1:]))
    crossing_free &= moved[order[-1]] < B*moved[order[0]]
    tau = gcd(D, ts[0])
    ds = []
    raw = []
    for j, s in enumerate(order):
        t = order[(j+1) % len(order)]
        for wrap in ((0, 1) if j == len(order)-1 else (0,)):
            ht = hs[t]-wrap
            lo = min(hs[s], ht)
            J = (ts[s] << (delta*(ht-lo))) - (ts[t] << (delta*(hs[s]-lo)))
            require(J % tau == 0, 'whole aligned defect divisible by content')
            if not wrap:
                raw.append(J)
            if J:
                ds.append(strip(J))
    return D, ws, ts, hs, order, tau, crossing_free, ds, raw


def run():
    rows = json.loads((ASSETS/'crossing_free_test_words.json').read_text())
    require(len(rows) == 360, 'retained first-test domain')
    strict = 0
    for row in rows:
        delta, ks = row['delta'], row['k']
        D, ws, ts, hs, order, tau, cf, ds, raw = aligned(delta, ks)
        require(cf and tau == row['tau'], 'retained crossing-free word and content')
        require(gcd(D, *raw) == tau, 'full-defect gcd recovery on retained words')
        K, m = len(ks), sum(ks)
        balanced = [(j+1)*m//K-j*m//K for j in range(K)]
        other = aligned(delta, balanced)
        require(other[0] == D and min(ws) <= min(other[1]), 'mechanical minimum comparison')
        strict += min(ws) < min(other[1])
    require(strict == 329, 'strict comparisons in the retained domain')

    ks = [1, 0, 1, 0, 1, 0, 0, 0, 0, 0]
    D, ws, ts, hs, order, tau, cf, ds, raw = aligned(2, ks)
    require((D, tau) == (6487, 13) and cf, 'termwise counterexample is crossing-free')
    s, t, j = 9, 6, 1
    require(order[(order.index(s)+1) % len(order)] == t, 'adjacent phases for termwise failure')
    low = min(hs[s], hs[t])
    A, C = 4**(hs[t]-low), 4**(hs[s]-low)
    term = 3**(len(ks)-1-j)*2**j*(
        A*4**ks[s]*(4**ks[(s+j) % len(ks)]-1)//3
        - C*4**ks[t]*(4**ks[(t+j) % len(ks)]-1)//3)
    require(term == 13122 and term % tau == 5, 'individual aligned summand is not divisible')

    ks = [1,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0]
    D, ws, ts, hs, order, tau, cf, ds, raw = aligned(3, ks)
    require((D, tau, D//tau) == (985222181, 437, 2254513) and cf,
            'nineteen-phase nonunit-content control')
    require(min(ds) == 34523 and min(abs(x) for x in raw if x) == 18586484,
            'aligned defects on the nineteen-phase control')
    term_found = False
    for pos, s in enumerate(order):
        t = order[(pos+1) % len(order)]
        low = min(hs[s], hs[t])
        A, C = 8**(hs[t]-low), 8**(hs[s]-low)
        ps = pt = 0
        for j in range(len(ks)):
            term = 3**(len(ks)-1-j)*2**j*(
                A*8**ps*(8**ks[(s+j) % len(ks)]-1)//7
                - C*8**pt*(8**ks[(t+j) % len(ks)]-1)//7)
            term_found |= term == 181398528 and term % tau == 265
            ps += ks[(s+j) % len(ks)]
            pt += ks[(t+j) % len(ks)]
    require(term_found, 'nineteen-phase individual-term failure')

    word = json.loads((ASSETS/'aligned_window_word.json').read_text())
    D, ws, ts, hs, order, tau, cf, ds, raw = aligned(word['delta'], word['k'])
    require(D == 420491770248316829 and len(set(ws)) == 41, 'primitive 41-phase counterexample')
    require(cf and tau == 1 and min(ws) == 79303883134040374435, 'positive crossing-free scope')
    require(min(ds) == 236487613661486539 and 3*min(ds) > D, 'every aligned core exceeds threshold')
    pair_best = min(strip(x-y) for x, y in combinations(set(ds), 2))
    require(3*pair_best == 1490220278182695 and 3*pair_best < D, 'two-defect repair on the short word')

    saved = json.loads((ASSETS/'union_failure_word.json').read_text())
    es = saved['word'] if isinstance(saved, dict) else saved
    D, ws, ts, hs, order, tau, cf, ds, raw = aligned(2, [(e-1)//2 for e in es])
    require(len(es) == len(set(ws)) == 15601 and sum(es) == 24727, 'primitive long closed input')
    require(cf and tau == 1 and min(ws) > D, 'long word is crossing-free and above one')
    require(3*min(ds) > D*30200000000, 'long aligned cores exceed stated factor')
    require(max(hs)-min(hs) == 35 and 4**6 < len(es) <= 4**7, 'height bound counterexample')
    vals = sorted(set(ds))
    require(len(vals) == 5677, 'distinct aligned cores')
    threshold = D//3
    groups = []
    for modulus in (2**12, 3**7):
        bins = defaultdict(list)
        for v in vals:
            bins[v % modulus].append(v)
        groups.extend(bins.values())
    checks = 0
    best = None

    def check(a, b):
        nonlocal checks, best
        core = strip(a-b)
        require(core > threshold, 'exceptional pair fails the two-core supplier')
        checks += 1
        best = core if best is None else min(best, core)

    for group in groups:
        for a, b in combinations(group, 2):
            check(a, b)
    gap = threshold*2**11*3**6
    windows = 0
    for i, a in enumerate(vals):
        end = bisect_right(vals, a+gap, lo=i+1)
        for b in vals[i+1:end]:
            check(a, b)
            windows += 1
    require(checks == 21056 and windows == 1 and best == 7*D, 'complete exceptional-pair coverage')
    # Outside these families, v2<12, v3<7 and |a-b|>threshold*2^11*3^6.
    # Thus its stripped core is >threshold. This is the full-pair reduction.
    print('aligned windows: 360 tests, short and long counterexamples, 21056 exceptional pairs')
