"""Fixed-recipe whole-response profiles and exact sparse-coin first tests.

Only ignored output files are written.  No finite scan supplies a uniform theorem.
"""
import json
import math
import random
from functools import cache
from itertools import combinations, product

import gmpy2 as g
from gmpy2 import mpq, mpz

from window_probe import ASSETS, OUTPUT, build, triangle, need, val, strip, lg, unit


class Source:
    def __init__(self, K=15601, seed=1, keep_labels=None):
        self.K, self.seed = K, seed
        self.w = json.loads((ASSETS / f"word_{K}_{seed}.json").read_text())
        self.E = sum(self.w)
        self.A = [0]
        for a in self.w:
            self.A.append(self.A[-1] + a)
        ell = 1 if K % 2 else 2
        rr = (self.E % 6 or 6) if ell == 1 else 2 + (self.E - 2) % 6
        self.mc = (K - ell) // 2 - (self.E - rr) // 6
        self.md = (self.E - rr) // 6 - self.mc
        if keep_labels is None:
            self.D, self.n, self.h = build(self.w)
        else:
            # Large retained periods need only a few states, never a K-by-E-bit table.
            keep = set(keep_labels) | {4*self.mc}
            self.D = (mpz(1) << self.E)-mpz(3)**K
            z, a = mpz(0), 0
            for aa in self.w:
                z = 3*z+(mpz(1) << a)
                a += aa
            initial = z
            self.n, self.h = {}, {}
            for t, aa in enumerate(self.w):
                if t in keep:
                    self.n[t] = z
                    hh = int(z.bit_length()-self.D.bit_length())
                    if (z < self.D << hh) if hh >= 0 else (z << -hh < self.D):
                        hh -= 1
                    self.h[t] = hh
                num = 3*z+self.D
                need(num % (1 << aa) == 0, 'integral literal sparse-state numerator')
                z = num >> aa
            need(z == initial, 'full sparse-state closure')
        self.blocks = [(4*j, 4*j+4, 'c') for j in range(self.mc)]
        self.blocks += [(4*self.mc+2*j, 4*self.mc+2*j+2, 'd') for j in range(self.md)]
        self.blocks.append((K-ell, K, 'z'))
        self.at = {t: j for j, (a, b, _) in enumerate(self.blocks) for t in range(a, b)}
        self.rho = self.P(K)

    @cache
    def P(self, t):
        return unit(-self.A[t], t)

    def form(self, labels):
        v, tri = triangle(self.n, self.h, labels)
        z = sum((c*self.n[t] for t, c in v), mpz(0))
        return strip(z), v, z, tri

    def profile(self, first, second, extra_fixed=()):
        rows = [first, second]
        need(all(row[2] for row in rows), 'nonzero forms')
        branches = [(val(row[2], 2), val(row[2], 3)) for row in rows]
        us = [(1 if row[2] > 0 else -1)*unit(-s, -t)
              for row, (s, t) in zip(rows, branches)]
        wt = {}
        for sg, u, row in zip((1, -1), us, rows):
            for t, c in row[1]:
                wt[t] = wt.get(t, mpq(0)) + sg*u*c
        wt = {t: c for t, c in wt.items() if c}
        R = sum((c*self.P(t) for t, c in wt.items()), mpq(0))
        Z = mpq(first[0]-second[0], self.D)
        need(sum((c*mpq(self.n[t], self.D) for t, c in wt.items()), mpq(0)) == Z,
             'fixed branch expression equals actual gap')
        # All original label blocks stay fixed, even if a combined coefficient cancels.
        labs = sorted({t for row in rows for t, c in row[1]})
        fixed = {self.at[t] for t in labs} | {len(self.blocks)-1} | set(extra_fixed)
        intervals = []
        j = 0
        while j < len(self.blocks):
            if j in fixed:
                j += 1
                continue
            a, kind = j, self.blocks[j][2]
            while j < len(self.blocks) and j not in fixed and self.blocks[j][2] == kind:
                j += 1
            intervals.append((a, j, kind))
        out, candidates = [], []
        for a, b, kind in intervals:
            end = self.blocks[a][1]
            tail = sum((c*self.P(t) for t, c in wt.items() if t >= end), mpq(0))
            kernel = (tail + self.rho*R/(1-self.rho))/self.P(end)
            ratio = mpq(81, 64) if kind == 'c' else mpq(9, 64)
            flip = mpq(3, 8) if kind == 'c' else mpq(3, 16)
            amp = abs(kernel)*flip
            count = b-a
            top = amp if kind == 'c' else amp/ratio**(count-1)
            grow = ratio if kind == 'c' else 1/ratio
            if not top or top < 8:
                nbig = 0
            else:
                nbig = min(count, max(1, 1+int(math.floor((lg(top)-3)/lg(grow)))))
                while nbig and top/grow**(nbig-1) < 8:
                    nbig -= 1
                while nbig < count and top/grow**nbig >= 8:
                    nbig += 1
            if kind == 'c':
                selected = list(range(a, a+nbig, 10))
            else:
                selected = list(range(b-nbig, b))
            candidates.append((len(selected), selected, kernel, a, ratio, flip))
            out.append(dict(blocks=[a, b], kind=kind, large_blocks=nbig,
                            coins=len(selected), largest_log2=lg(top)))
        chosen = max(candidates, key=lambda x: x[0]) if candidates else (0, [], None, None, None, None)
        hs = [self.h[t] for t in labs]
        summary = dict(first=first[1], second=second[1], branches=branches,
                       H=min(hs), W=max(hs)-min(hs), log_gap=lg(Z),
                       close=bool(0 < abs(Z) < 2), alias_norm=bool(not Z),
                       response_coins=chosen[0], large_blocks=sum(x['large_blocks'] for x in out),
                       intervals=out, max_combined_log2=max((lg(c) for c in wt.values()), default=None))
        return summary, chosen, wt, Z


def coin_test(src, a, b):
    report, chosen, wt, Z = src.profile(a, b)
    m, indices, kernel, first, ratio, flip = chosen
    need(m >= 8, 'test has eight independent response coins')
    # Take a separated subfamily, retain eight smallest selected amplitudes.
    indices = sorted(indices, key=lambda j: abs(kernel/ratio**(j-first)))[:8]
    entries = []
    for j in indices:
        lo, hi, kind = src.blocks[j]
        if kind == 'c':
            w0, w1 = [1, 1, 1, 3], [1, 1, 3, 1]  # constants 65, 89
        else:
            w0, w1 = [4, 2], [2, 4]  # constants 19, 7
        entries.append((j, lo, hi, w0, w1))
    base = list(src.w)
    for j, lo, hi, w0, w1 in entries:
        base[lo:hi] = w0
    DD, nn, hh = build(base)
    base_Z = sum((c*mpq(nn[t], DD) for t, c in wt.items()), mpq(0))
    deltas = []
    # Entire literal closure is rebuilt for each individual flip.
    for j, lo, hi, w0, w1 in entries:
        word = list(base)
        word[lo:hi] = w1
        D1, n1, h1 = build(word)
        actual = sum((c*mpq(n1[t], D1) for t, c in wt.items()), mpq(0))
        def offset(word):
            c, e = mpz(0), 0
            for aa in word:
                c = 3*c+(mpz(1) << e)
                e += aa
            return mpq(c, mpz(1) << e)
        delta = (offset(w1)-offset(w0))*kernel/ratio**(j-first)
        need(actual-base_Z == delta, 'full cyclic response with endpoint blocks fixed')
        need(abs(delta) >= 8, 'selected coin has large actual amplitude')
        deltas.append(delta)
    values = sorted(base_Z+sum((d for d, bit in zip(deltas, bits) if bit), mpq(0))
                    for bits in product((0, 1), repeat=len(deltas)))
    minimum = min(y-x for x, y in zip(values, values[1:]))
    need(minimum > 4, 'every interval of length four meets at most one coin sum')
    # One multi-flip replay guards against hidden cross terms from closure.
    word = list(base)
    for j, lo, hi, w0, w1 in entries:
        word[lo:hi] = w1
    D1, n1, h1 = build(word)
    actual = sum((c*mpq(n1[t], D1) for t, c in wt.items()), mpq(0))
    need(actual == base_Z+sum(deltas, mpq(0)), 'all eight flips remain affine')
    return dict(profile=report, selected_blocks=indices, configurations=len(values),
                min_spacing_log2=lg(minimum), full_closure_replays=10)


def main():
    src = Source()
    summaries = []
    # Retained nonshared top deletion; then nearest pairs from prior complete windows.
    fixed = [((22, 40, 43), (6, 34, 50))]
    for aa, bb in fixed:
        summaries.append(src.profile(src.form(aa), src.form(bb))[0])
    for item in json.loads((OUTPUT/'window_probe_15601_1_6.json').read_text()):
        for pair in item['nearest']:
            def row(vec):
                labs = [t for t, c in vec]
                if len(labs) == 2:
                    vv = tuple((t, c) for t, c in vec)
                    z = sum((c*src.n[t] for t, c in vv), mpz(0))
                    return strip(z), vv, z, None
                return src.form(labs)
            summaries.append(src.profile(row(pair['first']), row(pair['second']))[0])
    families = []
    for H, span in [(17, 20), (17, 60), (120, 60), (600, 60), (120, 300)]:
        # All pairs from two short lower bands, with a shared high vertex.
        low = [t for t in range(src.K) if H <= src.h[t] <= H+4]
        mid = [t for t in range(src.K) if H+8 <= src.h[t] <= H+12]
        high = next(t for t in range(src.K) if src.h[t] == H+span)
        forms = {}
        for aa, bb in product(low, mid):
            rr = src.form((aa, bb, high))
            if rr[2]:
                forms[rr[1]] = rr
        rows = sorted(forms.values(), key=lambda r: r[0])
        pairs = sorted(((b[0]-a[0], a, b) for a, b in zip(rows, rows[1:]) if a[0] != b[0]),
                       key=lambda r: r[0])[:8]
        profiles = [src.profile(a, b)[0] for gap, a, b in pairs]
        families.append(dict(H=H, span=span, forms=len(rows), nearest=profiles))
        print(json.dumps(dict(H=H, span=span, forms=len(rows),
                              closest_log2=profiles[0]['log_gap'],
                              coin_counts=[r['response_coins'] for r in profiles])), flush=True)
    a, b = src.form((200, 400, 900)), src.form((300, 600, 1200))
    coins = coin_test(src, a, b)
    out = dict(retained_profiles=summaries, wide_families=families, exact_coins=coins)
    (OUTPUT/'response.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(dict(retained=len(summaries), exact_coin_configurations=coins['configurations'],
                          minimum_spacing_log2=coins['min_spacing_log2'])), flush=True)


if __name__ == '__main__':
    main()
