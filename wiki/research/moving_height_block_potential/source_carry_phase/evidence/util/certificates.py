'Integer enclosures for false sign repairs, using no floating comparisons.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import json
import numpy as np
from reveal import EPS, raw_block, maxD
from spectral import source_data
from residue_arrays import block, tail
BITS = 64
SCALE = 1 << BITS

def root(K, A):
    lo = isqrt((3 ** K << 2 * BITS) // (1 << A))
    return (F(lo, SCALE), F(lo + 1, SCALE))

def weighted_model(t, A, H, m=1, u=1):
    lo = hi = F(0)
    rem = H + 1 - m
    for j in range(rem + 1):
        for D in range(H + 1, maxD(t, A, u + j) + 1):
            w = F(comb(rem, j), 1 << D + 1 - m)
            l, r = root(t + u + j, A + D)
            lo += w * l
            hi += w * r
    return (lo, hi)

def cell(xs, sign=1):
    ilo = ihi = qlo = qhi = F(0)
    for x in xs:
        h = x.bit_length() - 1
        y, t, A, last = raw_block(x, h, sign)
        k = t - (last == h)
        if not (100 * k < 99 * h and (EPS + 1) * 3 ** (k + 1) > 1 << h + 45):
            continue
        if (EPS + 1) * 3 ** t < EPS * (1 << A):
            continue
        H = (3 ** t * x).bit_length() - 1 - A
        if H < h:
            continue
        l, r = weighted_model(t, A, H)
        ilo += l
        ihi += r
        z, u, D, _ = raw_block(y, H, sign)
        if D <= maxD(t, A, u):
            l, r = root(t + u, A + D)
            qlo += l
            qhi += r
    return (ilo, ihi, qlo, qhi)

def fibre_certificate(h, k):
    x, r, ks = source_data(h, 1)
    rr = r[ks == k]
    xx = x[ks == k]
    N = len(rr)
    P = 3 ** k
    histogram = np.bincount(rr, minlength=P)
    require(N == 50388 and int(np.count_nonzero(histogram)) == 44802 and int(histogram.max()) == 5, "exact fibre multiplicities")
    z = np.arange(P, 2 * P, dtype=np.int64)
    e, v, y = tail(z, 1)
    u, D, _, _ = block(y, 1)
    require(int(y.max()) * P < (1 << 63) and (1 << h) * int(z.max()) < (1 << 63), "survival products do not overflow")
    mask = y * P >= (1 << h) * z
    mask2 = y[rr] >= xx
    require(np.array_equal(mask[rr], mask2), 'np.array_equal(mask[rr], mask2)')

    def counts(K, A, sel):
        require(bool(np.all((A >= 0) & (A < 128))), "radical count encoding injective")
        keys, c = np.unique((K * 128 + A)[sel], return_counts=True)
        return [(int(key // 128), int(key % 128), int(n)) for key, n in zip(keys, c)]
    reft = counts(k + e + u, h + v + D, mask)
    natt = counts(k + e[rr] + u[rr], h + v[rr] + D[rr], mask2)

    def total(ts):
        lo = hi = F(0)
        for K, A, n in ts:
            l, r = root(K, A)
            lo += n * l
            hi += n * r
        return (lo, hi)
    qlo, qhi = total(natt)
    rlo, rhi = total(reft)
    rlo *= F(N, P)
    rhi *= F(N, P)
    require(qlo-rhi > F("10.1305936409"), "positive fibre difference lower bound")
    require(qlo > F("1.0008612876")*rhi, "positive fibre ratio lower bound")
    return dict(h=h, k=k, N=N, P=P, strip_empty=True, Q_lower=str(qlo), Q_upper=str(qhi), R_lower=str(rlo), R_upper=str(rhi), difference_lower=str(qlo - rhi))
out = {'positive_fibre': fibre_certificate(20, 13), 'cells': []}
admitted = []
for original in range(17, 32, 2):
    endpoint, count, valuation, last = raw_block(original, 4)
    k = count - (last == 4)
    height = (3 ** count * original).bit_length() - 1 - valuation
    if (100 * k < 99 * 4
            and (EPS + 1) * 3 ** (k + 1) > 1 << (4 + 45)
            and (EPS + 1) * 3 ** count >= EPS * (1 << valuation)
            and height >= 4):
        admitted.append(original)
require(admitted == [27], 'complete height-four admitted population')
y, t, A, _ = raw_block(27, 4)
H = (3 ** t * 27).bit_length() - 1 - A
lo, hi = weighted_model(t, A, H)
lo2, hi2 = weighted_model(t, A, H, 2, 1 + ((3 * y + 1) // 2 & 1))
require(lo2-hi > F("0.3866083135251906"), "positive first reveal lower bound")
out['positive_first_increment'] = {'x': 27, 'increment_lower': str(lo2 - hi)}
for h, m, r in ((75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)):
    xs = [r + (1 << m) * q for q in range(4, 8)]
    plus = cell(xs)
    minus = cell([3 * (1 << h) - x for x in xs], -1)
    ratio = F("7.9317469016" if h == 75 else "12.8393347310")
    require(plus[2] > ratio * plus[1], "exact local ratio lower bound")
    row = {'h': h, 'plus_Q_lower': str(plus[2]), 'plus_L_upper': str(plus[1]), 'plus_Q_gt_7L': True}
    if h == 90:
        require(plus[2] + minus[2] > 3 * (plus[1] + minus[1]), 'plus[2] + minus[2] > 3 * (plus[1] + minus[1])')
        row['reflected_Q_gt_3L'] = True
    out['cells'].append(row)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print('PASS exact positive fibre, positive reveal depth, and local/reflected failures')

margin=F(49,18)-(F(8,3)*(1+F(1,1<<44))+F(49,2304))
require(margin == F(678604832765,19791209299968) and margin > 0, "OH to CORE2 exact margin")
