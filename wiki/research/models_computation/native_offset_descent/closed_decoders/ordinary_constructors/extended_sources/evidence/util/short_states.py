"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F
from itertools import combinations

from .checks import require


def run():

    def affine(w):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
        return (a, b)

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    def iv(f):
        return (1 / f[0], -f[1] / f[0])

    def at(f, x):
        return f[0] * x + f[1]

    def comps(E, n):
        for c in combinations(range(1, E), n - 1):
            a = (0,) + c + (E,)
            yield tuple((a[i + 1] - a[i] for i in range(n)))

    def strip6(d):
        for p in (2, 3):
            while d % p == 0:
                d //= p
        return d

    def decode(N, n, E):
        if N.denominator != 1:
            return
        N = int(N)
        out = []
        S = 0
        for k in range(n, 1, -1):
            t = N - 3 ** (k - 1)
            if t <= 0:
                return
            a = (t & -t).bit_length() - 1
            if a < 1:
                return
            out.append(a)
            S += a
            N = t >> a
        if N != 1 or E <= S:
            return
        return tuple(out + [E - S])

    def prods(w, H):
        out = []
        a, b = H
        for e in w:
            a, b = (3 * a, 3 * b + 1)
            out.append((a, b))
            a, b = (a / 2**e, b / 2**e)
        return out

    rows = []
    for e in (2, 3, 4, 5, 6, 7, 8):
        B = (1, 2, e)
        FB = affine(B)
        FA = affine((1, 2))
        FBA = co(FB, FA)
        found = []
        for h0, neutral in ((-5, (1, 2)), (-7, (2, 1))):
            for word in comps(e + 6, 5):
                FW = affine(word)
                lam = (at(FW, h0) - h0) / (at(FBA, -5) + 5)
                if lam <= 0:
                    continue
                H = (lam, 5 * lam + h0)
                if strip6(lam.denominator) != 1:
                    continue
                for k in range(1, 5):
                    entry, ex = (word[:k], word[k:])
                    G = co(co(iv(FB), H), affine(entry))
                    FC = co(co(iv(G), FB), G)
                    loop = decode(FC[1] * 2 ** (e + 3), 3, e + 3)
                    if not loop:
                        continue
                    require(
                        co(G, affine(loop)) == co(FB, G),
                        'co(G, affine(loop)) == co(FB, G)',
                    )
                    require(
                        co(G, affine(ex)) == co(FA, H), 'co(G, affine(ex)) == co(FA, H)'
                    )
                    terms = prods(entry + loop, H) + prods(entry + ex, H)
                    if any((a >= F(9, 2) for a, b in terms)):
                        continue
                    cutoff = max(((b - F(5, 2)) / (F(9, 2) - a) for a, b in terms))
                    np = prods(neutral, H)
                    endterms = [co(iv(FA), p) for p in np]
                    if any((a >= F(9, 2) for a, b in endterms)):
                        continue
                    cut2 = max(((b - F(5, 2)) / (F(9, 2) - a) for a, b in endterms))
                    row = {
                        'e': e,
                        'h0': h0,
                        'lambda': str(lam),
                        'H': list(map(str, H)),
                        'G': list(map(str, G)),
                        'entry': entry,
                        'loop': loop,
                        'exit': ex,
                        'cutoff': str(max(cutoff, cut2)),
                    }
                    found.append(row)
                    rows.append(row)

    require(not any(row['e'] == 3 for row in rows), 'no e=3 short-design solution')
    require(
        all(any(row['e'] == e for row in rows) for e in (4, 5, 6)),
        'short-design controls e=4,5,6',
    )
