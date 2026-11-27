"""Complete weighted cyclic-prefix search; no duplicate-half filtering.

Outputs are exploratory floats; cyclic windows, LCPs, and small brute-force
cross-checks are exact. Each LCP component keeps its two least height leaves.
"""
import json
import math
import random
from pathlib import Path

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
ASSETS = SOURCE_ASSETS


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def cyclic_order(bits):
    n = len(bits)
    rank = list(bits)
    order = list(range(n))
    k = 1
    while k < n:
        keys = [(rank[i], rank[(i + k) % n]) for i in range(n)]
        order.sort(key=keys.__getitem__)
        new = [0] * n
        for j in range(1, n):
            new[order[j]] = new[order[j - 1]] + (keys[order[j]] != keys[order[j - 1]])
        rank = new
        if rank[order[-1]] == n - 1:
            break
        k *= 2
    return order


def lcp(bits, i, j):
    n = len(bits)
    h = 0
    while h < n and bits[(i + h) % n] == bits[(j + h) % n]:
        h += 1
    return h


def best_pair(bits, heights):
    n = len(bits)
    order = cyclic_order(bits)
    edges = sorted(((lcp(bits, order[t - 1], order[t]), t - 1, t)
                    for t in range(1, n)), reverse=True)
    parent = list(range(n))
    lows = [[(heights[i], i)] for i in order]

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    best = (-float('inf'), None)
    for h, u, v in edges:
        a, b = find(u), find(v)
        check(a != b, 'adjacent LCP edges form a tree')
        parent[b] = a
        lows[a] = sorted(lows[a] + lows[b])[:2]
        second, j = lows[a][1]
        score = h - second
        if score > best[0]:
            i = lows[a][0][1]
            best = (score, {'pair': [i, j], 'LCP': h,
                            'max_log2_height': second})
    return {'margin': best[0], **best[1], 'rho': edges[0][0]}


def selfcheck():
    rng = random.Random(1601)
    for n in range(3, 40):
        for _ in range(4):
            bits = [rng.randrange(2) for _ in range(n)]
            hs = [rng.randrange(300) / 8 for _ in range(n)]
            got = best_pair(bits, hs)['margin']
            want = max(lcp(bits, i, j) - max(hs[i], hs[j])
                       for i in range(n) for j in range(i))
            check(got == want, (n, bits, got, want))
    return 148


def log2int(n):
    shift = max(0, n.bit_length() - 54)
    return math.log2(n >> shift) + shift


def data_from_bits(bits):
    n, k = len(bits), sum(bits)
    lam = n * math.log(2) - k * math.log(3)
    check(lam > 0, 'positive closed source')
    P = [0.0]
    for b in bits:
        P.append(P[-1] + b * math.log(3) - math.log(2))
    root = min(range(n), key=P.__getitem__)
    bits = bits[root:] + bits[:root]
    P = [0.0]
    for b in bits:
        P.append(P[-1] + b * math.log(3) - math.log(2))
    mass = sum(math.exp(-P[j]) for j, b in enumerate(bits) if b) / 3
    x0 = mass / math.expm1(lam)
    acc = 0.0
    logx = []
    for j, b in enumerate(bits):
        logx.append(P[j] / math.log(2) + math.log2(x0 + acc))
        if b:
            acc += math.exp(-P[j]) / 3
    # Direct logarithmic formula avoids enormous powers for sampled words.
    logH0 = math.log2(k / (3 * -math.expm1(-lam)))
    bound = [logH0 + (lam + P[j]) / math.log(2) for j in range(n)]
    return bits, P[:-1], logx, bound, x0


def main():
    print('brute checks', selfcheck(), flush=True)
    data = json.loads((ASSETS / 'sources.json').read_text())
    words = [(row[0], row[1]) for row in data['sources']
             if row[0] in ['original 306', 'modified 306', 'third 306']]
    words += [('profile ' + str(row['K']), row['word']) for row in data['profiles']]
    words += [('long ' + str(row['trial']), row['word']) for row in data['long']]
    out = {'stress': [], 'random': []}
    for name, w in words:
        bits = [b for e in w for b in [1] + [0] * (e - 1)]
        bits, P, logx, bound, x0 = data_from_bits(bits)
        row = {'name': name, 'A': len(bits), 'K': sum(bits),
               'actual': best_pair(bits, logx), 'paid': best_pair(bits, bound)}
        out['stress'].append(row)
        print(row, flush=True)
    for n in [4000, 64000, 256000]:
        for seed in range(2):
            rng = random.Random(seed)
            k = int(n * math.log(2) / math.log(3))
            ones = set(rng.sample(range(n), k))
            bits = [int(i in ones) for i in range(n)]
            bits, P, logx, bound, x0 = data_from_bits(bits)
            # This maximizes the claimed m-threshold exactly over all pairs,
            # within the floating walk model (no low-phase or 64-row cutoff).
            relative = [x - math.log2(x0) for x in logx]
            row = {'A': n, 'K': k, 'seed': seed, 'log2x0': math.log2(x0),
                   'threshold': best_pair(bits, relative),
                   'walk_threshold': best_pair(bits, [p / math.log(2) for p in P]),
                   'paid': best_pair(bits, bound)}
            out['random'].append(row)
            print(row, flush=True)
    (HERE / 'pairs_corrected.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
