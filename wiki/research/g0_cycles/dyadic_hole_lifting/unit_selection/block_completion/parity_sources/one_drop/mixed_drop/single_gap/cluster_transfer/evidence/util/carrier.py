"""Exact SCT carrier tests, original bounded forms, native controls. Finite scope."""
import sys, json, random
from pathlib import Path
from collections import Counter
from itertools import combinations
from math import gcd
import gmpy2 as g
from gmpy2 import mpz
HERE = Path(__file__).resolve().parent
import source as sgr
import cluster as attack_margin

def clusters(src, T, J, den=3000):
    labs = sorted(T)
    K = src['K']
    gaps = [(labs[(i + 1) % len(labs)] - m) % K for i, m in enumerate(labs)]
    band = next((i for i in range(5) if not any((z * den * 8 ** (i + 1) >= J and z * den * 8 ** i < J for z in gaps))))
    internal = [z * den * 8 ** (band + 1) < J for z in gaps]
    if all(internal):
        return ([labs], band)
    start = next((i for i, a in enumerate(internal) if not a))
    out = []
    X = []
    for j in range(1, len(labs) + 1):
        i = (start + j) % len(labs)
        X.append(labs[i])
        if not internal[i]:
            out.append(X)
            X = []
    if not not X:
        raise ArithmeticError('not X')
    return (out, band)

def slope(src, T, X, q=3):
    f, l = (X[0], X[-1])
    K = src['K']
    return sum((T[m] * mpz(q) ** ((m - f) % K) * (mpz(1) << sgr.esum(src, m, l)) for m in X))

def check(src, T, cl, stats, q=3):
    if len(cl) < 2:
        stats['one_cluster'] += 1
        return
    K = src['K']
    gs = [((cl[(i + 1) % len(cl)][0] - X[-1]) % K, sgr.esum(src, X[-1], cl[(i + 1) % len(cl)][0])) for i, X in enumerate(cl)]
    ss = [slope(src, T, X, q) for X in cl]
    stats['zero_cluster_slopes'] += sum((x == 0 for x in ss))
    for i, X in enumerate(cl):
        Y = cl[(i + 1) % len(cl)]
        l, f = (X[-1], Y[0])
        FW = sgr.esum(src, f, l)
        A = sum((c * mpz(q) ** ((m - f) % K) * (mpz(1) << FW - sgr.esum(src, f, m)) for m, c in T.items()))
        other = [z for j, z in enumerate(gs) if j != i]
        for pi, lim, s in ((2, min((e for n, e in other)), ss[i]), (q, min((n for n, e in other)), ss[(i + 1) % len(cl)])):
            stats['connector_prime_tests'] += 1
            if s and sgr.val(s, pi) < lim:
                if not (A and sgr.val(A, pi) == sgr.val(s, pi)):
                    raise ArithmeticError((T, cl, i, pi))
                stats['predicted'] += 1
            else:
                stats['exempt'] += 1

def run(seed):
    word, tau = sgr.mixed_word(seed)
    src = sgr.literal(word)
    K = src['K']
    rng = random.Random(seed + 500)
    base = list(range(6)) + list(range(K - 6, K))
    triples = [t for t in combinations(base, 3) if not (all((m < K // 2 for m in t)) or all((m >= K // 2 for m in t)))]
    for _ in range(100):
        triples.append(tuple(sorted(rng.sample(range(K), 3))))
    for _ in range(50):
        triples.append(tuple(sorted([rng.randrange(1, 8), rng.randrange(K // 4, 3 * K // 4), K - rng.randrange(1, 8)])))
    pq = [(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1]
    stats = Counter()
    weak = []
    mismatch = []
    scales = Counter()
    geometric = Counter()
    for labs in triples:
        tri = sgr.canonical(src, labs)
        forms = [(tri, None)]
        for t in labs:
            for s in src['byh'][src['h'][t]]:
                if s != t:
                    forms.extend(((sgr.bounded(tri, (s, t), p, q), (s, t, p, q)) for p, q in pq))
        for T, tag in forms:
            T = {m: c for m, c in T.items() if c}
            if len(T) < 2:
                continue
            stats['forms'] += 1
            J = max((src['h'][m] for m in T))
            cl, band = clusters(src, T, J)
            scales[f'{band}:{len(cl)}'] += 1
            check(src, T, cl, stats)
            if tag:
                stats['same_height_distance_max'] = max(stats['same_height_distance_max'], abs(tag[0] - tag[1]))
            if set(labs) <= set(base):
                bot = [m for m in T if m < K // 2]
                top = [m for m in T if m >= K // 2]
                if bot and top:
                    Mb, sb, Pb = attack_margin.cluster(src, T, bot)
                    Mt, st, Pt = attack_margin.cluster(src, T, top)
                    if Mb and Mt:
                        A = sgr.sgr(src, T, max(bot), min(top))['A']
                        if A and (sgr.val(A, 2) != sgr.val(Mb, 2) or sgr.val(A, 3) != sgr.val(Mt, 3)):
                            stats['old_mismatches'] += 1
                            r = K - max(top) + min(bot)
                            E = src['E'] - sgr.esum(src, min(bot), max(top))
                            if not (sgr.val(Mb, 2) >= E or sgr.val(Mt, 3) >= r):
                                raise ArithmeticError('sgr.val(Mb, 2) >= E or sgr.val(Mt, 3) >= r')
                            stats['old_mismatches_predicted_exempt'] += 1
                            if len(mismatch) < 6:
                                mismatch.append(dict(labels=sorted(T), triangle=labs, tag=tag, local=[sgr.val(Mb, 2), sgr.val(Mt, 3)], actual=[sgr.val(A, 2), sgr.val(A, 3)], clusters=cl, band=band, wrap_steps=r, wrap_exp=E))
            cl2, band2 = clusters(src, T, J, den=16)
            check(src, T, cl2, geometric)
            if len(cl2) > 1 and any((X[0] > X[-1] for X in cl2)):
                geometric['wrap_cluster_forms'] += 1
                X = next((X for X in cl2 if X[0] > X[-1]))
                post = [m for m in X if m <= X[-1]]
                if not slope(src, T, post):
                    geometric['zero_post_wrap'] += 1
                    if len(weak) < 8:
                        weak.append(dict(labels=sorted(T), triangle=labs, tag=tag, clusters=cl2, coefficients={str(m): str(c) for m, c in T.items()}, J=J))
    return dict(seed=seed, stats=dict(stats), scales=dict(scales), wide_scale_stats=dict(geometric), old_mismatch_examples=mismatch, zero_post_examples=weak)

def controls():
    out = []
    for q, c, xs in [(3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])]:
        w = []
        for i, x in enumerate(xs):
            v = q * x + c
            e = sgr.val(v, 2)
            if not v >> e == xs[(i + 1) % len(xs)]:
                raise ArithmeticError('v >> e == xs[(i + 1) % len(xs)]')
            w.append(e)
        P = [0]
        for e in w:
            P.append(P[-1] + e)
        src = dict(K=len(w), E=sum(w), P=P)
        stats = Counter()
        T = {i: mpz((-1) ** i * (i + 1)) for i in range(len(xs))}
        check(src, T, [[i] for i in range(len(xs))], stats, q)
        out.append(dict(q=q, c=c, cycle=xs, word=w, stats=dict(stats)))
    return out
if __name__ == '__main__':
    ans = {'controls': controls(), 'sources': []}
    for seed in [10, 27, 2473]:
        row = run(seed)
        ans['sources'].append(row)
        print(json.dumps({k: v for k, v in row.items() if not k.endswith('examples')}), flush=True)
        (HERE.parent / 'output/carrier.json').write_text(json.dumps(ans, indent=2))
