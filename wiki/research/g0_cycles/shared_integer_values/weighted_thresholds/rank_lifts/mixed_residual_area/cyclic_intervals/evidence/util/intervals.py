"""Cyclic rank-prefix transforms, retaining the same full unit residual."""
from .checks import need
from fractions import Fraction as F
import itertools
import json
import random
from pathlib import Path
from .joint import LEDGER, exact_source, rho, quot, cumulative, branch, gram
from .cuts import cut_bounds, height_bound, toy

def transform(a, r):
    return cumulative(a[r:] + a[:r])

def inverse(v, r):
    diff = [v[0]] + [v[j] - v[j - 1] for j in range(1, len(v))]
    return diff[-r:] + diff[:-r] if r else diff

def coordinates(a, s):
    return quot(a, s) + list(itertools.chain.from_iterable((quot(transform(a, r), s) for r in range(len(a)))))

def block(src, d, p):
    a = src['a']
    s = p * d
    B = lambda v: LEDGER.ROWS.apply_A(src['word'], LEDGER.prefix(v, src['order']), src['m'])
    out = B(quot(a, s))
    for r in range(len(a)):
        tr = transform(a, r)
        q = quot(tr, s)
        need(inverse(tr, r) == a, 'inverse(tr, r) == a')
        vec = B(inverse(q, r))
        sub = B(inverse([F(rho(x, s)) for x in tr], r))
        need(vec == [F(u - v, s) for u, v in zip(src['u'], sub)], "vec == [F(u - v, s) for u, v in zip(src['u'], sub)]")
        need(all((x.denominator == 1 for x in vec)), 'all((x.denominator == 1 for x in vec))')
        out += vec
    return out

def n0(a, d):
    S = sum(a)
    t = S - 3 * d
    K = len(a)
    need(all((x.denominator == 1 for x in a)), 'all((x.denominator == 1 for x in a))')
    need(0 <= t < d and all((x < 2 * d for x in a)), '0 <= t < d and all((x < 2 * d for x in a))')
    need(all((x <= t or x > d + t for x in a)), 'all((x <= t or x > d + t for x in a))')
    big = [j for j, x in enumerate(a) if x > t]
    need(len(big) == 2, 'len(big) == 2')
    i, j = big
    run1 = sum(a[i + 1:j])
    run2 = S - a[i] - a[j] - run1
    need(run1 <= t and run2 <= t, 'run1 <= t and run2 <= t')
    if cut_bounds(a):
        need(2 * t <= j - 4, '2 * t <= j - 4')
        if i:
            need(2 * d <= K - 5, '2 * d <= K - 5')
        elif height_bound(a):
            need(12 * d <= 93 * K - 339, '12 * d <= 93 * K - 339')
    return dict(t=int(t), large=big)

def state(src, d):
    a = src['a']
    v = coordinates(a, 2 * d)
    w = coordinates(a, 3 * d)
    kind, lam = branch(v, w)
    G2 = block(src, d, 2)
    G3 = block(src, d, 3)
    need((gram(G2, G3) == 0) == (kind != 'strict'), "(gram(G2, G3) == 0) == (kind != 'strict')")
    central = all((x == F(3, 2) * y for x, y in zip(v, w)))
    need(central == (sum((rho(x, 6 * d) for x in a)) < 2 * d), 'central == (sum((rho(x, 6 * d) for x in a)) < 2 * d)')
    if all((x.denominator == 1 and x >= 0 for x in a)):
        need((not any(w)) == (sum(a) < 3 * d), '(not any(w)) == (sum(a) < 3 * d)')
    return dict(d=d, kind=kind, area=int(gram(G2, G3)))

def abstract():
    count = 0
    noncentral = 0
    n0_count = 0
    passing = 0
    for K in range(2, 5):
        for aa in itertools.product(range(9), repeat=K):
            a = list(map(F, aa))
            for d in (1, 2, 4):
                count += 1
                v = coordinates(a, 2 * d)
                w = coordinates(a, 3 * d)
                kind, lam = branch(v, w)
                need(all((x == F(3, 2) * y for x, y in zip(v, w))) == (sum((rho(x, 6 * d) for x in a)) < 2 * d), 'all((x == F(3, 2) * y for x, y in zip(v, w))) == (sum((rho(x, 6 * d) for x in a)) < 2 * d)')
                if kind != 'noncentral':
                    continue
                noncentral += 1
                if all((x < 2 * d for x in a)):
                    need(lam == 1, 'lam == 1')
                    n0(a, d)
                    n0_count += 1
                if cut_bounds(a) and height_bound(a):
                    need(d < 8 * K, 'd < 8 * K')
                    passing += 1
    rng = random.Random(2609)
    random_count = 0
    random_n0 = 0
    random_pass = 0
    for _ in range(10000):
        K = rng.randrange(5, 33)
        d = rng.randrange(2, 33)
        t = rng.randrange(d)
        a = [0] * K
        i, j = sorted(rng.sample(range(K), 2))
        a[i] = rng.randrange(d, 2 * d)
        a[j] = rng.randrange(d, 2 * d)
        rem = 3 * d + t - a[i] - a[j]
        if rem < 0:
            continue
        for _ in range(rem):
            a[rng.randrange(K)] += 1
        a = list(map(F, a))
        random_count += 1
        if max(a) >= 2 * d:
            continue
        kind, lam = branch(coordinates(a, 2 * d), coordinates(a, 3 * d))
        if kind == 'noncentral':
            n0(a, d)
            random_n0 += 1
            if cut_bounds(a) and height_bound(a):
                need(d < 8 * K, 'd < 8 * K')
                random_pass += 1
    return dict(states=count, noncentral=noncentral, n0=n0_count, cut_height_pass=passing, random_states=random_count, random_n0=random_n0, random_cut_height_pass=random_pass)

def main():
    controls = []
    for src in LEDGER.main():
        d = 1
        first = None
        examined = 0
        while d <= max(F(1), 2 * sum(src['a'])):
            if src['q'] != 1 and (not all((x >= rho(x, 6 * d) for x in src['a']))):
                break
            st = state(src, d)
            examined += 1
            if st['kind'] != 'strict':
                first = st
                break
            d *= 2
        controls.append(dict(name=src['name'], first=first, examined=examined))
    repaired = []
    for m in (3, 5, 7, 9, 11, 21):
        rec = toy(2 ** m)
        a = list(map(F, rec['a']))
        d = rec['d']
        need(branch(coordinates(a, 2 * d), coordinates(a, 3 * d))[0] == 'strict', "branch(coordinates(a, 2 * d), coordinates(a, 3 * d))[0] == 'strict'")
        bad = next(((r, j, x) for r in range(len(a)) for j, x in enumerate(transform(a, r)) if 2 * d <= x < 3 * d))
        repaired.append(dict(d=d, interval_start=bad[0], interval_length=bad[1] + 1, interval_sum=int(bad[2])))
    src = exact_source('new_central_control', [1, 1, 1, 4, 2], 3, 362881)
    central = state(src, 252)
    need(central['kind'] == 'central', "central['kind'] == 'central'")
    out = dict(abstract=abstract(), controls=controls, repaired_toys=repaired, central_control=central)
    return out
