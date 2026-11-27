"""Structured attack on combined size certificates, in O(m*K) pairs.

Inside a run T_l=(3/2)^l T_0. Stripping factors 2 and 3 makes a
cross-run difference depend only on the difference of its two phase
indices. This checks all pairs without enumerating K squared pairs.
"""
from .support import require
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
from .rotation_defect import data, rots, strip

def block_data(aa, bb, H=2):
    K, E = (sum(aa), sum(aa) + sum(bb))
    M = 2 ** H - 1
    D = 2 ** E - 3 ** K
    require(D > 0, 'terraced_difference: D > 0')
    kp = ep = T = 0
    for a, b in zip(aa, bb):
        T += 3 ** (K - kp - a) * 2 ** (ep + a - 1) * ((2 ** b - 1) // M)
        kp += a
        ep += a + b
    require(T % 2 ** (aa[0] - 1) == 0, 'terraced_difference: T % 2 ** (aa[0] - 1) == 0')
    C = T // 2 ** (aa[0] - 1)
    cores = []
    for i, (a, b) in enumerate(zip(aa, bb)):
        require(C % 2, 'terraced_difference: C % 2')
        cores.append(C)
        num = 3 ** a * C + D * ((2 ** b - 1) // M)
        power = 2 ** (aa[(i + 1) % len(aa)] + b)
        require(num % power == 0, 'terraced_difference: num % power == 0')
        C = num // power
    require(C == cores[0], 'terraced_difference: C == cores[0]')
    return (D, M, T, cores)

def compressed_min(aa, bb, H=2, stop_below=False):
    D, M, T, cores = block_data(aa, bb, H)
    sc = list(map(strip, cores))
    best = min(sc)
    best_kind = 'point'
    pairs = 0
    for i, j in combinations(range(len(aa)), 2):
        d = abs(sc[i] - sc[j])
        if d and strip(d) < best:
            best = strip(d)
            best_kind = 'normalized_pair'
    if stop_below and M * best < D:
        return (D, M, T, cores, best, best_kind, pairs, False)
    starts = [c * 2 ** (a - 1) for a, c in zip(aa, cores)]
    for i, j in combinations(range(len(aa)), 2):
        x, y = (starts[i], starts[j])
        for ll in range(aa[i]):
            d = abs(x - y)
            if d:
                val = strip(d)
                pairs += 1
                if val < best:
                    best, best_kind = (val, 'raw_pair')
            if stop_below and M * best < D:
                return (D, M, T, cores, best, best_kind, pairs, False)
            if ll + 1 < aa[i]:
                require(x % 2 == 0, 'terraced_difference: x % 2 == 0')
                x = 3 * x // 2
        x, y = (starts[i], starts[j])
        for ll in range(1, aa[j]):
            require(y % 2 == 0, 'terraced_difference: y % 2 == 0')
            y = 3 * y // 2
            d = abs(x - y)
            if d:
                val = strip(d)
                pairs += 1
                if val < best:
                    best, best_kind = (val, 'raw_pair')
            if stop_below and M * best < D:
                return (D, M, T, cores, best, best_kind, pairs, False)
    return (D, M, T, cores, best, best_kind, pairs, True)

def profile(K, E, a0):
    aa = [a0]
    prefix = a0
    while prefix < K:
        ii = len(aa)
        nxt = (3 ** prefix).bit_length() - 1 - prefix + a0 - 2 * ii
        if nxt < 1:
            return None
        nxt = min(nxt, K - prefix)
        aa.append(nxt)
        prefix += nxt
    bb = [2] * (len(aa) - 1) + [E - K - 2 * (len(aa) - 1)]
    if bb[-1] < 2 or bb[-1] % 2:
        return None
    return (aa, bb)

def run_finite_examples():
    import random
    rng = random.Random(41065)
    checked = 0
    for _ in range(200):
        m = rng.randrange(2, 7)
        aa = [rng.randrange(1, 10) for _ in range(m)]
        bb = [2 * rng.randrange(1, 4) for _ in range(m)]
        w = tuple((e for a, b in zip(aa, bb) for e in [1] * (a - 1) + [1 + b]))
        DD, HH, TT, ta = data(w)
        if DD <= 0 or HH != 2:
            continue
        D, M, T, cs, best, _, _, complete = compressed_min(aa, bb)
        require((D, T) == (DD, TT) and complete, 'terraced_difference: (D, T) == (DD, TT) and complete')
        Ts = [data(z)[2] for z in rots(w)]
        sc = set(map(strip, Ts))
        brute = min(sc)
        for vals in (set(Ts), sc):
            for x, y in combinations(vals, 2):
                brute = min(brute, strip(x - y))
        require(best == brute, 'terraced_difference: best == brute')
        checked += 1
    print(json.dumps(dict(compression_checks=checked)), flush=True)
    for K, E in [(41, 65), (612, 970), (15601, 24727)]:
        found = False
        for a0 in range(4, 11):
            p = profile(K, E, a0)
            if p is None:
                continue
            aa, bb = p
            D, M, T, cs, best, kind, pairs, complete = compressed_min(aa, bb, stop_below=True)
            minT = min((c * 2 ** (a - 1) for a, c in zip(aa, cs)))
            rec = dict(K=K, E=E, aa=aa, bb=bb, tau=gcd(D, T), a0=a0, min_shifted_value_floor=M * minT // D, best_ratio_millionths_floor=10 ** 6 * M * best // D, kind=kind, D_bits=D.bit_length(), certificate_bits=best.bit_length(), reduced_pairs_tested=pairs, complete=complete, breaks=M * best >= D)
            print(json.dumps(rec), flush=True)
            if rec['breaks']:
                found = True
                break
        if found:
            break
