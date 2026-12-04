"""Exact four-source Hall test against native one-exchange neighbours.
The extra sources are independent members of the SAME full A_h. They are
never treated as successive endpoints of the four distinguished originals.
Payment of this one demand set does not permit reusing its suppliers for
all other demand sets.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, json, itertools
from common import OUT, raw_block, EPS, need, capacities, SCALE, lam

def native(x, h):
    y, t, A, last = raw_block(x, h, 3, 1)
    k = t - int(last == h)
    if not (100 * k < 99 * h and (EPS + 1) * 3 ** (k + 1) > 1 << h + 45 and ((EPS + 1) * 3 ** t >= EPS * (1 << A))):
        return None
    H = (3 ** t * x).bit_length() - 1 - A
    if H < h:
        return None
    C = (y << A) - 3 ** t * x
    n = x
    word = 0
    for i in range(h):
        b = n & 1
        word |= b << i
        n = (3 * n + 1) // 2 if b else n // 2
    need(word.bit_count() == k, 'native first word count')
    nn = (3 * y + 1) // 2
    bits = []
    w = []
    ww = 0
    cc = 3 * C + (1 << A)
    TT = t + 1
    AA = A + 1
    for i in range(H):
        b = nn & 1
        bits.append(b)
        w.append(ww)
        ww += b
        if b:
            cc = 3 * cc + (1 << AA)
            TT += 1
        AA += 1
        nn = (3 * nn + 1) // 2 if b else nn // 2
        need(nn << AA == 3 ** TT * x + cc, 'unchanged full carry at local supplier reveal')
    return dict(x=x, word=word, t=t, A=A, H=H, k=k, bits=bits, w=w)

def source(word, h, k):
    C = 0
    for i in range(h):
        if word >> i & 1:
            C = 3 * C + (1 << i)
    x = (1 << h) + -C * pow(3 ** k, -1, 1 << h) % (1 << h)
    return x

def panel(h, xs):
    seeds = {x: native(x, h) for x in xs}
    need(all(seeds.values()), 'all panel originals in unchanged core')
    allnodes = dict(seeds)
    neighbours = {x: set() for x in xs}
    words = {}
    for x, z in seeds.items():
        word = z['word']
        ones = [i for i in range(1, h) if word >> i & 1]
        zeros = [i for i in range(1, h) if not word >> i & 1]
        for i in ones:
            for j in zeros:
                v = word ^ 1 << i ^ 1 << j
                if v not in words:
                    y = source(v, h, z['k'])
                    zz = native(y, h)
                    words[v] = (y, zz)
                    if zz is not None:
                        need(zz['word'] == v, 'carry inverse recovers exactly the exchanged word')
                        allnodes[y] = zz
                y, zz = words[v]
                if zz is not None:
                    neighbours[x].add(y)
    memo = {}
    rows = []
    total = 0
    totaldemand = 0
    for r in range(1, max((z['H'] for z in seeds.values())) + 1):
        positive = [x for x, z in seeds.items() if z['H'] >= r and z['bits'][r - 1]]
        if not positive:
            continue
        demand = {}
        supply = {}

        def cap(z):
            key = (z['t'] + z['w'][r - 1], z['A'] + r - 1, z['H'] - r + 1)
            if key not in memo:
                memo[key] = capacities(*key)
            return memo[key]
        for x in positive:
            demand[x] = cap(seeds[x])[1]
        pool = set.union(*(neighbours[x] for x in positive))
        for y in pool:
            z = allnodes[y]
            if z['H'] >= r and (not z['bits'][r - 1]):
                supply[y] = cap(z)[0]
        maxdef = 0
        cut = []
        minmargin = None
        for mask in range(1, 1 << len(positive)):
            S = [positive[j] for j in range(len(positive)) if mask >> j & 1]
            N = set.union(*(neighbours[x] for x in S))
            d = sum((demand[x] for x in S))
            s = sum((supply.get(y, 0) for y in N))
            margin = s - d
            if minmargin is None or margin < minmargin:
                minmargin = margin
            if d - s > maxdef:
                maxdef = d - s
                cut = S
        total += maxdef
        totaldemand += sum(demand.values())
        rows.append(dict(r=r, positive=list(map(str, positive)), available_negative_sources=len(supply), maximum_deficiency_upper_units=maxdef, minimum_Hall_margin_units=minmargin, cut=list(map(str, cut))))
    out = dict(h=h, seeds=list(map(str, xs)), native_union_size=len(allnodes), neighbour_counts={str(x): len(z) for x, z in neighbours.items()}, capacity_states=len(memo), demand_upper_units=totaldemand, deficiency_upper_units=total, deficiency_fraction=total / totaldemand, rows=rows, standing='Exact finite Hall test, separate original source capacities; no global simultaneous allocation claimed.')
    (OUT / f'local_transport_h{h}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}), flush=True)
if __name__ == '__main__':
    panel(4, [27])
    for h, m, r in [(75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)]:
        panel(h, [r + (1 << m) * q for q in range(4, 8)])
