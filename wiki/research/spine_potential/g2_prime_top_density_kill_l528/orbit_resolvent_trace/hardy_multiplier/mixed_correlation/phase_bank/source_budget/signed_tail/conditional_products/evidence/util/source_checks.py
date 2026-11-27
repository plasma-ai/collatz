"""Exact first tests for the past-window and reciprocal-payment attempts.

No floating-point integral decides an inequality. Every pd label
is certified by an actual complete tail or the ternary height horizon.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import importlib.util
import json
import math
import sys

from conditional_paths import BASE
from phase_orbits import complete, depth, full_pd, step


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def affine(bits, a=3, c=1):
    A, B = 1, 0
    for j, b in enumerate(bits):
        if b:
            A *= a
            B = a * B + c * (1 << j)
    return A, B


def full_sequence(n, extra=64, a=3, c=1):
    xs, K, p = complete(n, a, c)
    extended = xs + [xs[K + j % p] for j in range(extra)]
    anchors = set(full_pd(xs, K, p, 2))
    good = [t for t in range(len(extended))
            if (t if t < len(xs) else K + (t - K) % p) in anchors]
    return extended, good, K, p


@lru_cache(maxsize=None)
def pd_from_height(y, V=2):
    d0 = depth(y)
    if d0 > V:
        return False
    # 8*27^13 < 32^13; h >= 13*bit_length(y+1) makes the
    # upper bound (y+1)^3*(27/32)^h < 1 <= 2^(3*d0).
    H = 13 * (y + 1).bit_length()
    z = y
    for h in range(H + 1):
        if depth(z) > d0 + 2 * h // 3:
            return False
        if z in (1, 2) and (d0 >= 1 or h >= 2):
            return True
        z = step(z)
    return True


def scalar_counter():
    out = []
    for k in (2, 4, 8, 16):
        N = 4**k
        J = k + 3
        S = sum((F(N, N + 4**r) for r in range(J)), F())
        require(S >= F(k + 1, 2), 'constant cost has the exact growing lower bound')
        out.append(dict(N=N, J=J, cost_sum=str(S), lower_bound=str(F(k + 1, 2)),
                        mass_upper='log(6) for every even-N 1,2 cycle prefix'))
    return out


def word_coefficients():
    checked = 0
    for a in (3, 5):
        for c in (-1, 1):
            for ell in range(1, 13):
                for w in range(1 << ell):
                    bits = [(w >> j) & 1 for j in range(ell)]
                    k = sum(bits)
                    A, B = affine(bits, a, c)
                    require(A == a**k and A != 2**ell, 'nonzero affine slope difference')
                    require(abs(B) <= 2**(ell-k)*a**k <= a**ell,
                            'Lemma D numerator bound')
                    checked += 1
    return dict(checked_words=checked, a=[3, 5], c=[-1, 1], max_length=12)


def past_window_cases():
    cases = [('source27', 27, 3, 1), ('glide853', 2081751768559, 3, 1)]
    cases += [(f'power_{m}', 2**m, 3, 1) for m in (64, 256, 1024)]
    cases += [(f'odd_completion_{j}', (4**j-1)//3, 3, 1) for j in (32, 128, 512)]
    cases += [('signed5', 5, 3, -1), ('signed17', 17, 3, -1), ('quinary13', 13, 5, 1)]
    out = []
    for label, n, a, c in cases:
        xs, good, K, p = full_sequence(n, a=a, c=c)
        bits = [x % 2 for x in xs]
        widths = [4, 8, 16, 32, 64, 128, 256]
        rows = []
        for ell in widths:
            if ell >= len(xs):
                continue
            buckets = defaultdict(list)
            eligible = 0
            transient = 0
            for t in good:
                if t < ell:
                    continue
                W = tuple(bits[t-ell:t])
                A, B = affine(W, a, c)
                require(2**ell*xs[t] == A*xs[t-ell]+B, 'exact window forcing')
                require((xs[t] < A) == (xs[t-ell] < 2**ell),
                        'decoded past window is exactly the finite-seed binary cutoff')
                require(xs[t] % A == B*pow(2**ell, -1, A) % A if A > 1 else True,
                        'past window congruence')
                if xs[t] >= A:
                    continue
                eligible += 1
                transient += int(t < K)
                buckets[W].append(t)
            pairs = transient_pairs = 0
            for ts in buckets.values():
                for i, t in enumerate(ts):
                    for u in ts[i+1:]:
                        require(xs[t] == xs[u], 'decoded identical word gives identical state')
                        pairs += 1
                        transient_pairs += int(t < K and u < K)
            require(transient_pairs == 0, 'no decoded-word repetition on a distinct transient')
            rows.append(dict(length=ell, decoded_full_pd_times=eligible,
                             decoded_transient_times=transient,
                             equal_window_pairs=pairs, transient_pairs=transient_pairs))
        out.append(dict(label=label, seed=str(n), a=a, c=c, K=K, p=p,
                        complete_full_pd_count=len(good), windows=rows))
    return out


def decodable_population():
    require(8*27**13 < 32**13, 'exact ternary pd horizon')
    out = []
    for ell in (4, 8, 12, 16):
        decoded = shallow = distinct_tail = 0
        histogram = Counter()
        for n in range(1, 2**ell):
            x, k = n, 0
            states = []
            for _ in range(ell):
                states.append(x)
                k += x % 2
                x = step(x)
            if x >= 3**k:
                continue
            decoded += 1
            if pd_from_height(x):
                shallow += 1
                distinct_tail += int(len(set(states + [x])) == ell + 1)
                histogram[k] += 1
        out.append(dict(length=ell, possible_words=2**ell, decoded_positive_words=decoded,
                        decoded_full_pd_words=shallow,
                        decoded_full_pd_words_with_distinct_window=distinct_tail,
                        odd_count_histogram=dict(sorted(histogram.items()))))
    return out


def haar_pd():
    # Forward independent finite-word count; a violating run may start before
    # H and continue after H, so the tail includes every unresolved start.
    out = []
    for H in (8, 12, 16):
        counts = Counter()
        for w in range(1 << H):
            bits = [(w >> j) & 1 for j in range(H)]
            d = 0
            while d < H and bits[d]:
                d += 1
            if d > 2 or d == H:
                continue
            ok = True
            for h in range(H):
                run = 0
                while h+run < H and bits[h+run]:
                    run += 1
                if run > d + 2*h//3:
                    ok = False
                    break
            counts[d] += int(ok)
        out.append(dict(H=H, upper_probabilities={str(d):str(F(counts[d],2**H)) for d in range(3)}))
    # Independent block recurrence with exact terminal bounds.
    intervals = []
    A = 126
    for d in range(3):
        def m(a):
            return d+2*a//3
        tail = sum((F(1, 2**(m(a)+1)) for a in range(A,A+3)),F())*F(4,3)
        bounds = []
        for boundary in (1-tail, F(1)):
            f = {}
            for a in range(A-1,d,-1):
                f[a] = sum((F(1,2**(run+1))*f.get(a+run+1,boundary)
                            for run in range(m(a)+1)),F())
            bounds.append(F(1,2**(d+1))*f[d+1])
        lo, hi = bounds
        require(0 < lo <= hi and hi-lo < F(1,10**25), 'certified Haar interval width')
        for row in out:
            require(hi <= F(row['upper_probabilities'][str(d)]), 'independent finite-word upper bound')
        intervals.append(dict(d=d, lower=str(lo), upper=str(hi), width=str(hi-lo),
                              decimal_display=float((lo+hi)/2)))
    return dict(finite_word_counts=out, per_depth=intervals)


def reciprocal_window():
    xs, good, K, p = full_sequence(2081751768559, extra=0)
    N = 853
    # All lag increments are distinct through this cut, so the original bank
    # and its product closure contain constants only at every preceding cut.
    for h in range(1,N):
        increments = [xs[t+h]-xs[t] for t in range(N-h)]
        require(len(increments)==len(set(increments)), 'empty original return bank')
    candidates = []
    r = 4
    for A, B in zip(good,good[1:]):
        if B > N or A < 64:
            continue
        gain = F(B,B+4**r)-F(A,A+4**r)
        reciprocal = sum((F(1,x) for x in xs[A:B]),F())
        ratio = gain / reciprocal
        candidates.append((ratio,A,B,gain,reciprocal))
    ratio,A,B,gain,reciprocal = max(candidates)
    require(ratio > 10**7, 'no unit reciprocal local payment even after source cutoff')
    b = xs[0].bit_length()
    R = 0
    while 4**R < b:
        R += 1
    require(r > R, 'test lies after permanent source cutoff')
    return dict(n=xs[0], K=K, p=p, collision_free_cut=N, scale=r, source_cutoff=R,
                full_pd_window=[A,B], start_state=str(xs[A]), end_state=str(xs[B]),
                scale_cost_increase=str(gain), reciprocal_charge=str(reciprocal),
                ratio=str(ratio), ratio_display=float(ratio),
                scope='refutes coefficient-one local charge, not a source-dependent amortized estimate')


def run():
    results = {}
    for name, fn in [('scalar_counter',scalar_counter), ('word_coefficients',word_coefficients),
                     ('past_windows',past_window_cases), ('population',decodable_population),
                     ('haar_pd',haar_pd), ('reciprocal_window',reciprocal_window)]:
        results[name] = fn()
        print(name+' checked', flush=True)
    require(5**50 < 2**69*3**30, 'L4706 entropy inequality')
    print('All exact checks passed.',flush=True)

    return results
