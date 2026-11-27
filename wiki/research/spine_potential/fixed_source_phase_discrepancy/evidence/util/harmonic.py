"""Exact modular pole identities and rational signed-root certificates; harmonic diagnostics."""

from fractions import Fraction as F
from collections import defaultdict
import math
from scipy.special import digamma
from .checks import need


def run():
    s = 0.25
    a = 1.5**s
    b = 2 ** (-s)
    aa = 3 * a / 2
    bb = b / 2
    kap = (a + b) / 2
    cg = 0.5772156649015329
    c = 3**0.25
    cl = F(1316074012952492, 10**15)
    cu = F(1316074012952493, 10**15)
    need(cl**4 < 3 < cu**4, 'cl ** 4 < 3 < cu ** 4')

    def data(n, sign=1):
        out = [(0, 0, F(1, 2**n), F(0))]
        for m in range(1, 2**n):
            x = m
            o = 0
            for _ in range(n):
                if x % 2:
                    o += 1
                    x = (3 * x + sign) // 2
                else:
                    x //= 2
            lam = F(3**o, 2**n)
            out.append((m, o, lam, F(x) / lam))
        return out

    def lfun(x):
        return -digamma(x) - cg

    def dinf(rows, res, q):
        Q = len(rows)
        inv = pow(Q, -1, q)
        ans = 0.0
        for m, o, lam, theta in rows:
            k = (res - m) * inv % q
            if m:
                alpha = float(theta) / Q
                term = (digamma(alpha) - digamma((alpha + k) / q) - math.log(q)) / q
            else:
                term = (lfun((k or q) / q) - math.log(q)) / q
            ans += float(lam) ** s / Q * term
        return ans

    def base(res, q):
        return (lfun((res or q) / q) - math.log(q)) / q

    def children(res, q, sign):
        return (
            (res * pow(2, -1, q) % q, q),
            ((3 * res + sign) * pow(2, -1, 3 * q) % (3 * q), 3 * q),
        )

    def poly_value(v):
        return sum((float(x) * c**i for i, x in enumerate(v)))

    def poly_interval(v):
        low = high = F(0)
        for i, x in enumerate(v):
            low += x * (cl**i if x >= 0 else cu**i)
            high += x * (cu**i if x >= 0 else cl**i)
        return (low, high)

    def tree(root, sign, maxn):
        states = {root: [1, 0, 0, 0]}
        out = []
        for n in range(maxn + 1):
            pole = [F(0)] * 4
            mode = 0.0
            high = 0.0
            for (r, q), v in states.items():
                for i in range(4):
                    pole[i] += F(v[i], r or q)
                mode += bb**n * poly_value(v) * base(r, q)
                high += bb**n * poly_value(v) / (r or q) ** 1.25
                need(0 <= r < q and q % 2, '0 <= r < q and q % 2')
            zl, zu = poly_interval(pole)
            z = bb**n * poly_value(pole)
            q0 = root[1]
            bound = (
                (math.log(q0) + 1) * kap**n
                + (n * aa / 3 * kap ** (n - 1) * math.log(3) if n else 0)
            ) / q0
            need(
                -1e-11 <= z - mode <= bound + 1e-10,
                '-1e-11 <= z - mode <= bound + 1e-10',
            )
            high_bound = root[0] ** (-1.25) + 7 * root[1] ** (-1.25)
            need(high <= high_bound + 1e-10, 'high <= high_bound + 1e-10')
            rr = data(n, sign)
            q0 = root[1]
            if root == (2, 3) and sign == 1:
                trace = [F(0)] * 4
                Q = 2**n
                for m, o, lam, theta in rr:
                    k = (2 - m) * pow(Q, -1, 3) % 3
                    for i in range(4):
                        if i == o % 4:
                            trace[i] += Q * F(3 ** (o // 4)) / (theta + Q * k)
                need(trace == pole, 'trace == pole')
            for (r, q), v in states.items():
                er, oq = children(r, q, sign)
                need(er[1] == q and oq[1] == 3 * q, 'er[1] == q and oq[1] == 3 * q')
            out.append(
                {
                    'n': n,
                    'states': len(states),
                    'pole': z,
                    'mode': mode,
                    'regular_remainder': z - mode,
                    'regular_bound': bound,
                    'higher_pole_moment': high,
                    'higher_pole_bound': high_bound,
                    'pole_interval_scaled_by_bb_n': [float(zl), float(zu)],
                }
            )
            nxt = defaultdict(lambda: [0, 0, 0, 0])
            for (r, q), v in states.items():
                e, o = children(r, q, sign)
                odd = [9 * v[3], 3 * v[0], 3 * v[1], 3 * v[2]]
                for i in range(4):
                    nxt[e][i] += v[i]
                    nxt[o][i] += odd[i]
            states = nxt
        return out

    rows = []
    hist = []
    prev = None
    prop = 0.0
    max_hierarchy_err = 0.0
    for n in range(13):
        rr = data(n)
        B = sum((float(lam) ** s / float(theta) for m, o, lam, theta in rr if m))
        Delta = sum(
            (
                ((1 if m % 3 == 2 else 0) - 1 / 3) * float(lam) ** s / float(theta)
                for m, o, lam, theta in rr
                if m
            )
        )
        D = dinf(rr, 2, 3)
        V = sum(
            (
                float(lam) ** s / len(rr) * lfun(float(theta) / len(rr))
                for m, o, lam, theta in rr
                if m
            )
        )
        need(
            abs(D - Delta) <= 2 / 3 * kap**n + 1e-12,
            'abs(D - Delta) <= 2 / 3 * kap ** n + 1e-12',
        )
        need(-1e-11 <= B - V <= kap**n + 1e-11, '-1e-11 <= B - V <= kap ** n + 1e-11')
        expected = aa * prop + (n * kap ** (n - 1) * a * math.log(3) / 2 if n else 0)
        need(abs(V - expected) < 1e-10, 'abs(V - expected) < 1e-10')
        if prev is not None:
            for q in (3, 9, 27):
                for res in range(q):
                    e, o = children(res, q, 1)
                    rhs = (
                        bb * dinf(prev, *e)
                        + aa * dinf(prev, *o)
                        - aa / q * dinf(prev, 2, 3)
                    )
                    err = abs(dinf(rr, res, q) - rhs)
                    max_hierarchy_err = max(max_hierarchy_err, err)
                    need(err < 1e-10, 'err < 1e-10')
        hist.append(D)
        rows.append(
            {
                'n': n,
                'B': B,
                'Delta': Delta,
                'D_infinite': D,
                'tail_difference': D - Delta,
                'tail_bound': 2 * kap**n / 3,
                'finite_part': V,
                'subtracted_regular_term': B - V,
                'propagated_infinite_defect': prop,
            }
        )
        prop = kap * prop + D
        prev = rr
    tr = tree((2, 3), 1, 12)
    prop = 0.0
    for n, row in enumerate(tr):
        need(
            abs(hist[n] - (row['mode'] - aa * prop / 3)) < 1e-10,
            "abs(hist[n] - (row['mode'] - aa * prop / 3)) < 1e-10",
        )
        prop = kap * prop + hist[n]
    need(3 * 15**4 > 2 * 16**4, '3 * 15 ** 4 > 2 * 16 ** 4')
    for M in (1, 3, 9, 27, 81):
        r = 6 * M - 1
        rp = (3 * r + 1) // 2
        need(
            r % 2 and rp == 9 * M - 1 and (r % M == rp % M),
            'r % 2 and rp == 9 * M - 1 and (r % M == rp % M)',
        )
        need(
            F(3, 2) * F(3 * r, 3 * r + 1) ** 4 > 1,
            'F(3, 2) * F(3 * r, 3 * r + 1) ** 4 > 1',
        )
    need(F(1, 2) < F(6, 7) ** 4, 'F(1, 2) < F(6, 7) ** 4')
    for q in (3, 9, 27, 81):
        for r in range(1, q):
            e, o = children(r, q, 1)
            W = lambda u, v: u ** (-1.25) + 7 * v ** (-1.25)
            need(
                bb * W(*e) + aa * W(*o) <= W(r, q) + 1e-12,
                'bb * W(*e) + aa * W(*o) <= W(r, q) + 1e-12',
            )
    minus = []
    for k in (1, 10, 100):
        r = 5
        q = 9
        odd = 0
        for j in range(3 * k):
            e, o = children(r, q, -1)
            if r % 2:
                r, q = o
                odd += 1
            else:
                r, q = e
        need(
            r == 5 and odd == 2 * k and (q == 9 * 3 ** (2 * k)),
            'r == 5 and odd == 2 * k and (q == 9 * 3 ** (2 * k))',
        )
        weight = F(3**odd, 2 ** (3 * k))
        need(weight == F(9, 8) ** k, 'weight == F(9, 8) ** k')
        minus.append({'periods': k, 'path_pole': float(weight) ** 1.25 / 5})
    scale = 10**20
    cut = 32

    def floor_fraction(x):
        return x.numerator // x.denominator

    def ceil_fraction(x):
        return -(-x.numerator // x.denominator)

    def mul_interval(pair, lo, hi):
        ends = [F(v) * w for v in pair for w in (lo, hi)]
        return (floor_fraction(min(ends)), ceil_fraction(max(ends)))

    qpair = (0, 0)
    signed_certs = []
    for n in range(13):
        low = high = 0
        Q = 2**n
        for m, o, lam, theta in data(n):
            for k in range(0 if m else 1, cut):
                den = theta + Q * k
                coeff = F(2 if (m + Q * k) % 3 == 2 else -1, 3) * 3 ** (o // 4) / den
                ends = (coeff * cl ** (o % 4), coeff * cu ** (o % 4))
                low += floor_fraction(scale * min(ends))
                high += ceil_fraction(scale * max(ends))
        error = ceil_fraction(scale * F(2, 3 * cut) * ((1 + cu) / 2) ** n)
        dpair = (low - error, high + error)
        correction = mul_interval(qpair, cl / 2, cu / 2)
        wpair = (dpair[0] + correction[0], dpair[1] + correction[1])
        need(wpair[1] < 0, 'wpair[1] < 0')
        signed_certs.append(
            {
                'n': n,
                'normalized_interval_numerators': list(wpair),
                'denominator': scale,
            }
        )
        pp = mul_interval(qpair, (1 + cl) / 2, (1 + cu) / 2)
        qpair = (pp[0] + dpair[0], pp[1] + dpair[1])
    print(
        'Harmonic: exact root signs 0..12; last normalized rational enclosure',
        signed_certs[-1],
        'hierarchy diagnostic error',
        max_hierarchy_err,
    )
