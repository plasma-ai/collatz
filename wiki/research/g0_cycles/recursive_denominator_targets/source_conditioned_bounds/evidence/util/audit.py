"""Exact full-algebra norms and finite native-source checks; no optimization-dependent checks."""
from pathlib import Path
from math import gcd, comb
from itertools import combinations
import json
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"
from multiples import det, free6, poly, mulmat, canon


def need(p, msg):
    if not p:
        raise ValueError(msg)


def numer(w):
    n = s = 0
    for e in w:
        n = 3*n + 2**s
        s += e
    return n


def bound(c, k, a):
    """Largest integer y with (3y+c)^k >= 2^a y^k, exactly."""
    need(2**a > 3**k, 'positive cell')
    def ok(y):
        return (3*y+c)**k >= 2**a * y**k
    hi = 1
    while ok(hi):
        hi *= 2
    lo = hi//2
    while lo+1 < hi:
        mid = (lo+hi)//2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def step(x, c=1, a=3):
    v = a*x+c
    need(v != 0, 'nonzero row')
    e = (v & -v).bit_length()-1
    return v//2**e, e


def phases(w, c):
    d = 2**sum(w)-3**len(w)
    n = numer(w)
    need(c*n % d == 0, 'whole numerator admission')
    x = c*n//d
    xs = []
    for e in w:
        need(x > 0 and x % 2 == 1, 'positive odd phase')
        xs.append(x)
        x, f = step(x, c)
        need(e == f, 'exact valuation')
    need(x == xs[0], 'whole return')
    return xs


def cell(c, k, a):
    ans = {}
    lim = bound(c, k, a)
    for y in range(1, lim+1, 2):
        x, s, w = y, 0, []
        for _ in range(k):
            x, e = step(x, c)
            w.append(e)
            s += e
            if s > a:
                break
        else:
            if x == y and s == a:
                xs = phases(w, c)
                j = xs.index(min(xs))
                ans[min(xs)] = w[j:]+w[:j]
    return lim, ans


def adm(k, a, g):
    dp = {(0, 0): 1}
    for i in range(k):
        nxt = {}
        for (s, r), n in dp.items():
            v = (3*r+pow(2, s, g)) % g
            for e in range(1, a-s-(k-i-1)+1):
                if i == k-1 and s+e != a:
                    continue
                key = (s+e, v)
                nxt[key] = nxt.get(key, 0)+n
        dp = nxt
    return dp.get((a, 0), 0)


def period(w):
    return next(p for p in range(1, len(w)+1)
                if len(w)%p == 0 and w == w[:p]*(len(w)//p))


def norm_all(w):
    k, a = len(w), sum(w)
    co = [0]*k
    s = 0
    for i, e in enumerate(w):
        co[k-1-i] = 2**s
        s += e
    mat = [[0]*k for _ in range(k)]
    for j in range(k):
        for r, v in enumerate(co):
            q, h = divmod(r+j, k)
            mat[h][j] += v*2**(a*q)
    return det(mat)


def native_audit():
    data = json.loads((HERE/'assets/native_cycles.json').read_text())
    bymap = {}
    binary = []
    for row in data:
        w, c = row['word'], row['c']
        xs = phases(w, c)
        need(min(xs) == row['min'], 'recorded minimum')
        need(len(w) == row['K'] and sum(w) == row['A'], 'recorded counts')
        need(period(w) == len(w), 'primitive detected cycles')
        if gcd(min(xs), c) != 1 or sum(w) >= 2*len(w):
            continue
        rank = (sum(w)-len(w), sum(e>1 for e in w), min(xs))
        bymap.setdefault(c, []).append((rank, w))
        if max(w) <= 2:
            k, a = len(w), sum(w)
            d = 2**a-3**k
            g = gcd(numer(w), d)
            need(c == d//g, 'native forcing')
            lim, found = cell(c, k, a)
            need(min(xs) in found, 'source found')
            count = adm(k, a, g)
            need(count == sum(period(t) for t in found.values()), 'independent DP count')
            nonbinary = {m:t for m,t in found.items() if max(t)>2}
            strict2 = {m:t for m,t in nonbinary.items() if sum(e>1 for e in t)>=2}
            binary.append(dict(c=c, K=k, A=a, G=g, bound=lim,
                               words=comb(a-1,k-1), admitted=count,
                               cycles=len(found), nonbinary=len(nonbinary),
                               nonbinary_b2=len(strict2)))
    exactness = []
    for c, rows in sorted(bymap.items()):
        rank, w = min(rows)
        ee = rank[0]
        low, same = None, None
        for e in range(1, ee+1):
            for k in range(e+1, 2*e):
                a = e+k
                if 2**a <= 3**k:
                    continue
                # The bound is <=20000 iff 20001 fails its defining inequality.
                # Only the first failing cell is needed; do not evaluate roots.
                if (3*20001+c)**k >= 2**a * 20001**k:
                    if e < ee and low is None:
                        low = (k,a)
                    if e == ee and same is None:
                        same = (k,a)
            if low is not None and e < ee-1:
                break
        if low is not None:
            # Lower-E failure alone prevents an exactness certificate.
            same = 'not tested'
        exactness.append(dict(c=c, rank=rank, lower_E_failure=low, same_E_failure=same))
    return dict(records_checked=len(data), native_maps=len(bymap), binary=binary,
                lower_E_certified=sum(r['lower_E_failure'] is None for r in exactness),
                through_E_certified=sum(r['lower_E_failure'] is None and r['same_E_failure'] is None
                                        for r in exactness), exactness=exactness)


def norms_audit():
    out = []
    for k, a in ((13,21), (14,23), (16,26), (17,27)):
        words = set()
        for twos in combinations(range(k), a-k):
            w = [1]*k
            for j in twos:
                w[j] = 2
            words.add(canon(tuple(w)))
        vals = []
        for w in sorted(words):
            na = norm_all(w)
            nf = free6(na) if na else 0
            if gcd(k,a) == 1:
                nc = free6(det(mulmat(poly(w,k,a),k)))
                need(nf == nc, 'coprime norm agreement')
            vals.append(dict(word=w, norm_free6=nf))
        d = 2**a-3**k
        out.append(dict(K=k,A=a,D=d,necklaces=len(vals),
                        zero_norm=sum(v['norm_free6']==0 for v in vals),
                        nonzero_below_D=sum(0<v['norm_free6']<d for v in vals),
                        D_divides=sum(v['norm_free6']%d==0 for v in vals),
                        divisible_words=[v for v in vals if v['norm_free6']%d==0]))
    w = [2,2]
    out.append(dict(boundary_word=w, full_norm=norm_all(w), small_field_norm=4,
                    D=7, N=numer(w)))
    return out
