from checks import require, load_word
'Deciding low-window tests on PS draws; halt at exact original witnesses.'
from itertools import combinations
import json
import math
from pathlib import Path
import random
import sys
import time
import gmpy2 as g
import forms as p

def low_source(seed, K, E, cut=40):
    c0 = E % 6 or 6
    s = (E - c0) // 6
    mc = (K - 1) // 2 - s
    md = s - mc
    w = load_word(K, E, seed)
    D = (g.mpz(1) << E) - g.mpz(3) ** K
    S = g.mpz(0)
    a = 0
    for aa in w:
        S = 3 * S + (g.mpz(1) << a)
        a += aa
    require(a == E and len(w) == K and (D > 0), 'exact check: a == E and len(w) == K and (D > 0)')
    n = {}
    h = []
    byh = {}
    x = S
    for i, aa in enumerate(w):
        hh = int(x.bit_length() - D.bit_length())
        if x < D << hh if hh >= 0 else x << -hh < D:
            hh -= 1
        h.append(hh)
        if hh < cut:
            n[i] = x
            byh.setdefault(hh, []).append(i)
        t = 3 * x + D
        require(t % (1 << aa) == 0, 'exact check: t % (1 << aa) == 0')
        x = t >> aa
    require(x == S, 'exact check: x == S')
    return dict(seed=seed, K=K, E=E, mc=mc, md=md, c0=c0, w=w, n=n, h=h, byh=byh, D=D, gcd_SD=int(g.gcd(S, D)), cut=cut)

def bounded_search(s, count=200000, cut=30):
    rng = random.Random(9427)
    labs = [i for i in s['n'] if s['h'][i] < cut]
    pq = [(a, b) for a in range(-3, 4) for b in range(1, 4) if a and math.gcd(a, b) == 1]
    counts = dict(count=0, zero=0, strict=0)
    for _ in range(count):
        tri_labs = rng.sample(labs, 3)
        tri = p.canonical(s, tri_labs)
        pairs = [(u, t) for t in tri_labs for u in s['byh'][s['h'][t]] if u != t]
        if not pairs:
            continue
        pair = rng.choice(pairs)
        a, b = rng.choice(pq)
        vec, gg = p.bounded(tri, pair, a, b)
        z = sum((cc * s['n'][i] for i, cc in vec.items()), g.mpz(0))
        counts['count'] += 1
        if not z:
            counts['zero'] += 1
            continue
        if p.strip(z) < s['D']:
            counts['strict'] += 1
            return counts | dict(witness=p.observe(s, vec), triangle=tri_labs, pair=pair, p=a, q=b, gcd=gg)
    return counts

def gap_search(s, cut=25):
    labs = [i for i in s['n'] if s['h'][i] < cut]
    buckets = {}
    count = zero = 0
    for tri_labs in combinations(labs, 3):
        tri = p.canonical(s, tri_labs)
        z = sum((cc * s['n'][i] for i, cc in tri.items()), g.mpz(0))
        count += 1
        if not z:
            zero += 1
            continue
        norm = p.strip(z)
        bucket = norm // s['D']
        for candidate in (bucket - 1, bucket, bucket + 1):
            if candidate in buckets:
                old, old_labs = buckets[candidate]
                if old != norm and abs(old - norm) < 2 * s['D']:
                    return dict(count=count, zero=zero, found=True, labels=len(labs), first=old_labs, second=tri_labs, norm_gap=str(g.mpq(abs(old - norm), s['D'])), gap_float=float(g.mpq(abs(old - norm), s['D'])), first_value=p.observe(s, p.canonical(s, old_labs)), second_value=p.observe(s, tri))
        buckets[bucket] = (norm, tri_labs)
    return dict(count=count, zero=zero, found=False, labels=len(labs), stored=len(buckets))
