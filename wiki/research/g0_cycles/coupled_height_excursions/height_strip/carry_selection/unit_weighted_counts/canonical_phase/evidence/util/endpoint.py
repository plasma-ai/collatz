"""Exact complementary endpoint counts on explicitly declared finite slices."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from .arithmetic import require

def comps(n, k):
    for cuts in combinations(range(1, k), n - 1):
        z = (0,) + cuts + (k,)
        yield tuple((z[i + 1] - z[i] for i in range(n)))

def rho(w):
    p = 0
    z = 0
    n = len(w)
    for i, b in enumerate(w):
        z += 3 ** (n - 1 - i) << p
        p += b
    return z

def ceildiv(a, b):
    return -(-a // b)

def count_open(lo, hi, residue, spacing):
    return max(0, ceildiv(hi.numerator - residue * hi.denominator, spacing * hi.denominator) - (lo.numerator - residue * lo.denominator) // (spacing * lo.denominator) - 1)

def values(w, x, d):
    seq = [x]
    for b in w:
        z = 3 * x + d
        require(z % (1 << b) == 0, 'z % (1 << b) == 0')
        x = z >> b
        require(x & 1, 'x & 1')
        seq.append(x)
    return seq

def primitive(w):
    return all((any((w[i] != w[i % k] for i in range(len(w)))) for k in range(1, len(w)) if len(w) % k == 0))

def cell(t, a, d, hs=None, crossing=False):
    A, T = (3 ** t, 1 << a)
    D = T - A
    row = dict(t=t, a=a, d=d, slices=[])
    for h in range(a - t + 1) if hs is None else hs:
        E, J, q = (a + h, a - h, 1 << h)
        P = 1 << E
        idx = defaultdict(list)
        for f in comps(t, J):
            C = q * rho(f)
            idx[-d * C % D].append((C, f))
        invP = pow(P, -1, A)
        invA = pow(A, -1, 2 * P)
        sums = dict(words=0, sumclosed=0, pairs=0, reversals=0, sources=0, filtered_pairs=0, filtered_reversals=0, virtual_reversals=0, virtual_wrong_sign=0)
        expP = Q(0)
        expR = Q(0)
        cross_real = Q(0)
        cross_integer = Q(0)
        witnesses = []
        phases = {}
        for e in comps(t, E):
            sums['words'] += 1
            B = rho(e)
            for C, f in idx.get(d * B % D, ()):
                if h == 0 and e < f:
                    continue
                sums['sumclosed'] += 1
                S = d * (B + C) // D
                G = B - C
                R = d * B * invP % A
                if R % 2 == 0:
                    R += A
                require(0 < R < 2 * A, '0 < R < 2 * A')
                low = Q(d * B, P)
                high = Q(A * S + d * B, P)
                N = count_open(low, high, R, 2 * A)
                sums['pairs'] += N
                b0 = Q(S, 2 * q)
                b1 = Q(A * S + 2 * d * B, 2 * P)
                lo, hi = (max(low, min(b0, b1)), min(high, max(b0, b1)))
                nrev = count_open(lo, hi, R, 2 * A) if lo < hi else 0
                sums['reversals'] += nrev
                nv = count_open(min(b0, b1), max(b0, b1), R, 2 * A) if b0 != b1 else 0
                sums['virtual_reversals'] += nv - nrev
                expP += Q(S, 2 * P)
                expR += (hi - lo) / (2 * A) if hi > lo else 0
                if crossing:
                    height = h
                    pe = pf = ee = ff = 0
                    Ai = 1
                    for be, bf in zip(e, f):
                        ell = max(-height, 0)
                        rr = max(height, 0)
                        slope = Q((1 << ell) * Ai, 1 << ee) + Q((1 << rr) * Ai, q * (1 << ff))
                        intercept = Q((1 << ell) * d * pe, 1 << ee) - Q((1 << rr) * (Ai * S + d * pf * q), q * (1 << ff))
                        phi = d * ((1 << ell) - (1 << rr))
                        if phi:
                            c0 = -intercept / slope
                            c1 = (-Q(phi, 3) - intercept) / slope
                            left = max(Q(0), min(c0, c1))
                            right = min(Q(S), max(c0, c1))
                            if left < right:
                                width = (right - left) / (2 * P)
                                cross_real += width
                                limit = (abs(phi) - 1) // 3
                                nodd = (limit + 1) // 2
                                cross_integer += width * Q(6 * nodd, abs(phi))
                        pe = 3 * pe + (1 << ee)
                        ee += be
                        pf = 3 * pf + (1 << ff)
                        ff += bf
                        Ai *= 3
                        height += bf - be
                k0 = (low.numerator - R * low.denominator) // (2 * A * low.denominator) + 1
                for k in range(k0, k0 + N):
                    X = R + 2 * A * k
                    x = (P * X - d * B) // A
                    require(P * X - d * B == A * x, 'P * X - d * B == A * x')
                    require((S - x) % q == 0, '(S - x) % q == 0')
                    y = (S - x) // q
                    xs, ys = (values(e, x, d), values(f, y, d))
                    require(xs[-1] == X and q * X + ys[-1] == S, 'xs[-1] == X and q * X + ys[-1] == S')
                    u, v = (x - q * y, q * X - ys[-1])
                    rev = u * v < 0
                    heights = [h]
                    for ee, ff in zip(e, f):
                        heights.append(heights[-1] + ff - ee)
                    filt = min(xs[:-1] + ys[:-1]) > 1 and len(set(xs[:-1] + ys[:-1])) == 2 * t and (len(set(map(abs, heights[:-1]))) > 1) and primitive(e + f)
                    sums['filtered_pairs'] += filt
                    sums['filtered_reversals'] += filt and rev
                    source = xs[-1] == y and ys[-1] == x
                    sums['sources'] += source
                    if rev and len(witnesses) < 2:
                        witnesses.append(dict(e=e, f=f, x=x, y=y, source=source, filtered=filt))
                r = (P - d * B) * invA % (2 * P)
                u = (2 * r - S + 2 * P) % (4 * P) - 2 * P
                x = (S + u) // 2
                require((S + u) % 2 == 0, '(S + u) % 2 == 0')
                y = (S - x) // q
                if x < 0 or y < 0:
                    xs, ys = (values(e, x, d), values(f, y, d))
                    if x * xs[-1] <= 0 or y * ys[-1] <= 0:
                        sums['virtual_wrong_sign'] += 1
                    if d == 1:
                        require(x * xs[-1] > 0 and y * ys[-1] > 0, 'x * xs[-1] > 0 and y * ys[-1] > 0')
                        require(u * (q * xs[-1] - ys[-1]) > 0, 'u * (q * xs[-1] - ys[-1]) > 0')
                if G and u:
                    xi = Q(-A * u, d * G)
                    if d == 1 and (x < 0 or y < 0):
                        require(xi < 0 or xi > 2, 'xi < 0 or xi > 2')
                    kind = ('virtual' if x < 0 or y < 0 else 'actual') + ('_positive' if xi > 0 else '_negative')
                    if kind not in phases or abs(xi) < Q(phases[kind]['magnitude']):
                        phases[kind] = dict(magnitude=str(abs(xi)), e=e, f=f, x=x, y=y, S=S, U=u, G=G)
        sums.update(h=h, expected_pairs=str(expP), expected_reversals=str(expR), witnesses=witnesses)
        if crossing:
            sums.update(cross_real=str(cross_real), cross_integer=str(cross_integer))
        sums['least_phases'] = phases
        row['slices'].append(sums)
    return row
