"""Complete PS / PS_3 decision with original numerators and safe filters.

All float coordinate enclosures are verified by exact integer cross-products.
Interval operations round outward with nextafter. Candidate inequalities are
decided in original integers. Output distinguishes witnesses from full absence.
"""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import argparse
import itertools
import json
import math
import os
import time
from pathlib import Path

import numpy as np
from source import source, norm_num

NEG = -np.inf
POS = np.inf


def encl(D, ns):
    ix = sorted(range(len(ns)), key=ns.__getitem__)
    ns = [ns[i] for i in ix]
    xs = np.array([n / D for n in ns])
    require((np.all(np.isfinite(xs)) and np.all(xs > 0)), 'verify: 26')
    lo, hi = np.nextafter(xs, NEG), np.nextafter(xs, POS)
    for N, a, b in zip(ns, lo, hi):
        an, ad = float(a).as_integer_ratio()
        bn, bd = float(b).as_integer_ratio()
        require((an * D <= N * ad and N * bd <= bn * D), 'verify: 31')
    require((np.all(lo[:-1] <= lo[1:]) and np.all(hi[:-1] <= hi[1:])), 'verify: 32')
    return ix, ns, lo, hi


def pairs(D, ns, labels, lo, hi):
    n = len(ns)
    M2, M3 = 1 << 40, 3 ** 24
    r2 = np.array([x % M2 for x in ns], dtype=np.int64)
    r3 = np.array([x % M3 for x in ns], dtype=np.int64)
    v3 = np.ones(6561, dtype=np.int64)
    for i in range(1, 6561):
        v3[i] = 3 * v3[i // 3] if i % 3 == 0 else 1
    exact = zeros = 0
    for i in range(n):
        d2 = (r2[i + 1:] - r2[i]) % M2
        m2 = d2 & -d2
        d3 = (r3[i + 1:] - r3[i]) % M3
        m3 = v3[d3 % 6561]
        mask = d3 % 6561 == 0
        for scale in (6561, 6561 ** 2):
            at = np.flatnonzero(mask)
            digit = (d3[at] // scale) % 6561
            m3[at] *= 6561 * v3[digit]
            mask[at[digit != 0]] = False
        upper = np.nextafter(m2.astype(float) * m3.astype(float), POS)
        lower = np.nextafter(lo[i + 1:] - hi[i], NEG)
        candidates = (lower < upper) | (d2 == 0) | (d3 == 0)
        for off in np.flatnonzero(candidates):
            j = i + 1 + int(off)
            N = ns[j] - ns[i]
            if N == 0:
                zeros += 1
                continue
            exact += 1
            if norm_num(N, even=True) < D:
                return dict(exists=True, witness=[(1, labels[j]), (-1, labels[i])],
                            norm=norm_num(N, even=True) / D, exact=exact, zeros=zeros)
    return dict(exists=False, complete=True, count=n * (n - 1) // 2,
                exact=exact, zeros=zeros)


def triples(D, ns, labels, lo, hi, T=20):
    n = len(ns)
    M, B = 3 ** T, 3 ** (T - 1)
    require((M * (M // 2 + 1) < 2 ** 63), 'verify: 76')
    require((B < 2 ** 53), 'verify: 77')
    rs = np.array([x % M for x in ns], dtype=np.int64)
    order = np.argsort(rs, kind='stable')
    sr = rs[order]
    indices = np.arange(n)
    counts = dict(support1=0, support2=0, low3=0, high3=0, positive3=0,
                  low3_intervals=0, omitted_repeated_indices=0,
                  omitted_unit_relations=0)
    by_num = {N: i for i, N in enumerate(ns)}
    plus = np.array([by_num.get(2 * N - D, -1) for N in ns], dtype=np.int64)
    minus = np.array([by_num.get(2 * N + D, -1) for N in ns], dtype=np.int64)
    # Cached exact unit relations 2*a_j-a_k = +/-1 reduce a whole
    # family 2*a_i+2*a_j-a_k to 2*a_i+/-1. They are not discarded
    # unless that actual affine value has been checked to fail.
    goodplus = [norm_num(2 * N + D) < D for N in ns]
    goodminus = [norm_num(2 * N - D) < D for N in ns]
    lookup = np.ones(6561, dtype=np.int64)
    for j in range(1, 6561):
        lookup[j] = 3 * lookup[j // 3] if j % 3 == 0 else 1

    def factors(r):
        out = lookup[r % 6561]
        active = r % 6561 == 0
        for scale in (6561, 6561 ** 2):
            at = np.flatnonzero(active)
            digit = (r[at] // scale) % 6561
            out[at] *= 6561 * lookup[digit]
            active[at[digit != 0]] = False
        return out
    started = time.monotonic()
    def consider(terms, category):
        counts[category] += 1
        if len({i for c, i in terms}) != len(terms):
            return None
        N = sum(c * ns[i] for c, i in terms)
        require((N % 2), 'verify: 112')
        f = norm_num(N)
        if f < D:
            return dict(exists=True, witness=[(c, labels[i]) for c, i in terms],
                        norm=f / D, counts=counts, seconds=time.monotonic() - started)
        return None
    for i in range(n):
        got = consider([(1, i)], 'support1')
        if got:
            return got
    # One coefficient odd, one even. The two signs cover overall negation.
    for i in range(n):
        for sign in (-1, 1):
            if sign < 0:
                lower = np.nextafter(lo[i] - 2 * hi, NEG)
                upper = np.nextafter(hi[i] - 2 * lo, POS)
            else:
                lower = np.nextafter(lo[i] + 2 * lo, NEG)
                upper = np.nextafter(hi[i] + 2 * hi, POS)
            near = (lower < B) & (upper > -B)
            residue = (rs[i] + 2 * sign * rs) % M == 0
            for j in np.flatnonzero(near | residue):
                got = consider([(1, i), (2 * sign, int(j))], 'support2')
                if got:
                    return got
    print('support 1 and 2 complete', counts, flush=True)
    # Positive low-band triples lie entirely among coordinates < B.
    small = [i for i, N in enumerate(ns) if N < B * D]
    for i, j, k in itertools.combinations(small, 3):
        for terms in ([(1, i), (1, j), (1, k)],
                      [(1, i), (2, j), (2, k)],
                      [(2, i), (1, j), (2, k)],
                      [(2, i), (2, j), (1, k)]):
            # Exact large-size rejection saves integer valuations.
            if sum(c * ns[t] for c, t in terms) >= B * D:
                continue
            got = consider(terms, 'positive3')
            if got:
                return got
    print('positive low band complete', len(small), counts, flush=True)
    # Up to overall sign the mixed triples have these three shapes.
    # Positive triples add two residue-only shapes.
    patterns = [(1, 1, -1), (1, 2, -2), (2, 2, -1),
                (1, 1, 1), (1, 2, 2)]
    for i in range(n):
        for a, b, c in patterns:
            js = indices[i + 1:] if a == b else indices
            if not len(js):
                continue
            base = (a * rs[i] + b * rs[js]) % M
            # For negative c, use multiplication by inverse of abs(c)
            # followed by sign to avoid a large inverse(-1) product.
            inv = pow(abs(c), -1, M)
            target = ((base if c < 0 else (-base) % M) * inv) % M
            at = np.searchsorted(sr, target, side='left')
            valid = at < n
            valid[valid] &= sr[at[valid]] == target[valid]
            for off in np.flatnonzero(valid):
                j = int(js[off])
                h = int(at[off])
                while h < n and sr[h] == target[off]:
                    k = int(order[h])
                    if c < 0 or a != b or k > j:
                        got = consider([(a, i), (b, j), (c, k)], 'high3')
                        if got:
                            return got
                    h += 1
            if c > 0:
                continue
            sl = np.nextafter(a * lo[i] + b * lo[js], NEG)
            sh = np.nextafter(a * hi[i] + b * hi[js], POS)
            left = np.nextafter(np.nextafter(sl - B, NEG) / (-c), NEG)
            right = np.nextafter(np.nextafter(sh + B, POS) / (-c), POS)
            starts = np.searchsorted(hi, left, side='left')
            stops = np.searchsorted(lo, right, side='right')
            singleton = stops == starts + 1
            repeated = singleton & ((starts == js) | (starts == i))
            counts['omitted_repeated_indices'] += int(np.count_nonzero(repeated))
            active = (starts < stops) & ~repeated
            if (a, b, c) == (2, 2, -1):
                unit = singleton & (((starts == plus[js]) & (not goodplus[i])) |
                                    ((starts == minus[js]) & (not goodminus[i])))
                counts['omitted_unit_relations'] += int(np.count_nonzero(active & unit))
                active &= ~unit
            for off in np.flatnonzero(active):
                j = int(js[off])
                ks = indices[int(starts[off]):int(stops[off])]
                ks = ks[(ks != i) & (ks != j)]
                if (a, b, c) == (2, 2, -1):
                    if not goodplus[i]:
                        ks = ks[ks != plus[j]]
                    if not goodminus[i]:
                        ks = ks[ks != minus[j]]
                if not len(ks):
                    continue
                counts['low3_intervals'] += len(ks)
                rem = (base[off] + c * rs[ks]) % M
                power = factors(rem)
                ll = np.nextafter(sl[off] + c * hi[ks], NEG)
                hh = np.nextafter(sh[off] + c * lo[ks], POS)
                possible = ((ll < power) & (hh > -power)) | (rem == 0)
                for k in ks[possible]:
                    k = int(k)
                    got = consider([(a, i), (b, j), (c, k)], 'low3')
                    if got:
                        return got
        if i % 2000 == 0:
            print('triples', i, '/', n, counts,
                  round(time.monotonic() - started, 2), flush=True)
    return dict(exists=False, complete=True, counts=counts, T=T,
                seconds=time.monotonic() - started)


def run(w, T=20):
    started = time.monotonic()
    D, ns, labs = source(w)
    ix, ns, lo, hi = encl(D, ns)
    labs = [labs[i] for i in ix]
    print('source', len(w), sum(w), len(ns), 'intervals certified', flush=True)
    result = dict(K=len(w), A=sum(w), n=len(ns), Dbits=D.bit_length(),
                  min=ns[0] / D, max=ns[-1] / D, g=math.gcd(D, ns[0]))
    result['pairs'] = pairs(D, ns, labs, lo, hi)
    print('pairs', result['pairs'], flush=True)
    result['triples'] = triples(D, ns, labs, lo, hi, T=T)
    result['seconds'] = time.monotonic() - started
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('word')
    p.add_argument('--out', required=True)
    p.add_argument('--T', type=int, default=20)
    a = p.parse_args()
    print('pid', os.getpid(), flush=True)
    w = json.loads(Path(a.word).read_text())
    out = run(w, T=a.T)
    Path(a.out).write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
