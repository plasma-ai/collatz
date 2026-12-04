"""Exact replay of prescribed windows, nonzero filters and cost barriers.

Discovery solvers are not run. FLINT is used only for exact Hermite forms;
all source equations, valuations and retained filters are recomputed.
"""
from fractions import Fraction as F
from functools import lru_cache
import json
import math
from pathlib import Path

from flint import fmpz_mat
from util.core import levels, numerators, radix, require, root

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
DATA = json.loads((ASSETS / 'endpoint_filters.json').read_text())


def band_word(r, A, J):
    k = [int(j*A % r in J) for j in range(r)]
    return [(j+1)*A//r-j*A//r+k[j]-k[(j+1) % r] for j in range(r)]


def native_word(name):
    spec = DATA['profiles'][name]
    if 'word' in spec:
        return tuple(spec['word'])
    w = json.loads((ASSETS / (spec['asset']+'.json')).read_text())['word']
    i = spec['rotation']
    _, C = numerators(w)
    require(i == C.index(min(C)), 'literal minimum rotation')
    return tuple(w[i:]+w[:i])


def coefficient_rows(w, scale=None):
    r, A = len(w), sum(w)
    ks = levels(w)
    K = max(ks)
    s = 2**(K+1) if scale is None else scale
    P = [F(2)**(-k) for k in ks]
    rows = []
    for j in range(r):
        q = j*A % r
        row = [s*P[(q-p) % r]*(F(1, 2) if q < p else 1) for p in range(r)]
        require(all(x.denominator == 1 for x in row), 'exact dyadic clearing')
        rows.append([int(x) for x in row])
    return ks, s, rows


@lru_cache(maxsize=16)
def model(name, L):
    w = native_word(name)
    r, A = len(w), sum(w)
    require(0 <= L < r, 'proper padded window')
    ks, scale, rows = coefficient_rows(w)
    D, C = numerators(w)
    require(D > 1 and min(C) > 0, 'positive rational original-unit profile')
    require(len({math.gcd(D, c) for c in C}) == 1, 'cyclic conductor gcd')
    weights = [3**(r-1-j)*2**(j*A//r-L*A//r) for j in range(L, r)]
    G = [sum(rows[j][p]*weights[j-L] for j in range(L, r)) for p in range(r)]
    Y = root(r, A, D)
    evP = sum(pow(2, -k, D)*pow(Y, q, D) for q, k in enumerate(ks)) % D
    require(pow(3, r-1, D)*evP % D == C[0] % D, 'original unit numerator')
    unit = pow(3, r-1, D)*pow(2, -(L*A//r), D) % D
    for p in range(r):
        omitted = sum(rows[j][p]*pow(3, r-1-j, D)*pow(2, j*A//r-L*A//r, D) for j in range(L))
        require((G[p]+omitted-scale*evP*pow(Y, p, D)*unit) % D == 0, 'complete column congruence')
    return {'word': w, 'r': r, 'A': A, 'L': L, 'levels': ks, 'scale': scale,
            'rows': rows, 'G': G, 'D': D, 'C': C}


def valuation(x, p):
    require(x != 0, 'nonzero valuation input')
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def rank_mod(rows, p=3):
    a = [[x % p for x in row] for row in rows]
    k = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(k, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        inv = pow(a[k][col], -1, p)
        a[k] = [(v*inv) % p for v in a[k]]
        for i in range(k+1, len(a)):
            c = a[i][col]
            if c:
                a[i] = [(x-c*y) % p for x, y in zip(a[i], a[k])]
        k += 1
        if k == len(a):
            break
    return k


def triangular(w, scale=None):
    ks, s, rows = coefficient_rows(w, scale)
    r, A, K = len(w), sum(w), max(ks)
    d = max(q for q in range(r) if ks[q] == K)
    spatial = [None]*r
    for j, row in enumerate(rows):
        spatial[j*A % r] = row
    for i, q in enumerate(list(range(d, r))+list(range(d))):
        g = math.gcd(*spatial[q])
        require(g == s//2**(K+1)*(1 if q < d else 2), 'row gcd formula')
        row = [x//g for x in spatial[q]]
        require(row[i] % 2 and all(x % 2 == 0 for x in row[:i]), 'triangular normalized matrix modulo two')
    return rows


def diagonal_image(rows):
    n, k = len(rows[0]), len(rows)
    normalized = [[x//math.gcd(*row) for x in row] for row in rows]
    H = fmpz_mat(normalized).transpose().hnf()
    require(all(int(H[i, j]) == int(i == j) for i in range(n) for j in range(k)), 'exact independent row-divisibility image')


def exact_images(quick):
    count = 0
    for r in range(3, 12 if quick else 16):
        for A in range(r+1, (7*r-1)//4+1):
            if math.gcd(r, A) != 1 or 2**A <= 3**r:
                continue
            t, k = A-r, 2*r-A
            for mask in range(1 << (t-1)):
                J = {q for q in range(1, t) if mask >> (q-1) & 1}
                w = band_word(r, A, J)
                rows = triangular(w, 4)
                diagonal_image([rows[-1]]+rows[:k-1])
                W = rows[:k-1]+[[1]*r]
                require(rank_mod(W+[rows[-1]]) == rank_mod(W)+1, 'finite balanced endpoint rank increment')
                count += 1
    require(count == (294 if quick else 1958), 'complete declared image census')
    for name in ('r17', 'dense306', 'wide_word', 'prime_word'):
        lengths = (40, 90) if name == 'dense306' else (DATA['profiles'][name]['L'],)
        for L in lengths:
            m = model(name, L)
            triangular(m['word'])
            diagonal_image(m['rows'][:L]+[m['rows'][-1]])
    w = (1, 1, 3)
    _, _, E = coefficient_rows(w)
    require(rank_mod(E) == 1, 'global mod-three invertibility counterexample')
    D, C = numerators(w)
    require((D, C) == (5, [19, 31, 49]), 'complete zero-divisor rational source')
    print('  exact band images:', count, flush=True)


def filters():
    require(len(DATA['profiles']) == 7 and len(DATA['filters']) == 42, 'complete filter input coverage')
    for rec in DATA['filters']:
        m = model(rec['profile'], rec['L'])
        Q, r, L = rec['Q'], m['r'], m['L']
        require(len(Q) == r and all(type(x) is int for x in Q), 'one complete integer filter')
        H = [sum(a*b for a, b in zip(row, Q)) for row in m['rows']]
        require(all(x == 0 for x in H[:L]), 'exact window cancellation')
        require(sum(map(abs, Q)) == rec['norm'], 'retained coefficient norm')
        require((sum(Q) == 0) == rec['balanced'], 'balanced filter classification')
        require(all(abs(x) <= 1 for x in Q) == rec['restricted_signed'], 'restricted signed classification')
        N = sum(a*b for a, b in zip(m['G'], Q))
        require(N != 0 and radix(N)[-1] < m['D'], 'nonzero strict original-conductor certificate')
        if 'endpoint' in rec:
            require(H[-1] == rec['endpoint'] and N % 3 != 0, 'prescribed unit endpoint')
        if 'suffix_zeros' in rec:
            d = rec['suffix_zeros']
            require(all(x == 0 for x in H[r-d:]), 'nested cancelled suffix')
            require(H[r-d-1] % 3 != 0 and valuation(abs(N), 3) == d, 'nested exact valuation')
        if rec['kind'] == 'prescribed_endpoint':
            require(abs(N) < m['D'], 'prescribed filter strict size before radix reduction')
        if rec['profile'] in ('wide_word', 'prime_word'):
            require(math.gcd(m['D'], m['C'][0]) == (1 if rec['profile'] == 'wide_word' else 929), 'mandatory original gcd')
    print('  replayed exact nonzero filters:', len(DATA['filters']), flush=True)


def valuation_and_fibers(quick):
    expected = {'r17': (9, 8), 'dense306': (27, 19), 'wide_word': (31, 14),
                'prime_word': (24, 11), 'rand128': (22, 15), 'rand256': (30, 22), 'rand512': (31, 22)}
    for name, pair in expected.items():
        m = model(name, DATA['profiles'][name]['L'])
        G, r = m['G'], m['r']
        counts = tuple(len({valuation(abs(G[a]-G[b]), p) for a in range(r) for b in range(a+1, r) if G[a] != G[b]}) for p in (2, 3))
        require(counts == pair, 'exact dyadic pair-valuation counts')
        if name in ('wide_word', 'prime_word'):
            clipped = sum(m['levels'][(q-p) % r]+int(q < p) > 2 for q in range(r) for p in range(r))
            require(clipped == (85759 if name == 'wide_word' else 90172), 'entries lost by the invalid fixed-four truncation')
    for name, pairs in DATA['mixed_prime_pairs'].items():
        m = model(name, DATA['profiles'][name]['L'])
        require(len({x for pair in pairs for x in pair}) == 2*len(pairs), 'disjoint mixed-prime rungs')
        minima = [math.inf, math.inf]
        sums = {0}
        for i, (a, b) in enumerate(pairs):
            delta = m['G'][a]-m['G'][b]
            v = [valuation(abs(delta), p) for p in (2, 3)]
            require(any(x < y for x, y in zip(v, minima)), 'new strict minimum at one native prime')
            minima = [min(x, y) for x, y in zip(v, minima)]
            if i < (12 if quick else 18):
                sums |= {s+delta for s in sums}
                require(len(sums) == 2**(i+1), 'mixed-prime compression subset injection')
    m = model('r17', 8)
    joint, windows, comp = set(), set(), set()
    W = [0]*8
    N = cardinality = previous = 0
    limit = 1 << (13 if quick else 17)
    for b in range(limit):
        mask = b ^ (b >> 1)
        if b:
            bit = (mask ^ previous).bit_length()-1
            sign = 1 if mask >> bit & 1 else -1
            W = [x+sign*row[bit] for x, row in zip(W, m['rows'])]
            N += sign*m['G'][bit]
            cardinality += sign
        key = (tuple(W), cardinality, N)
        require(key not in joint, 'no zero restricted collision in the declared cube')
        joint.add(key)
        windows.add(tuple(W)); comp.add(N)
        previous = mask
    if not quick:
        require((len(joint), len(windows), len(comp)) == (131072, 124504, 118914), 'complete joint and marginal cube counts')
        for name in ('dense306', 'wide_word', 'prime_word'):
            m = model(name, 40)
            sums, images = {0}, {tuple([0]*40)}
            for p in range(18):
                sums |= {x+m['G'][p] for x in sums}
                column = [row[p] for row in m['rows'][:40]]
                images |= {tuple(x+y for x, y in zip(row, column)) for row in images}
            require(len(sums) == len(images) == 262144, 'complete declared marginal first-eighteen-column test')
    print('  exact cube domain:', limit, flush=True)


def cost_and_separation():
    for d, n in ((3, 8), (8, 17), (20, 64)):
        rows = [[2]*n]
        for i in range(d):
            rows.append([4 if j <= i else 1 if j == i+1 else 2 for j in range(n)])
        endpoint = [4]+[2]*(n-1)
        Q = [1]+[2*3**(j-1) for j in range(1, d+1)]+[-3**d]+[0]*(n-d-2)
        require(all(sum(a*b for a, b in zip(row, Q)) == 0 for row in rows), 'critical cascade kernel')
        require(sum(a*b for a, b in zip(endpoint, Q)) == 2 and sum(map(abs, Q)) == 2*3**d, 'attaining the proved critical cost')
        diagonal_image(rows+[endpoint])
    for name, spec in DATA['profiles'].items():
        m = model(name, spec['L'])
        r, A, ks, s = m['r'], m['A'], m['levels'], m['scale']
        if name in ('wide_word', 'prime_word'):
            value = m['rows'][1][1]-s//2
            require(value == (-4063232 if name == 'wide_word' else -131064), 'literal wider-height failure of one-layer separation')
            require(1 <= A % r, 'negative coefficient below the spatial diagonal')
            continue
        J = {q for q, k in enumerate(ks) if k}
        require(all(k in (0, 1) for k in ks) and J <= set(range(1, A-r)), 'band one-layer domain')
        d = max(J, default=-1)
        gap = r-d if J else r
        edges = [set() for _ in range(r)]
        for j, row in enumerate(m['rows']):
            q = j*A % r
            signed = [x-s//2 for x in row]
            for p, x in enumerate(signed):
                want = s//2 if p <= q and q-p not in J else -(s//4) if p > q and q-p+r in J else 0
                require(x == want, 'exact balanced spatial equation')
            if j < spec['L']:
                for p, x in enumerate(signed):
                    if x > 0:
                        for z, y in enumerate(signed):
                            if y < 0:
                                require(z-p >= gap, 'signed support separation')
                                edges[p].add(z)
        dp = [0]*r
        for p in range(r):
            for z in edges[p]:
                dp[z] = max(dp[z], dp[p]+1)
        require(max(dp) == (1 if name == 'r17' else 2), 'declared original-row path first test')
        require(max(dp) <= (r-1)//gap <= 3, 'short literal cascade bound')


def native_valuations_and_constants():
    from util.filters import generic_compress
    cases = (((2,), 3, 1), ((1, 1, 3), 3, 1), ((1, 2), 3, -1),
             ((1, 1, 1, 2, 1, 1, 4), 3, -1), ((1, 1, 5), 5, 1), ((1, 3, 3), 5, 1))
    for w, mult, offset in cases:
        D, C = numerators(w, mult)
        x = [F(offset*c, D) for c in C]
        require(all(2**a*x[(j+1) % len(w)] == mult*x[j]+offset for j, a in enumerate(w)), 'complete native unit controls')
        triangular(w)
        H = [F(2)**(-k) for k in levels(w)]
        N, _, _ = generic_compress(H, sum(w), mult)
        if all(v.denominator == 1 for v in x):
            require(radix(N.numerator, (2, mult))[-1] >= abs(D), 'native controls are not excluded')
    require(3**50 > 2**79 and 4184**2 < 2**25, 'linear cost consumer constants')
    require((4184*512)**2 < 2**45, 'fixed-cardinality size at the first dyadic range')
    require(256*(15-8) > 110*(15+1) and 1025 < 2**11, 'restricted collision count threshold')
    require(4184**25 < 2**312, 'base-two cost consumer threshold')


def tests(quick=False):
    return [
        ('exact window images and local rank counterexample', lambda: exact_images(quick)),
        ('retained endpoint and nested nonzero filters', filters),
        ('corrected valuation ladders and restricted joint fibers', lambda: valuation_and_fibers(quick)),
        ('critical lift costs and correlated sign separation', cost_and_separation),
        ('native valuation controls and nonzero consumer constants', native_valuations_and_constants),
    ]
