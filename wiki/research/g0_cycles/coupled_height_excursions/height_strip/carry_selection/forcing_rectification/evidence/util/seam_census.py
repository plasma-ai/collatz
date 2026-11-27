"""Complete finite two-row sum/seam tests, without a starting-value cutoff."""

from itertools import combinations
from collections import defaultdict
from math import comb
from .arithmetic import require as need


def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        pts = (0,) + cuts + (a,)
        w = tuple(pts[i + 1] - pts[i] for i in range(t))
        r = A = 0
        for e in w:
            r = 3 * r + (1 << A)
            A += e
        yield w, r


def odd_orbit(x, w):
    out = [x]
    for e in w:
        n = 3 * x + 1
        need(n % (1 << (e + 1)) == 1 << e, "exact valuation")
        x = n >> e
        out.append(x)
    return out


def cell(t, a):
    """All opposite-height t-paths with a returned sum and height multiset.

    Start (2^H x,y), finish (x',2^H y'); u and v are their odd words.
    Every odd starting x satisfying both finite words is found by one CRT
    residue modulo 2^(a+1), then all positive representatives below S/2^H.
    No orbit length, integer height, or starting-value cutoff is used.
    """
    c, D = 3**t, (1 << a) - 3**t
    need(D > 0 and a < 2 * t, "nontrivial positive cell")
    tested = sums = crt_hits = positive = 0
    reversing, paths = [], []
    for H in range(1, a - t + 1):
        Eu, Ev, mod = a - H, a + H, 1 << (a + 1)
        mu, mv = 1 << (Eu + 1), 1 << (Ev + 1)
        iu, iv = pow(c, -1, mu), pow(c, -1, mv)
        us = defaultdict(list)
        for w, r in words(t, Eu):
            us[(-(r << H)) % D].append((w, r, (((1 << Eu) - r) * iu) % mu))
        tested += comb(Eu - 1, t - 1) * comb(Ev - 1, t - 1)
        for v, rv in words(t, Ev):
            yv = (((1 << Ev) - rv) * iv) % mv
            for u, ru, xu in us.get(rv % D, ()):
                numerator = (ru << H) + rv
                need(numerator % D == 0, "residue-indexed sum")
                sums += 1
                S = numerator // D
                if (S - yv) % (1 << H):
                    continue
                residue = ((S - yv) >> H) % mod
                if residue % mu != xu:
                    continue
                crt_hits += 1
                # residue is odd, so 0 never needs special handling.
                for x in range(residue, (S - 1) // (1 << H) + 1, mod):
                    y = S - (x << H)
                    need(x > 0 and y > 0 and x % 2 and y % 2, "positive odd start")
                    xs, ys = odd_orbit(x, u), odd_orbit(y, v)
                    P, Q, PP, QQ = x << H, y, xs[-1], ys[-1] << H
                    need(P + Q == PP + QQ == S, "sum closure")
                    positive += 1
                    rec = dict(t=t, a=a, H=H, S=S, u=u, v=v,
                               x=xs, y=ys, endpoints=[P, Q, PP, QQ],
                               reversal=(P - Q) * (PP - QQ) < 0,
                               exchange=PP == Q and QQ == P,
                               avoids_one=min(xs + ys) > 1)
                    paths.append(rec)
                    if rec['reversal']:
                        reversing.append(rec)
    return dict(t=t, a=a, pairs=tested, integral_sums=sums,
                crt_hits=crt_hits, positive_paths=positive,
                reversing=reversing, paths=paths)


def check_word_cells(data):
    total_paths = avoids_one = 0
    for t, a, pairs, sums, positive in data['seam_cells']:
        rec = cell(t, a)
        need((rec['pairs'], rec['integral_sums'], rec['positive_paths'])
             == (pairs, sums, positive), 'complete paired-word cell counts')
        need(not rec['reversing'], 'no reversal in the declared complete cells')
        total_paths += positive
        avoids_one += sum(p['avoids_one'] for p in rec['paths'])
    need((total_paths, avoids_one) == (12, 8), 'scope of the twelve positive paired paths')
