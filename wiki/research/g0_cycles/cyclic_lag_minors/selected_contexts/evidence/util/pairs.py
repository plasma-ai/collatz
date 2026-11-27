"""Complete pair valuation trees on two retained closed rational sources."""
import itertools
import json
import math
import random
from fractions import Fraction
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
HERE = OUTPUT

def source(word, mu=3, c=1):
    k, a = (len(word), sum(word))
    d = 2 ** a - mu ** k
    s, b = (0, 0)
    for e in word:
        s = mu * s + 2 ** b
        b += e
    n, bits = ([], [])
    x = c * s
    for e in word:
        n.append(x)
        bits.append(1)
        y = mu * x + c * d
        for r in range(1, e):
            require(y % 2 ** r == 0, 'y % 2 ** r == 0')
            n.append(y >> r)
            bits.append(0)
        require(y % 2 ** e == 0, 'y % 2 ** e == 0')
        x = y >> e
    require(x == c * s, 'x == c * s')
    require(all((y % 2 == bit for y, bit in zip(n, bits))), 'all((y % 2 == bit for y, bit in zip(n, bits)))')
    if d < 0:
        d, n = (-d, [-y for y in n])
    return (n, bits, d)

def core(n, primes=(2, 3)):
    n = abs(n)
    require(n, 'n')
    val = []
    for p in primes:
        v = 0
        if p == 2:
            v = (n & -n).bit_length() - 1
            n >>= v
        else:
            powers = [p]
            while n % powers[-1] ** 2 == 0:
                powers.append(powers[-1] ** 2)
            for j in reversed(range(len(powers))):
                if n % powers[j] == 0:
                    n //= powers[j]
                    v += 1 << j
        val.append(v)
    return (n, val)

def random_word(trial, a=24727, k=15601):
    """Retained first and third Random(7) compositions, rotated to the minimum."""
    word = json.loads((EVIDENCE / 'assets/inputs.json').read_text())['large_words'][str(trial)]
    require(len(word) == k and sum(word) == a, 'declared complete word')
    return word

def max_valuation(n, prime):
    """Digit tree; exits only when every residue class is a singleton."""
    groups = [list(range(len(n)))]
    mod, depth, duplicates = (1, 0, [])
    while groups:
        mod *= prime
        depth += 1
        nxt = []
        for g in groups:
            cells = {}
            for i in g:
                cells.setdefault(n[i] % mod, []).append(i)
            nxt.extend((h for h in cells.values() if len(h) > 1))
        duplicates.append(sum((len(h) * (len(h) - 1) // 2 for h in nxt)))
        groups = nxt
    return (depth - 1, duplicates)

def grid(n, d, upper3=None, nonintegral=False):
    """Exact min via all 3-adic nodes and 2-adic subdivisions of each node.

    At a pair's exact (v2,v3), a real-adjacent pair within its joint residue
    class has no larger core norm. Singleton exhaustion proves completeness.
    """
    best = None
    groups3 = [list(range(len(n)))]
    v3, mod3, nodes = (0, 1, 0)
    while groups3:
        if upper3 is not None and v3 > upper3:
            break
        for g in groups3:
            groups2, v2, mod2 = ([g], 0, 1)
            while groups2:
                nodes += len(groups2)
                for h in groups2:
                    hs = sorted(h, key=n.__getitem__)
                    for i, j in zip(hs, hs[1:]):
                        if nonintegral and (n[j] - n[i]) % d == 0:
                            continue
                        val, vp = core(n[j] - n[i])
                        if best is None or val < best[0]:
                            best = (val, i, j, *vp)
                v2 += 1
                mod2 *= 2
                nxt = []
                for h in groups2:
                    cells = {}
                    for i in h:
                        cells.setdefault(n[i] % mod2, []).append(i)
                    nxt.extend((c for c in cells.values() if len(c) > 1))
                groups2 = nxt
        v3 += 1
        mod3 *= 3
        nxt = []
        for h in groups3:
            cells = {}
            for i in h:
                cells.setdefault(n[i] % mod3, []).append(i)
            nxt.extend((c for c in cells.values() if len(c) > 1))
        groups3 = nxt
    if best is None:
        return ({'norm': None, 'max_v3': v3 - 1, 'nodes': nodes}, None)
    return ({'norm': best[0] / d, 'pair': best[1:3], 'vp': best[3:], 'max_v3': v3 - 1, 'nodes': nodes, 'strict': best[0] < d, 'window5': best[0] < 5 * d and best[0] != d}, best)

def triples(n, d, inds, primes=(2, 3)):
    """Three-term second differences and four-term balanced sums, exact."""
    best3, best4 = (None, None)
    zero3 = zero4 = 0
    for i, j, k in itertools.combinations(inds, 3):
        for mid, ends in [(i, (j, k)), (j, (i, k)), (k, (i, j))]:
            v = n[ends[0]] + n[ends[1]] - 2 * n[mid]
            if not v:
                zero3 += 1
                continue
            r, vp = core(v, primes)
            if best3 is None or r < best3[0]:
                best3 = (r, ends[0], mid, ends[1], *vp)
    sums = [(n[i] + n[j], i, j) for i, j in itertools.combinations(inds, 2)]
    for (a, i, j), (b, k, l) in itertools.combinations(sums, 2):
        if len({i, j, k, l}) < 4:
            continue
        v = a - b
        if not v:
            zero4 += 1
            continue
        r, vp = core(v, primes)
        if best4 is None or r < best4[0]:
            best4 = (r, i, j, k, l, *vp)

    def out(b):
        return None if b is None else {'norm': b[0] / d, 'witness': b[1:], 'strict': b[0] < d, 'window5': b[0] < 5 * d and b[0] != d}
    return {'count': len(inds), 'triple': out(best3), 'quad': out(best4), 'zero3': zero3, 'zero4': zero4}

def main():
    out = []
    for trial in [1, 3]:
        word = random_word(trial)
        n, bits, d = source(word)
        require(len(set(n)) == len(n), 'len(set(n)) == len(n)')
        require(n[0] == min(n) > 33 * d, 'n[0] == min(n) > 33 * d')
        v2, d2 = max_valuation(n, 2)
        v3, d3 = max_valuation(n, 3)
        r, b = grid(n, d)
        require(b[0] > 5 * d, 'b[0] > 5 * d')
        print('complete grid', trial, r, 'maxv2', v2, 'maxv3', v3, flush=True)
        inds = sorted((i for i in range(len(n)) if n[i] <= 2 * min(n)), key=n.__getitem__)
        t = triples(n, d, inds)
        print('near-minimum', trial, t, flush=True)
        out.append({'trial': trial, 'word': word, 'grid': r, 'maxv2': v2, 'maxv3': v3, 'v3_collision_counts': d3, 'arity': t})
        (HERE / 'pairs.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
