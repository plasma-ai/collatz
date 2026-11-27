"""Exact word checks; logarithms rank finite controls only.

Every tested integer is followed to 1, so pd scores before that terminal
time are exact: the future 1,2 cycle has a strictly smaller suffix score.
This is not a test of an infinite H1 history.
"""
from checks import require, OUT, BASE, ROOT
from collections import Counter
from itertools import product
from math import log2
from pathlib import Path
import json
import random

HERE = Path(__file__).resolve().parent
ALPHA = log2(3)


def val2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1


def toll(word):
    a = 0
    o = 0
    for t, bit in enumerate(word):
        if bit:
            a *= 3
            o += 1
        else:
            a += 1 << t
    return a, o


def orbit(seed):
    xs = [seed]
    for _ in range(200000):
        if xs[-1] == 1:
            return xs
        n = xs[-1]
        xs.append((3 * n + 1) // 2 if n & 1 else n // 2)
    raise RuntimeError(f"finite control did not reach 1: {seed}")


def inspect(seed):
    xs = orbit(seed)
    ds = [val2(x + 1) for x in xs]
    fs = [3 * d - 2 * t for t, d in enumerate(ds)]
    pd = [False] * len(xs)
    maximum = -10**20
    for t in range(len(xs) - 1, -1, -1):
        maximum = max(maximum, fs[t])
        pd[t] = fs[t] == maximum
    anchors = [t for t in range(len(xs)) if ds[t] and
               (t == 0 or not xs[t - 1] & 1) and pd[t]]
    es = []
    gap_checked = 0
    for c, cp in zip(anchors, anchors[1:]):
        d, dn = ds[c], ds[cp]
        e = c + d
        require(e < cp, 'e < cp')
        word = [x & 1 for x in xs[e:cp]]
        require(word[0] == word[-1] == 0, 'word[0] == word[-1] == 0')
        g = len(word)
        a, o = toll(word)
        m = (xs[c] + 1) >> d
        mn = (xs[cp] + 1) >> dn
        k, dd = g + dn, d + o
        require((mn << k) == 3**dd * m + a, 'mn << k == 3 ** dd * m + a')
        require(a >= (1 << g) - 1, 'a >= (1 << g) - 1')
        require(a <= (3 ** (g - 2) + (1 << (g - 1)) if g >= 2 else 1), 'a <= (3 ** (g - 2) + (1 << g - 1) if g >= 2 else 1)')
        q = 3 * dn - 2 * g
        require(q <= 5 * d, 'q <= 5 * d')
        # This is the late-H1 case, not every finite pd-anchor gap.
        if not pd[e]:
            require(0 < q <= 5 * d, '0 < q <= 5 * d')
            require(2 * g < 3 * dn, '2 * g < 3 * dn')
            require(2 * g >= 3 * dn - 5 * d, '2 * g >= 3 * dn - 5 * d')
            gap_checked += 1
        es.append(dict(c=c, cp=cp, d=d, dn=dn, G=g, o=o,
                       K=k, D=dd, A=a, m=m, mn=mn,
                       nonpd_exit=not pd[e], Q=q,
                       pd_min=min(ds[t] for t in range(c, cp+1) if pd[t])))
    # Only complete stretches whose exit is non-pd; keep all shallow letters.
    best = {}
    exact_windows = 0
    for begin in range(len(es)):
        n = s = 0
        costs = loss = 0.0
        aprod = hprod = 1
        min_depth = es[begin]['d']
        for end in range(begin, len(es)):
            z = es[end]
            if not z['nonpd_exit']:
                break
            n += z['K']
            s += z['D']
            costs += log2(z['A'])
            loss += log2(2 + z['K'] + z['D'])
            aprod *= z['A']
            hprod *= 2+z['K']+z['D']
            min_depth = min(min_depth, z['pd_min'])
            denominator = es[begin]['m']*aprod
            # epsilon=1/100, C=2, additive constant zero; all exact.
            if denominator < (1 << n):
                require((1 << (99*n)) <= 3**s*(denominator*hprod*hprod)**100, '1 << 99 * n <= 3 ** s * (denominator * hprod * hprod) ** 100')
            exact_windows += 1
            ex = n - log2(es[begin]['m']) - costs
            c_needed = (ex - .01 * (n + ALPHA * s)) / loss
            for floor in (1, 2, 3, 4, 8, 16):
                if min_depth >= floor and (floor not in best or
                                           c_needed > best[floor]['ratio']):
                    best[floor] = dict(ratio=c_needed, seed=str(seed),
                        begin=begin, end=end+1, edges=es[begin:end+1],
                        Ex=ex, N=n, S=s, logloss=loss,
                        residuals={str(c): ex-.01*(n+ALPHA*s)-c*loss
                                   for c in range(1,21)})
    return dict(steps=len(xs)-1, pd_anchors=len(anchors),
                checked_gaps=gap_checked, exact_C2_windows=exact_windows,best=best)


def word_census():
    rows = []
    thirteen = []
    for g in range(1, 15):
        words = [(0,)] if g == 1 else ((0,)+w+(0,) for w in product((0,1), repeat=g-2))
        seen = set()
        minimum = None
        maximum = 0
        for word in words:
            a, o = toll(word)
            require(a >= (1 << g) - 1, 'a >= (1 << g) - 1')
            require(a <= (3**(g-2)+(1 << (g-1)) if g >= 2 else 1), 'a <= (3 ** (g - 2) + (1 << g - 1) if g >= 2 else 1)')
            # The affine data are injective on parity words of fixed length.
            require((o, a) not in seen, '(o, a) not in seen')
            seen.add((o, a))
            minimum = a if minimum is None else min(minimum, a)
            maximum = max(maximum, a)
            if a == 13:
                thirteen.append(dict(word=word,G=g,o=o,A=a))
        rows.append(dict(G=g,words=len(seen),min=minimum,max=maximum))
    require(not thirteen, 'not thirteen')
    # All possible G with A=13 have G<=3 by the proved lower bound.
    return dict(rows=rows, toll13=thirteen,
                forbidden13_complete_because='A>=2^G-1 implies G<=3')


def main():
    random.seed(38102)
    seeds = sorted(set(range(1, 4096, 2)) | {7,27,379,703,4099,77031,837799} |
                   {random.getrandbits(bits) | 1 for bits in (64,128,256,512,1024)
                    for _ in range(12)})
    aggregate = Counter()
    best = {}
    for seed in seeds:
        r = inspect(seed)
        aggregate.update({k:r[k] for k in ('steps','pd_anchors','checked_gaps','exact_C2_windows')})
        for floor,z in r['best'].items():
            if floor not in best or z['ratio'] > best[floor]['ratio']:
                best[floor] = z
    result = dict(seeds=list(map(str,seeds)), counts=dict(aggregate), best=best,
                  words=word_census(),
                  scope='finite convergent controls; no H1 inference')
    require((1 << 990) > 3**12*(15*24)**100, '1 << 990 > 3 ** 12 * (15 * 24) ** 100')  # actual one-edge C=1 failure
    (OUT / 'phase_tests.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(seed_count=len(seeds),counts=dict(aggregate),
          best={k:{x:v for x,v in z.items() if x!='edges' and x!='residuals'}
                for k,z in best.items()},words=result['words']),indent=2))


if __name__ == '__main__':
    main()
