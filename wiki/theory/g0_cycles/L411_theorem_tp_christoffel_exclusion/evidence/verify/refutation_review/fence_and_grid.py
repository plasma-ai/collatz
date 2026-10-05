"""(a) Is the |D(u)D(v)| >= 2 clause inert?  Enumerate every same-sign Farey-adjacent
pair of lower Christoffel words (trivial words admitted) with |D(u)D(v)| = 1, and test
the gcd bound on u^m v^n for m, n <= 40 (mediant route) plus the interval/orbit reduction.
(b) Structure of the author's quick grid: how many distinct words, how many distinct
rotation classes, whether the |du dv| < 2 branch ever fires, and how many pairs.
(c) Very unbalanced exponents on the pairs with the largest |x_u - x_v| in the small grid.
"""
from fractions import Fraction
from math import gcd, floor, ceil
import importlib.util, sys

def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))
def rho_D(w):
    n = len(w); b = sum(w); rho = 0
    for k in range(n):
        if w[k]:
            rho += 3 ** sum(w[k + 1:]) * 2 ** k
    return rho, 2 ** n - 3 ** b
def x_mediant(u, v, m, n):
    ru, Du = rho_D(u); rv, Dv = rho_D(v)
    A = 2 ** (m * len(u)); B = 3 ** (m * sum(u)); C = 2 ** (n * len(v)); E = 3 ** (n * sum(v))
    P = A * (C - E); Q = E * (A - B)
    return (Fraction(ru, Du) * Q + Fraction(rv, Dv) * P) / (P + Q), P + Q
def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
def periodic(y):
    x = y; word = []; seen = {y}
    while True:
        word.append(x % 2); x = T(x)
        if x == y: return tuple(word)
        if x in seen: return None
        seen.add(x)

print("=== (a) pairs excluded by |D(u)D(v)| >= 2 ===")
slopes = [(0, 1), (1, 0)] + [(p, q) for p in range(1, 30) for q in range(1, 30) if gcd(p, q) == 1]
for (p1, q1) in slopes:
    for (p2, q2) in slopes:
        if (p1, q1) >= (p2, q2) or abs(p1 * q2 - p2 * q1) != 1: continue
        u, v = christoffel(p1, q1), christoffel(p2, q2)
        _, Du = rho_D(u); _, Dv = rho_D(v)
        if Du * Dv > 0 and abs(Du * Dv) < 2:
            ints = 0
            for m in range(1, 41):
                for n in range(1, 41):
                    x, D = x_mediant(u, v, m, n)
                    if x.denominator == 1: ints += 1
            xu = Fraction(*rho_D(u)); xv = Fraction(*rho_D(v))
            lo, hi = min(xu, xv), max(xu, xv)
            per = [(y, ''.join(map(str, periodic(y)))) for y in range(floor(lo) + 1, ceil(hi)) if periodic(y)]
            print(f"pair u={''.join(map(str,u))} ({p1}/{q1}, D={Du}) v={''.join(map(str,v))} ({p2}/{q2}, D={Dv}): "
                  f"integer x(u^m v^n) for m,n<=40: {ints}; interval ({lo},{hi}) periodic integers: {per}")

print("=== (b) author's quick grid structure ===")
spec = importlib.util.spec_from_file_location("am", sys.argv[1]); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
pmax, qmax, emax = 13, 8, 3
sl = [(p, q) for q in range(1, qmax + 1) for p in range(1, pmax + 1) if gcd(p, q) == 1]
words = set(); classes = set(); pairs_ordered = 0; fires_lt2 = 0; cases = 0
def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))
for p1, q1 in sl:
    for p2, q2 in sl:
        if (p1, q1) == (p2, q2) or abs(p1 * q2 - p2 * q1) != 1: continue
        u = M.christoffel(p1, q1); v = M.christoffel(p2, q2)
        _, du = M.rho_d(u, 1); _, dv = M.rho_d(v, 1)
        if du * dv <= 0: continue
        if abs(du * dv) < 2: fires_lt2 += 1; continue
        pairs_ordered += 1
        for m in range(1, emax + 1):
            for n in range(1, emax + 1):
                w = u * m + v * n; words.add(w); classes.add(canon(w)); cases += 2
print(f"ordered pairs passing filters: {pairs_ordered} (unordered {pairs_ordered//2}); |du dv|<2 branch fired: {fires_lt2}")
print(f"cases counted by program: {cases}; distinct words: {len(words)}; distinct rotation classes: {len(classes)}")

print("=== (c) very unbalanced exponents ===")
sl2 = [(p, q) for p in range(1, 22) for q in range(1, 14) if gcd(p, q) == 1]
worst = []
for (p1, q1) in sl2:
    for (p2, q2) in sl2:
        if (p1, q1) >= (p2, q2) or abs(p1 * q2 - p2 * q1) != 1: continue
        u, v = christoffel(p1, q1), christoffel(p2, q2)
        ru, Du = rho_D(u); rv, Dv = rho_D(v)
        if Du * Dv <= 0: continue
        worst.append((abs(Fraction(ru, Du) - Fraction(rv, Dv)), (p1, q1, p2, q2)))
worst.sort(reverse=True)
print("pairs with widest |x_u - x_v| in the full grid:", [(float(a), b) for a, b in worst[:5]])
bad = 0; tested = 0
for _, (p1, q1, p2, q2) in worst[:12]:
    u, v = christoffel(p1, q1), christoffel(p2, q2)
    for m, n in [(1, k) for k in range(1, 301)] + [(k, 1) for k in range(1, 301)] + [(k, k) for k in range(1, 121)] + [(2, k) for k in range(1, 151)] + [(k, 2) for k in range(1, 151)]:
        x, D = x_mediant(u, v, m, n); tested += 1
        if x.denominator == 1: bad += 1; print("COUNTEREXAMPLE", (p1, q1, p2, q2, m, n))
print(f"unbalanced-exponent cases tested on the 12 widest pairs: {tested}; integer x found: {bad}")
