"""Exact exchange guards, retained orbits, and a slice diagnostic countertest."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import comb
import os, sys, json
from shared import OUT, need
from local_transport import native

def v2(n):
    return (abs(n) & -abs(n)).bit_length() - 1

def block(x, a=3, c=1):
    if x == 1:
        return 1
    y = x
    h = x.bit_length() - 1
    A = t = C = 0
    while A <= h and y != 1:
        z = a * y + c
        v = v2(z)
        C = a * C + c * (1 << A)
        A += v
        t += 1
        y = z >> v
    need(y << A == a ** t * x + C, 'exact obligation: y << A == a ** t * x + C')
    return y

def first(x, a=3, c=1):
    y = x
    for j in range(1, 33):
        y = block(y, a, c)
        if y < x:
            return (j, y)
    return (None, y)

def wordcarry(w, h):
    C = 0
    for i in range(h):
        if w >> i & 1:
            C = 3 * C + (1 << i)
    return C

def neighbors(x):
    h = x.bit_length() - 1
    z = native(x, h)
    if z is None:
        return dict(x=str(x), h=h, admitted=False)
    w = z['word']
    k = z['k']
    C = wordcarry(w, h)
    N = 3 ** k * x + C >> h
    need(N << h == 3 ** k * x + C, 'exact obligation: N << h == 3 ** k * x + C')
    inv = pow(3 ** k, -1, 1 << h)
    mask = (1 << h) - 1
    pre = [0] * (h + 1)
    pc = [0] * (h + 1)
    for i in range(h):
        b = w >> i & 1
        pre[i + 1] = pre[i] + b
        pc[i + 1] = pc[i] + (3 ** (k - 1 - pre[i]) * (1 << i) if b else 0)
    hist_all = Counter()
    hist_adm = Counter()
    proper = Counter()
    sums = Counter()
    nums = Counter()
    tests = 0
    for i in range(1, h):
        if not w >> i & 1:
            continue
        for j in range(1, h):
            if w >> j & 1:
                continue
            ww = w ^ 1 << i ^ 1 << j
            term = pc[i + 1] - pc[i]
            if i < j:
                CC = C - term + 2 * (pc[j] - pc[i + 1]) + 3 ** (k - pre[j]) * (1 << j)
            else:
                middle = pc[i] - pc[j]
                need(middle % 3 == 0, 'exact obligation: middle % 3 == 0')
                CC = C - term - 2 * (middle // 3) + 3 ** (k - 1 - pre[j]) * (1 << j)
            need(CC == wordcarry(ww, h), 'exact obligation: CC == wordcarry(ww, h)')
            xx = (1 << h) + (-CC * inv & mask)
            NN = 3 ** k * xx + CC >> h
            need(NN << h == 3 ** k * xx + CC, 'exact obligation: NN << h == 3 ** k * xx + CC')
            need(NN - N << h == 3 ** k * (xx - x) + (CC - C), 'exact obligation: NN - N << h == 3 ** k * (xx - x) + (CC - C)')
            need(v2(xx - x) == min(i, j), 'exact obligation: v2(xx - x) == min(i, j)')
            if j == i + 1:
                ell = pre[i] + 1
                b = ((xx - x) // (1 << i) * 3 ** ell + 1) // (1 << h - i)
                need((xx - x) // (1 << i) * 3 ** ell + 1 == b * (1 << h - i), 'exact obligation: (xx - x) // (1 << i) * 3 ** ell + 1 == b * (1 << h - i)')
                need(NN - N == 3 ** (k - ell) * b, 'exact obligation: NN - N == 3 ** (k - ell) * b')
            hist_all[(NN - N) % 8] += 1
            tests += 1
            zz = native(xx, h)
            if zz is None:
                continue
            need(zz['word'] == ww, "exact obligation: zz['word'] == ww")
            hist_adm[(NN - N) % 8] += 1
            pat = sum((b << r for r, b in enumerate(zz['bits'][:3])))
            proper[pat] += 1
            for r, b in enumerate(zz['bits'], 1):
                sums[r] += 2 * b - 1
                nums[r] += 1
    best = max(nums, key=lambda r: F(abs(sums[r]), nums[r])) if nums else None
    return dict(x=str(x), h=h, admitted=True, k=k, all_exchange_tests=tests, difference_mod8_all=dict(hist_all), difference_mod8_admitted=dict(hist_adm), first_three_proper_bits=dict(proper), largest_unweighted_bias=dict(r=best, signed=sums[best], count=nums[best]) if best else None)

def slice_test(n, m):
    k = n // 2
    d = k * (n - k)
    weights = [F(comb(m, a) * comb(n - m, k - a), comb(n, k)) for a in range(m + 1)]

    def c(l):
        return F(0) if l % 2 else F((-1) ** (l // 2) * comb(n // 2, l // 2), comb(n, l))
    mean = c(m)
    corr1 = max(abs(c(m - 1)), abs(c(m + 1)))
    corr2 = max((abs(c(l) - mean * c(2)) for l in [m - 2, m, m + 2]))
    f = [F((-1) ** a) for a in range(m + 1)]
    norm = []
    for it in range(5):
        norm.append(sum((weights[a] * f[a] * f[a] for a in range(m + 1))))
        g = []
        for a in range(m + 1):
            plus = F((m - a) * (k - a), d)
            minus = F(a * (n - m - k + a), d)
            v = (1 - plus - minus) * f[a]
            if a < m:
                v += plus * f[a + 1]
            if a:
                v += minus * f[a - 1]
            g.append(v)
        f = g
    need(norm[2] > F(1, 1000), 'exact obligation: norm[2] > F(1, 1000)')
    return dict(n=n, k=k, m=m, mean=str(mean), degree1_corr=str(corr1), centered_degree2_corr_max=str(corr2), squared_norms=[str(x) for x in norm], squared_norms_float=list(map(float, norm)))
originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657]
expected = [7, 8, 12, 3, 3, 4, 14]
orbits = []
for x, j in zip(originals, expected):
    jj, y = first(x)
    need(jj == j, 'exact obligation: jj == j')
    orbits.append(dict(source='2^3000-1' if x == originals[5] else str(x), first_boundary=jj, endpoint=str(y)))
controls = []
for a, c, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]:
    j, y = first(x, a, c)
    need(j is None, 'exact obligation: j is None')
    controls.append(dict(a=a, c=c, x=x, first_boundary_through32=j, endpoint=str(y)))
high = (5 * (1 << 80) + 1) // 3
need(3 * high - 1 == 5 * (1 << 80) and 3 * high - 1 >> v2(3 * high - 1) == 5, 'exact obligation: 3 * high - 1 == 5 * (1 << 80) and 3 * high - 1 >> v2(3 * high - 1) == 5')
need(block(high, 3, -1) == 7, 'exact obligation: block(high, 3, -1) == 7')
rows = []
for x in [27, *originals[:5], originals[6], 60226439219176732679271, 1865171594038469733462965815, 83 * (1 << 72) - 5, 83 * (1 << 168) - 5]:
    row = neighbors(x)
    rows.append(row)
    print(json.dumps(row), flush=True)
toys = [slice_test(100, 24), slice_test(200, 48)]
out = dict(orbits=orbits, controls=controls, minus_high_preimage=str(high), exchange_rows=rows, slice_countertests=toys)
(OUT / 'scope_checks.json').write_text(json.dumps(out, indent=2))
print('PASS exact originals, controls, source exchange identities, slice diagnostic countertests', flush=True)
for toy in toys:
    print('slice', toy['n'], toy['m'], 'mean', float(F(toy['mean'])), 'degree2', float(F(toy['centered_degree2_corr_max'])), 'norms', toy['squared_norms_float'], flush=True)
