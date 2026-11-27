"""Exact source-conditioned formal lifts. All cuts are actual odd phases.

Enumerate cyclic partitions with at most four types and parity block length
at most L. A formal lift is an affine line q=d/C -> 2**delta. Relative
delta range at most 2R exhausts the original [-R,R] class modulo common
height shift. No random arithmetic or floating point enters any result.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path
import argparse
import json
import sys
import time


def ck(p, why):
    if not p:
        raise ArithmeticError(why)


def cd(w, m=3):
    c = 0
    a = 0
    for e in w:
        c = m*c + 2**a
        a += e
    return c, 2**a-m**len(w)


def canon(w):
    return min(w[i:]+w[:i] for i in range(len(w)))


def phases(w, m=3, b=1):
    c, d = cd(w, m)
    x0 = F(b*c, d)
    x = x0
    ans = []
    for e in w:
        ans.append(x)
        x = (m*x+b)/2**e
        ck(x.numerator % 2 != 0 and x.denominator % 2 != 0, 'odd rational phase')
    ck(x == x0, 'literal seam')
    return ans


def pow2exp(x):
    n, d = x.numerator, x.denominator
    if n <= 0 or n & (n-1) or d & (d-1):
        return None
    return n.bit_length()-d.bit_length()


@lru_cache(None)
def lines(qs, R):
    # Normalize first type to delta=0. Other shifts may be negative.
    j = next((j for j in range(1, len(qs)) if qs[j] != qs[0]), None)
    if j is None:
        return ()
    out = []
    for dd in range(-2*R, 2*R+1):
        if not dd:
            continue
        mu = (F(2)**dd-1)/(qs[j]-qs[0])
        al = 1-mu*qs[0]
        ds = tuple(pow2exp(al+mu*q) for q in qs)
        if None in ds or max(ds)-min(ds) > 2*R:
            continue
        out.append((ds, al, mu))
    return tuple(out)


def search(w, m=3, b=1, L=10, R=6, maxtypes=4, cap=0):
    w = tuple(w)
    K = len(w)
    outs = {}
    c0, D = cd(w, m)
    source_max = max(abs(x) for x in phases(w, m, b))
    n_partitions = 0
    truncated = False
    seen_splits = set()
    seen_types = set()
    for off in range(K):
        wr = w[off:]+w[:off]
        c, _ = cd(wr, m)
        xs = phases(wr, m, b)

        def visit(pos, seq, typs, cuts):
            nonlocal n_partitions, truncated
            if cap and n_partitions >= cap:
                truncated = True
                return
            if pos == K:
                cutset = tuple(sorted((off+j) % K for j in cuts))
                if cutset in seen_splits:
                    return
                seen_splits.add(cutset)
                n_partitions += 1
                if len(typs) < 2:
                    return
                ts = tuple(sorted(typs))
                seen_types.add(ts)
                cs, ds = zip(*(cd(t, m) for t in ts))
                qs = tuple(F(d, c) for d, c in zip(ds, cs))
                for deltas, al, mu in lines(qs, R):
                    delta = dict(zip(ts, deltas))
                    h = [delta[t] for t in seq for _ in t]
                    v = tuple(wr[i]+h[(i+1) % K]-h[i] for i in range(K))
                    if min(v) < 1 or canon(v) == canon(w):
                        continue
                    cv, _ = cd(v, m)
                    ck(F(2)**h[0]*cv == al*c+mu*D, 'formal return identity')
                    ys = phases(v, m, b)
                    for j, t in zip(cuts, seq):
                        ck(ys[j] == (al*xs[j]+b*mu)/F(2)**delta[t], 'actual boundary affine map')
                    Q = ys[0].denominator
                    mx = max(abs(y) for y in ys)
                    z = dict(word=v, offset=off, blocks=ts, seq=seq, delta=deltas,
                             alpha=str(al), mu=str(mu), first_delta=h[0],
                             source_C=c, target_C=cv, D=D,
                             denominator=lcm(al.denominator, mu.denominator),
                             Q=Q, maximum=str(mx), lower=mx < source_max,
                             integral=Q == 1, gcdDC=gcd(D, cv),
                             source_phases=[str(x) for x in xs], target_phases=[str(y) for y in ys])
                    key = canon(v)
                    old = outs.get(key)
                    if old is None or z['denominator'] < old['denominator']:
                        outs[key] = z
                return
            total = 0
            for end in range(pos+1, K+1):
                total += wr[end-1]
                if total > L:
                    break
                t = wr[pos:end]
                new = t not in typs
                if new and len(typs) == maxtypes:
                    continue
                visit(end, seq+(t,), typs | {t}, cuts+(pos,))

        visit(0, (), frozenset(), ())
    return dict(word=w, m=m, b=b, D=D, C=c0, source_Q=phases(w,m,b)[0].denominator,
                source_max=str(source_max), partitions=n_partitions, type_sets=len(seen_types),
                cap=cap, truncated=truncated, L=L, R=R, maxtypes=maxtypes,
                outputs=list(outs.values()))


NAMED = {
    'retained': ((1,)*12+(2,3,7), 3, 1),
    'offset59': ((1,2,1,2,1,3),3,59),
    'minus5': ((1,2),3,-1),
    'minus17': ((1,1,1,2,1,1,4),3,-1),
    'negative5': ((1,2),3,1),
    'negative17': ((1,1,1,2,1,1,4),3,1),
    'five13': ((1,1,5),5,1),
    'five17': ((1,3,3),5,1),
    'c281': ((5,1,2,3),3,281),
    'c233': ((1,2,1,2,1,2,2,2),3,233),
}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--names', default=','.join(NAMED))
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--R', type=int, default=6)
    ap.add_argument('--types', type=int, default=4)
    ap.add_argument('--cap', type=int, default=0)
    ap.add_argument('--output', required=True)
    ar = ap.parse_args()
    out = {}
    for name in ar.names.split(','):
        t0 = time.monotonic()
        out[name] = r = search(*NAMED[name], L=ar.L, R=ar.R, maxtypes=ar.types, cap=ar.cap)
        print(name, 'partitions', r['partitions'], 'types', r['type_sets'],
              'targets', len(r['outputs']), 'integral', sum(s['integral'] for s in r['outputs']),
              'lower', sum(s['lower'] for s in r['outputs']),
              'seconds', round(time.monotonic()-t0, 2), flush=True)
        Path(ar.output).write_text(json.dumps(out, indent=2))
