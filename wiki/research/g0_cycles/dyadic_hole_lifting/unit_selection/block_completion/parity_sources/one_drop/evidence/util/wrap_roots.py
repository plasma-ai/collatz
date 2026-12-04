"""Exact local tests of the proposed wrap gcd statement.

Tests positive affine arcs with one formal large exponent.  Realized
relative heights come from a large rational starting value at every limiting
mantissa interval of the three endpoints.  These are local tests, not a claim
that every tested arc extends to the UOD source law.
"""
from obligations import require
import itertools
import json
import random
from collections import Counter
from pathlib import Path
import gmpy2 as g

def fl2(q):
    a, b = (q.numerator, q.denominator)
    e = a.bit_length() - b.bit_length()
    return e - (a < b << e if e >= 0 else a << -e < b)

def p2(e):
    return g.mpq(2) ** e

def is_power2(q):
    if q <= 0:
        return False
    a, b = (q.numerator, q.denominator)
    return not (a & a - 1 or b & b - 1)

def affine(w):
    p, c = (g.mpq(1), g.mpq(0))
    for e in w:
        p = 3 * p / (1 << e)
        c = (3 * c + 1) / (1 << e)
    return (p, c)

def run():
    rng = random.Random(24723)
    jobs = []
    for L in range(2, 9):
        for small in itertools.product((1, 3), repeat=L - 1):
            for cut in range(L):
                w = list(small[:cut]) + [128] + list(small[cut:])
                for j in range(1, L):
                    jobs.append((w, cut, j))
    for _ in range(12000):
        L = rng.randrange(9, 81)
        cut = rng.randrange(L)
        w = [rng.choice((1, 3)) for _ in range(L)]
        w[cut] = 128
        jobs.append((w, cut, rng.randrange(1, L)))
    counts, roots = (Counter(), Counter())
    bad, degenerate, unrestricted = ([], [], [])
    Q = g.mpz(1) << 128
    for w, cut, j in jobs:
        L = len(w)
        pp, bb = (g.mpq(1), g.mpq(0))
        maps = {0: (pp, bb, g.mpq(0), False)}
        after = False
        cc = g.mpq(0)
        for t, e in enumerate(w):
            if t == cut:
                pp, bb, cc, after = (3 * pp, 3 * bb + 1, g.mpq(0), True)
            elif after:
                pp, bb, cc = (3 * pp / (1 << e), 3 * bb / (1 << e), (3 * cc + 1) / (1 << e))
            else:
                pp, bb = (3 * pp / (1 << e), (3 * bb + 1) / (1 << e))
            if t + 1 in (j, L):
                maps[t + 1] = (pp, bb, cc, after)
        if j <= cut:
            p, b, _, _ = maps[j]
            zP, zB, zC, _ = maps[L]
            d0 = (p - 1) * zB - b * zP
            d1 = (p - 1) * zC + b
        else:
            p, b, c, _ = maps[j]
            r, d = affine(w[j:])
            d0 = (1 - r) * b + p * d
            d1 = (1 - r) * c - d
        counts['arcs'] += 1
        if not d1:
            if not d0 and len(degenerate) < 10:
                degenerate.append(dict(word=w, j=j))
            counts['constant_determinant'] += 1
            continue
        root = -d0 / d1
        if not root:
            counts['zero_root'] += 1
            continue
        if len(unrestricted) < 30:
            if j <= cut:
                p = maps[j][0]
                z = maps[L][0] / root
                ratio = (z - 1) / (p - 1)
                for d in range(-2 * L, 2 * L + 1):
                    if not d:
                        continue
                    b = p2(d)
                    c = (1 + (b - 1) * ratio) / root
                    if is_power2(c):
                        unrestricted.append(dict(word=w, j=j, root=str(root), weights=[1, str(b), str(c) + '*Q']))
                        break
            else:
                p = maps[j][0] / root
                z = maps[L][0] / root
                for d in range(-2 * L, 2 * L + 1):
                    if not d:
                        continue
                    ratio = p2(d)
                    denominator = root * (1 + (1 - p) / (z - p) * (ratio - 1))
                    if not denominator:
                        continue
                    b = 1 / denominator
                    if is_power2(b):
                        unrestricted.append(dict(word=w, j=j, root=str(root), weights=[1, str(b) + '*Q', str(b * ratio) + '*Q']))
                        break
        cuts = {g.mpq(1), g.mpq(2)}
        for t in (0, j, L):
            a, _, _, _ = maps[t]
            s = p2(fl2(a) + 1) / a
            if 1 < s < 2:
                cuts.add(s)
        cuts = sorted(cuts)
        for left, right in zip(cuts, cuts[1:]):
            X = p2(300) * (left + right) / 2
            heights = []
            polys = []
            slopes = []
            for t in (0, j, L):
                a, b, c, post = maps[t]
                value = (a * X + b) / Q + c if post else a * X + b
                h = fl2(value)
                heights.append(h)
                polys.append(p2(-h - 128) * root if post else p2(-h))
                slopes.append(a / root if post else a)
            A, B, C = polys
            coeffs = (B - C, C - A, A - B)
            if not any(coeffs):
                counts['coefficient_content_root'] += 1
                continue
            if sum((a * b for a, b in zip(coeffs, slopes))) == 0:
                counts['noncontent_common_root'] += 1
                roots[str(root)] += 1
                if len(bad) < 30:
                    bad.append(dict(word=w, j=j, heights=heights, root=str(root), formal_weights=list(map(str, polys)), slopes=list(map(str, slopes))))
    result = dict(counts=dict(counts), common_roots=dict(roots), witnesses=bad, degenerate=degenerate, unrestricted=unrestricted)
    (Path(__file__).resolve().parents[1] / 'output' / 'wrap_roots.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))
if __name__ == '__main__':
    run()
