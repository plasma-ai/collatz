"""Exact targeted tests of the synchronous-clock repair; no coverage claim."""

from fractions import Fraction as F
from math import gcd, lcm
from .order_witnesses import require


def val(x):
    x = F(x)
    require(bool(x), 'finite valuation')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def data(labels):
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * (0, 1, 5)[s]
        k += s + 2
        a += s + 4
    return k, a, d


def word(labels):
    return [e for s in labels for e in [1] * s + [2, 2]]


def fixed(labels):
    k, a, d = data(labels)
    return F(d, 2**a - 3**k)


def native(y, mult=3, forcing=1):
    z = mult * y + forcing
    e = val(z)
    require(e >= 1, 'odd input')
    return z / 2**e, e


def primitive(seq):
    return all(
        seq != seq[i:] + seq[:i] for i in range(1, len(seq)) if len(seq) % i == 0
    )


def run(labels, p, b, cap=20000):
    w = fixed(labels)
    x0 = 18 * w + 1
    y0 = p * w + b
    k, a, _ = data(labels)
    if x0 <= 0 or y0 <= 0 or y0.denominator % 2 == 0:
        return dict(result='ineligible', x=str(x0), y=str(y0), K=k, A=a)
    q = lcm(x0.denominator, y0.denominator)
    x, y = int(q * x0), int(q * y0)
    seen = {}
    hist = []
    clock = lo = hi = 0
    ymin = y
    laps = []
    for t in range(cap + 1):
        if y in seen:
            pre = seen[y]
            period = hist[pre:]
            kp = sum(z % 2 for z in period)
            ap = len(period)
            # Repeat enough to compare complete periods of BOTH states.
            drift = kp * (a // gcd(a, ap)) - k * (ap // gcd(a, ap))
            exps = []
            start = next(i for i, z in enumerate(period) if z % 2)
            pp = period[start:] + period[:start]
            for z in pp:
                if z % 2:
                    exps.append(1)
                else:
                    exps[-1] += 1
            require(primitive(exps), 'primitive target period')
            bp = sum(e > 1 for e in exps)
            return dict(
                result='cycle',
                K=k,
                A=a,
                preT=pre,
                Kp=kp,
                Ap=ap,
                lambda_=str(F(kp, k)),
                same_slope=drift == 0,
                drift_per_common_period=drift,
                clock_range=[lo, hi],
                clock=clock,
                ymin=str(F(ymin, q)),
                y0=str(y0),
                q=str(q),
                rank_source=[a - k, a - k],
                rank_target=[ap - kp, bp],
                exponents=exps,
                laps=laps,
            )
        if t == cap:
            break
        seen[y] = t
        hist.append(y)
        oy, ox = y % 2, x % 2
        y = (3 * y + q) // 2 if oy else y // 2
        x = (3 * x + q) // 2 if ox else x // 2
        clock += oy - ox
        lo = min(lo, clock)
        hi = max(hi, clock)
        ymin = min(ymin, y)
        if (t + 1) % a == 0 and (len(laps) < 12 or (t + 1) // a % 25 == 0):
            laps.append([(t + 1) // a, clock, str(F(y, q))])
    return dict(
        result='cap',
        K=k,
        A=a,
        capT=cap,
        clock_range=[lo, hi],
        clock=clock,
        ymin=str(F(ymin, q)),
        y0=str(y0),
        q=str(q),
        laps=laps,
    )


def next_events():
    out = []
    for r in list(range(1, 33)) + [126, 254, 510, 1022]:
        n = r + 1
        D = 5 * (81**n - 64**n) // 17
        p = 14 * 2 ** (3 + 6 * r)
        b = -F(1 + 7 * D, 4)
        ell = val(b + 1)
        e = 1 + val(3**ell * (b + 1) / 2**ell - 1)
        require(ell + e < val(p), 'shadow precision for this tested r')
        if r % 4 == 1:
            require((ell, e) == (2, 2), 'r=1 mod 4 family')
        if r % 8 == 3:
            require((ell, e) == (2, 3), 'r=3 mod 8 family')
        out.append(dict(r=r, ell=ell, e=e, h=3 + 6 * r))
    # Every three-label continuation is one actual ordinary source cylinder.
    from itertools import product

    checks = 0
    samples = []
    P = [0, 2, 2, 1, 0, 2]
    for r in range(1, 17):
        prefix = [2] * (6 * r + 10) + [0] + P + [0] * (2 * r) + [2] * (r + 1)
        for suffix in product(range(3), repeat=3):
            lab = prefix + list(suffix)
            K, A, D = data(lab)
            m = 2**A
            w0 = (-D * pow(3**K, -1, m)) % m + m
            w = F(w0)
            y = 14 * w + 1
            for s in prefix:
                for _ in range(s + 2):
                    y, _ = native(y)
                w = (3 ** (s + 2) * w + (0, 1, 5)[s]) / 2 ** (s + 4)
            p = 14 * 2 ** (3 + 6 * r)
            b = -F(1 + 7 * 5 * (81 ** (r + 1) - 64 ** (r + 1)) // 17, 4)
            require(y == p * w + b, '1113 endpoint')
            ell = val(y + 1)
            e = 1 + val(3**ell * (y + 1) / 2**ell - 1)
            exps = word(suffix)
            if ell > len(exps):
                continue
            Y = y
            for expected in [1] * (ell - 1) + [e]:
                Y, actual = native(Y)
                require(actual == expected, 'event word')
            aa = sum(exps[:ell])
            dd = F(0)
            sa = 0
            for alpha in exps[:ell]:
                dd = 3 * dd + 2**sa * F(4 - 2**alpha, 18)
                sa += alpha
            we = (3**ell * w + dd) / 2**aa
            at = ell - 1 + e
            pp = p * F(2) ** (aa - at)
            bb = (3**ell * (b + 1) - 2**ell - p * dd) / 2**at
            require(Y == pp * we + bb, 'actual internal cut and full intercept')
            modulus = 2 ** (ell + e)
            residue = (2**ell * pow(3**ell, -1, modulus) * (1 + 2 ** (e - 1))) % modulus
            require((int(y) + 1 - residue) % modulus == 0, 'exact event residue')
            checks += 1
            if r <= 3 and len(set(suffix)) == 1:
                samples.append(
                    dict(
                        r=r,
                        suffix=suffix,
                        ell=ell,
                        e=e,
                        source_cut=exps[:ell],
                        sourceA=aa,
                        targetA=at,
                        hnew=3 + 6 * r + aa - at,
                        bnew=str(bb),
                    )
                )
    return dict(shadows=out, ordinary_checks=checks, samples=samples)
