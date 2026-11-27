"""Integer-only lattice enumeration for the all-row floor and exact Q tests.

The box enumerator uses integer dual bounds and exact interval intersections.
Direct box comparisons and native-three/five checks test its coverage.
"""

from literal import output_path

import json
import random
from fractions import Fraction as F
from math import gcd
import kappa as old


def need(ok, why):
    if not ok:
        raise AssertionError(why)


def ceildiv(a, b):
    return -((-a) // b)


def box_points(m, X, B, amax=None):
    amax = B if amax is None else min(amax, B)
    if amax <= 0:
        return []
    if amax * (2 * B // m + 1) <= 4 * B * B // m + 64:
        out = []
        for a in range(1, amax + 1):
            residue = (-a * X) % m
            lo = ceildiv(-B - residue, m)
            hi = (B - residue) // m
            out.extend(
                (a, residue + k * m)
                for k in range(lo, hi + 1)
                if gcd(a, residue + k * m) == 1
            )
        return out
    u, w = old.gauss((1, -(X % m)), (0, m))
    det = u[0] * w[1] - u[1] * w[0]
    need(abs(det) == m, 'lattice determinant')
    if det < 0:
        w = (-w[0], -w[1])
    # c2=(u0*b-u1*a)/m, a in [1,amax], |b| <= B.
    c2max = (abs(u[0]) * B + abs(u[1]) * amax) // m
    out = []
    for c2 in range(-c2max, c2max + 1):
        low = high = None
        possible = True
        for coef, shift, lo, hi in (
            (u[0], c2 * w[0], 1, amax),
            (u[1], c2 * w[1], -B, B),
        ):
            if coef == 0:
                if not lo <= shift <= hi:
                    possible = False
                    break
                continue
            if coef > 0:
                ll, hh = ceildiv(lo - shift, coef), (hi - shift) // coef
            else:
                ll, hh = ceildiv(hi - shift, coef), (lo - shift) // coef
            low = ll if low is None else max(low, ll)
            high = hh if high is None else min(high, hh)
        if not possible or low > high:
            continue
        candidates = (
            range(low, high + 1) if c2 else (c for c in (-1, 1) if low <= c <= high)
        )
        for c1 in candidates:
            a, b = c1 * u[0] + c2 * w[0], c1 * u[1] + c2 * w[1]
            if gcd(a, b) == 1:
                out.append((a, b))
    return out


def enumeration_tests():
    rng = random.Random(20261029)
    for _ in range(400):
        B = rng.randrange(2, 160)
        amax = rng.randrange(1, B + 1)
        m = rng.randrange(1, 8 * B * B)
        X = rng.randrange(0, 8 * m + 1)
        brute = {
            (a, b)
            for a in range(1, amax + 1)
            for b in range(-B, B + 1)
            if gcd(a, b) == 1 and (a * X + b) % m == 0
        }
        fast = box_points(m, X, B, amax)
        need(set(fast) == brute, 'exact box equality to brute force')
        need(len(fast) == len(set(fast)), 'no lattice duplicates')
    return 400


def quality_tests():
    count = 0
    for p in (3, 5):
        for n in range(1, 32):
            for t, X, s, C in old.history(n, 15, p):
                for a in range(1, 9):
                    for b in range(-8, 9):
                        Z = a * X + b
                        if gcd(a, b) != 1 or Z == 0:
                            continue
                        Q, ray = old.quality(n, t, X, s, C, a, b, p)
                        beta, alpha = old.v(Z, 2), old.v(Z, p)
                        smooth = 2**beta * p ** min(s, alpha)
                        R = F(p**s, 2**t)
                        norm = a * R + abs(Z - a * n * R)
                        k = abs(Z) // smooth
                        need(
                            abs(Z) % smooth == 0 and k % 2 == 1,
                            'exact residual odd core',
                        )
                        need(Q == smooth / norm, 'complete source quality formula')
                        need(Q * k <= n, 'upper integer consumer')
                        B = max(a, abs(b))
                        if X > B:
                            need(Q * k >= F(X - B, X + B), 'lower core comparison')
                        count += 1
    return count


if __name__ == '__main__':
    report = dict(lattice_tests=enumeration_tests(), quality_tests=quality_tests())
    old.box_points = box_points
    cases = [
        (129999294555010143092735, [77, 78, 81, 82, 83, 84, 88, 96]),
        (4194303, [22, 25, 26, 28, 40, 45, 48]),
        (6631675, [92]),
    ]
    report['floors'] = []
    for n, cuts in cases:
        hs = old.history(n, max(cuts))
        for t in cuts:
            _, X, s, C = hs[t]
            box, two, count = old.kappa(n, t, X, s, C, Bmax=2**20)
            report['floors'].append(dict(n=n, t=t, X=X, box=box, two=two, found=count))
    output_path('exact_floor.json').write_text(
        json.dumps(report, default=str, indent=2) + '\n'
    )
    print(json.dumps(report))
