"""Exact leastness and conductor counterexamples.

Minimum bounds reduce every claimed cycle exclusion to a finite odd-start
check. Coprime denominator cells are a separate, explicitly named condition.
No bounded discovery search is used as a proof of leastness.
"""

import json
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from .model import profile, compositions, rho, legal_heights, numerator as height_numerator, replay


def need(ok, label):
    if not ok:
        raise ValueError(label)


def words(K, A):
    for cuts in combinations(range(1, A), K - 1):
        b = (0, *cuts, A)
        yield tuple(b[i + 1] - b[i] for i in range(K))

def numerator(w):
    n = E = 0
    for e in w:
        n = 3 * n + 2**E
        E += e
    return n

def period_primitive(w):
    return all(w != w[p:] + w[:p] for p in range(1, len(w)))

def canonical(w):
    return w == min(w[i:] + w[:i] for i in range(len(w)))

def coprime_cycles(f, Kmax, Emax=None, blockmax=None):
    cells, cycles = [], []
    for K in range(1, Kmax + 1):
        lo = (3**K).bit_length()
        hi = ((3 + f)**K).bit_length() - 1
        if Emax is not None:
            hi = min(hi, K + Emax)
        for A in range(lo, hi + 1):
            delta = 2**A - 3**K
            if delta % f:
                continue
            cells.append((K, A))
            for w in words(K, A):
                if blockmax is not None and sum(e > 1 for e in w) > blockmax:
                    continue
                if not canonical(w) or not period_primitive(w):
                    continue
                n = numerator(w)
                if delta // gcd(delta, n) == f:
                    cycles.append(w)
    return cells, cycles

def all_shorter(f, Kmax):
    """Use the minimum phase, avoiding the denominator-equals-f filter."""
    bound = 1
    for K in range(1, Kmax + 1):
        A = (3**K).bit_length()
        b = 1
        while (3 * b + f)**K >= 2**A * b**K:
            b *= 2
        bound = max(bound, b)
    cycles = []
    for start in range(1, bound, 2):
        x, w = start, []
        for _ in range(Kmax):
            z = 3 * x + f
            e = (z & -z).bit_length() - 1
            x = z >> e
            w.append(e)
            if x == start:
                cycles.append(dict(start=start, word=w, gcd=gcd(start, f)))
                break
            if x < start:
                break
    return bound, cycles

def check_baseline(name, w, f):
    K, A = len(w), sum(w)
    t, a = K // 2, A // 2
    D, M = 2**a - 3**t, 2**a + 3**t
    need(K == 2 * t and A == 2 * a and 0 < D and a < 2 * t, 'source totals')
    delta = D * M
    need(delta // gcd(delta, numerator(w)) == f, 'reduced forcing')
    values = []
    for i in range(K):
        n = f * numerator(w[i:] + w[:i])
        need(n % delta == 0, 'integral phase')
        values.append(n // delta)
    for i, x in enumerate(values):
        need(x > 0 and x % 2 and gcd(x, f) == 1, 'positive coprime odd phase')
        need(3 * x + f == 2**w[i] * values[(i + 1) % K], 'literal transition')
    need(len(set(values)) == K, 'least source period')
    need(M % f == 0 and gcd(D, f) == 1, 'forcing location')
    half_count = 0
    for v in words(t, a):
        half_count += 1
        need(f * numerator(v) % D != 0, 'empty full half cell')

    period_cells, shorter = coprime_cycles(f, K - 1)
    need(not shorter, 'forcing-coprime period leastness')
    E, m = A - K, sum(e > 1 for e in w)
    Kr = 1
    while 3**Kr < 2**(Kr + E):
        Kr += 1
    rank_cells, candidates = coprime_cycles(f, Kr - 1, Emax=E)
    lower = [v for v in candidates if (sum(v) - len(v), sum(e > 1 for e in v)) < (E, m)]
    need((not lower) == (name in ('C209', 'C1753')), 'rank verdict')
    bound, all_cycles = all_shorter(f, K - 1)
    nontrivial_shorter = [c for c in all_cycles if c['word'] != [2]]
    need(bool(nontrivial_shorter) == (name == 'C209'), 'unrestricted nontrivial leastness')
    return dict(name=name, word=w, forcing=f, half_count=half_count,
                period_cells=period_cells, rank_cells=rank_cells,
                lower_coprime_rank=lower, minimum_bound=bound,
                all_shorter=all_cycles, all_shorter_nontrivial=nontrivial_shorter)

def check_rounded(f, w):
    p = profile(w)
    t, a, D, M = (p[k] for k in ('t', 'a', 'D', 'M'))
    need(f == M and gcd(f, D) == 1 and a < 2 * t, 'unit-normalization conductor')
    need(all(s.denominator == 1 for s in p['S']), 'ordinary S at every cut')
    need(all(u.denominator == f for u in p['U']), 'exact missing U denominator')
    need(min(p['x']) > 1 and min(map(abs, p['U'])) > 1, 'all-phase size bounds')
    need(len(set(p['H'])) > 1, 'nonconstant height')
    need(all((f * x).denominator == 1 for x in p['x']), 'integral physical source before conversion')
    xs = [int(f * x) for x in p['x']]
    need(len(set(xs)) == len(w), 'least word period')
    for i, x in enumerate(xs):
        need(gcd(x, f) == 1 and x % 2, 'forcing-primitive ordinary phase')
        need(3 * x + f == 2**w[i] * xs[(i + 1) % len(w)], 'exact source step')
        if p['H'][i] == 0:
            need(abs(p['U'][i]) >= 2, 'even-phase integer-size relaxation')
    crossings = []
    for i in range(t):
        if p['U'][i] * p['U'][i + 1] < 0:
            H = p['H'][i]
            upper = (2**H - 2) // 3
            upper -= (upper + 1) % 2
            need(H >= 3 and 1 <= abs(p['U'][i]) <= upper, 'odd-rounded crossing range')
            crossings.append(dict(i=i, H=H, U=str(p['U'][i]), upper=upper))

    half = list(compositions(t, a))
    need(all(f * rho(v) % D for v in half), 'entire half cell empty')
    legal = list(legal_heights(p['alpha'], p['H'][:t]))
    need(all(f * height_numerator(p['c'], q) % D for q in legal), 'independent strip enumeration')

    cells = []
    for K in range(1, 2 * t):
        for A in range((3**K).bit_length(), ((3 + f)**K).bit_length()):
            if (2**A - 3**K) % f == 0:
                cells.append((K, A))
    need(not cells, 'no shorter forcing-primitive cell')
    prime = all(f % d for d in range(2, isqrt(f) + 1))
    broader = None
    if prime:
        bound, short_unit = all_shorter(1, 2 * t - 1)
        need(short_unit == [dict(start=1, word=[2], gcd=1)], 'no nontrivial shorter scaled unit cycle')
        broader = dict(unit_minimum_bound=bound, unit_cycles=short_unit,
                       least_among_nonfixed_ordinary=True)
    return dict(forcing=f, word=w, t=t, a=a, D=D, M=M,
                S=list(map(str, p['S'][:t])), U=list(map(str, p['U'][:t])),
                h=p['h'][:t], alpha=p['alpha'], physical_numerators=xs,
                min_x=str(min(p['x'])), min_absU=str(min(map(abs, p['U']))),
                crossings=crossings, half_count=len(half), legal_count=len(legal),
                prime=prime, shorter_coprime_cells=cells, broader_leastness=broader)

def least_191():
    f = 191
    w = (2, 3, 2, 1, 1, 2, 1, 1, 2, 2, 2, 1,
         1, 2, 3, 1, 2, 2, 1, 2, 2, 5, 1, 4)
    p = profile(w)
    need((p['t'], p['a']) == (12, 23), '191 half totals')
    need(all(u.denominator == 1 for u in p['U']), 'entire unit U ordinary')
    need(all(s.denominator == f for s in p['S']), 'S denominator 191 at every cut')
    need(len(set(p['H'])) > 1, 'changing height')
    need(all((f * x).denominator == 1 for x in p['x']), '191 integral physical source before conversion')
    xs = [int(f * x) for x in p['x']]
    need(xs[0] == min(xs) == 47 and len(set(xs)) == len(w), 'primitive source minimum')
    for i, x in enumerate(xs):
        need(x % 2 and gcd(x, f) == 1, 'ordinary coprime source')
        need(3 * x + f == 2**w[i] * xs[(i + 1) % len(w)], 'source transition')
    bound, shorter = all_shorter(f, len(w) - 1)
    need(shorter == [dict(start=191, word=[2], gcd=191)], 'global non-fixed period leastness')
    # Also exclude the half cell independently by its own much smaller bound.
    B = 1
    while (3 * B + f)**p['t'] >= 2**p['a'] * B**p['t']:
        B *= 2
    returns = []
    for start in range(1, B, 2):
        x, total = start, 0
        for _ in range(p['t']):
            z = 3 * x + f
            e = (z & -z).bit_length() - 1
            total += e
            x = z >> e
        if x == start:
            returns.append((start, total))
            need(total != p['a'], 'no half-cell return')
    return dict(f=f, word=w, physical_values=xs, t=p['t'], a=p['a'], D=p['D'], M=p['M'],
                S=str(p['S'][0]), U=str(p['U'][0]), h=p['h'][:p['t']],
                U_all=list(map(str, p['U'][:p['t']])), min_unit=str(min(p['x'])),
                leastness_bound=bound, shorter=shorter,
                half_minimum_bound=B, half_returns=returns)

def local_83():
    f = 83
    w = (1, 1, 1, 2, 1, 1, 2, 1, 1, 3, 3, 4, 1, 2)
    p = profile(w)
    need(all((f * x).denominator == 1 for x in p['x']), '83 every physical phase ordinary')
    xs = [int(f * x) for x in p['x']]
    need(len(set(xs)) == len(w), '83 primitive physical source')
    for i, x in enumerate(xs):
        need(x > 0 and x % 2 and gcd(x, f) == 1, '83 positive coprime odd phase')
        need(3 * x + f == 2**w[i] * xs[(i + 1) % len(w)], '83 literal source transition')
    need(all(u.denominator == 1 for u in p['U']), '83 unit U ordinary')
    need(p['D'] % f == 0, '83 on D conductor')
    G = p['D'] // f
    crossings = [i for i in range(p['t']) if p['U'][i] * p['U'][i + 1] < 0]
    need(crossings == [6], '83 unique half crossing')
    i = crossings[0]
    P, Q = f * (p['S'][i] + p['U'][i]) / 2, f * (p['S'][i] - p['U'][i]) / 2
    lo, hi = sorted([int(P), int(Q)])
    targets = []
    for q in legal_heights(p['alpha'], p['H'][:p['t']]):
        N = height_numerator(p['c'], q)
        if N % G:
            continue
        path = replay(p, N // G, f)
        need(path is not None and path[-1] == path[0], '83 target replay')
        need(not lo < path[i] < hi, 'all targets outside crossing endpoints')
        targets.append(dict(q=q, path=path, N=N))
    need(len(targets) == 2, '83 complete target count')
    distance = min(min(abs(row['path'][i] - lo), abs(row['path'][i] - hi)) for row in targets)
    need(distance == 330 and distance > f, 'one-forcing-neighborhood repair also fails')
    return dict(f=f, word=w, t=p['t'], a=p['a'], D=p['D'], M=p['M'], G=G,
                crossing=i, endpoints=(lo, hi), targets=targets, nearest_distance=distance)


def check_leastness(checker):
    global need
    need = checker
    controls = [
        ('C59', (1,1,1,2,1,4), 59),
        ('C209', (1,1,1,1,1,1,5,3), 209),
        ('C1753', (1,1,1,1,1,1,1,4,1,3,1,4), 1753),
        ('C2777', (1,1,1,1,1,1,1,3,3,1,2,6), 2777),
    ]
    baseline = [check_baseline(*row) for row in controls]
    need(all(1753 % p for p in range(2, 42)), '1753 is prime')
    E, Kr = 8, 1
    while 3**Kr < 2**(Kr + E):
        Kr += 1
    _, candidates = coprime_cycles(1, Kr - 1, Emax=E)
    need(candidates == [(2,)], 'no scaled unit lower-rank exception')
    rounded = [
        check_rounded(6283, (1,1,1,1,1,1,1,5,1,2,3,2,2,2)),
        check_rounded(14753, (1,1,1,1,1,1,1,1,1,2,4,1,2,2,3,3)),
    ]
    rows = dict(baseline=baseline, rounded=rounded, least_191=least_191(), local_83=local_83())
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / 'leastness_controls.json').write_text(json.dumps(rows, indent=2) + '\n')
    return rows
