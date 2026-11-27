"""Exact structured adversaries for the proposed ordered-chain estimate.

Exploratory logarithms only rank margins. Integer equalities and all word / gap
predicates are checked exactly. This is not an asymptotic verification.
"""
import bootstrap
from checks import require
import json
import math
import sys
from pathlib import Path
from chain import lg, out, v2, v3

def greedy(n, max_three=None):
    result = []
    while n:
        q, p, best = (1, 0, 1)
        while q <= n and (max_three is None or p <= max_three):
            b = (n // q).bit_length() - 1
            best = max(best, q << b)
            q *= 3
            p += 1
        result.append(best)
        n -= best
    return result

def order_tolls(terms, s, N):
    """Merge only positive terms; enforce separated binary and ternary phases.

    Equal binary phases are combined and reinserted. Then adjacent violations
    are combined, including too short a terminal binary gap. No discarded term.
    """
    work = terms[:]
    while True:
        buckets = {}
        for x in work:
            while v2(x) in buckets:
                x += buckets.pop(v2(x))
            buckets[v2(x)] = x
        work = [buckets[b] for b in sorted(buckets)]
        bad = next((i for i in range(len(work) - 1) if v2(work[i + 1]) - v2(work[i]) < s or v3(work[i]) - v3(work[i + 1]) < s), None)
        if bad is not None:
            work[bad:bad + 2] = [work[bad] + work[bad + 1]]
            continue
        if len(work) > 1 and N - v2(work[-1]) < s:
            work[-2:] = [work[-2] + work[-1]]
            continue
        return work

def greedy_cycles():
    records = []
    for N in [512, 1024, 2048, 4096, 8192]:
        P = int(N / math.log2(3))
        while 3 ** (P + 1) < 1 << N:
            P += 1
        while 3 ** P >= 1 << N:
            P -= 1
        source = 3 ** P
        for s in [8, 32, 64, 128, 256]:
            raw = greedy((1 << N) - source, P - s)
            tolls = order_tolls(raw, s, N)
            require(sum(tolls) + source == 1 << N, 'sum(tolls) + source == 1 << N')
            require(v2(tolls[0]) == 0, 'v2(tolls[0]) == 0')
            require(all((v2(y) - v2(x) >= s for x, y in zip(tolls, tolls[1:]))), 'all((v2(y) - v2(x) >= s for x, y in zip(tolls, tolls[1:])))')
            require(all((v3(x) - v3(y) >= s for x, y in zip(tolls, tolls[1:]))), 'all((v3(x) - v3(y) >= s for x, y in zip(tolls, tolls[1:])))')
            require(N - v2(tolls[-1]) >= s, 'N - v2(tolls[-1]) >= s')
            source_gap = P - v3(tolls[0])
            phases = [P] + [v3(x) for x in tolls]
            bs = [v2(x) for x in tolls] + [N]
            coeffs = [out(x) for x in tolls]
            bank = 1
            floors = []
            for i, C in enumerate(coeffs):
                D, K = (phases[i] - phases[i + 1], bs[i + 1] - bs[i])
                require(D > 0, 'D > 0')
                z = 3 ** D * bank + C
                require(z % (1 << K) == 0, 'z % (1 << K) == 0')
                bank = z >> K
                require(bank > 0 and bank % 2 == 1, 'bank > 0 and bank % 2 == 1')
                floors.append(K - lg(C))
            require(bank == 1, 'bank == 1')
            R = 0.99 * N - sum((lg(C) for C in coeffs))
            records.append(dict(N=N, s=s, source_phase=P, raw_terms=len(raw), ordered_terms=len(tolls), source_gap=source_gap, all_gaps_admissible=source_gap >= s, loss=round(R, 5), loss_per_term=round(R / len(tolls), 5), min_floor=round(min(floors), 5)))
            print(json.dumps(records[-1]), flush=True)
    return records

def candidates(m, s, span_factor=8):
    """Near-unit multipliers, with all integer K in a 17-bit centered band."""
    hits = []
    best = None
    y = 3 ** s * m
    for D in range(s, span_factor * s + 1):
        center = round(D * math.log2(3))
        for k in range(max(s, center - 8), center + 9):
            C = -y % (1 << k)
            z = y + C
            K = v2(z)
            m2 = z >> K
            require(C > 0 and z == 3 ** D * m + C and z == m2 << K,
                    'complete integer candidate identity')
            require(K >= k >= s and m2 > 0 and m2 % 2 == 1,
                    'exact candidate clock and positive odd bank')
            r = K - lg(C)
            rec = (r - 0.01 * (K + lg(m2) - lg(m)), D, K, m2, C, r)
            if best is None or rec[0] > best[0]:
                best = rec
            bits = C.bit_length()
            meets = 1000 * bits <= 951 * K or (1000 * (bits - 1) <= 951 * K and C ** 1000 <= 1 << 951 * K)
            if meets:
                hits.append(rec)
        y *= 3
    hits.sort(reverse=True)
    return (hits, best)

def floor_search():
    for s in [256, 384, 512]:
        for M in [1, 7, 27, 97]:
            hits, best = candidates(M, s)
            longest = 0
            histories = []
            frontier = [(M, [])]
            for depth in range(3):
                new = []
                for m, hist in frontier[:4]:
                    children, _ = candidates(m, s)
                    for item in children[:4]:
                        _, D, K, m2, C, r = item
                        new.append((m2, hist + [(D, K, C)]))
                if not new:
                    break
                longest = depth + 1
                histories = new
                frontier = new[:4]
            _, D, K, m2, C, r = best
            print(json.dumps(dict(s=s, M=M, first_hits=len(hits), longest=longest, best_increment=round(best[0], 5), best_D=D, best_K=K, best_margin=round(r, 5), tested_D_max=8 * s, witness=histories[0][1] if histories else [])), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'greedy':
        greedy_cycles()
    else:
        floor_search()
