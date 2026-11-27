from paths import HERE
from checks import require as need
"""Exact polynomial-tree and two-completion controls; finite scope only."""
import math, json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

def out(n):
    need(n > 0, 'n > 0')
    n //= n & -n
    while n % 3 == 0:
        n //= 3
    return n

def tree_rows(xs):

    @lru_cache(None)
    def trees(mask):
        if mask & mask - 1 == 0:
            return (mask,)
        first = mask & -mask
        a = mask - 1 & mask
        ans = []
        while a:
            b = mask ^ a
            if b and a & first:
                ans.extend(((ta, tb) for ta in trees(a) for tb in trees(b)))
            a = a - 1 & mask
        return tuple(ans)

    def evaluate(t):
        if isinstance(t, int):
            return (xs[t.bit_length() - 1], 1, 1, 1, [])
        x, Hx, Vx, Gx, px = evaluate(t[0])
        y, Hy, Vy, Gy, py = evaluate(t[1])
        g = math.gcd(x, y)
        og = out(g)
        H = Hx * Hy * ((x + y) // g)
        V = Vx * Vy * (out(x) // og) * (out(y) // og)
        return (x + y, H, V, Gx * Gy * og, px + py + [out(x + y)])
    return [(t, evaluate(t)) for t in trees((1 << len(xs)) - 1)]
need(3 ** 306 < 1 << 485, '3 ** 306 < 1 << 485')
need(Fraction(99, 100) - Fraction(3, 5) * Fraction(485, 306) - Fraction(39, 1000) == Fraction(1, 51000), 'Fraction(99, 100) - Fraction(3, 5) * Fraction(485, 306) - Fraction(39, 1000) == Fraction(1, 51000)')
records = []
for j in range(8):
    k = 24 + 162 * j
    z = 1 << k
    need(z % 243 == 10, 'z % 243 == 10')
    m1 = (z - 1) // 9
    m2 = (z * z - z - 9) // 81
    c = 16 * m2 - 9
    need(9 * m1 + 1 == z and 9 * m2 + 1 == z * m1 and (9 + c == 16 * m2), '9 * m1 + 1 == z and 9 * m2 + 1 == z * m1 and (9 + c == 16 * m2)')
    need(math.gcd(m1 * m2 * c, 6) == 1, 'math.gcd(m1 * m2 * c, 6) == 1')
    xs = [729, 16 * z * z - 16 * z - 873, 144, 16 * z]
    need(xs[1] == 81 * c and sum(xs) == 16 * z * z, 'xs[1] == 81 * c and sum(xs) == 16 * z * z')
    L = math.prod((out(x) for x in xs))
    need(L == c, 'L == c')
    rows = tree_rows(xs)
    need(len(rows) == 15, 'len(rows) == 15')
    for tree, (X, H, V, G, subs) in rows:
        need(H * L == X * V * G, 'H * L == X * V * G')
        need(G <= 529137, 'G <= 529137')
        need(math.prod(subs[:-1]) * L == V * G * G, 'math.prod(subs[:-1]) * L == V * G * G')
        need(any((81 * t >= z for t in subs[:-1])), 'any((81 * t >= z for t in subs[:-1]))')
        need(V * 81 * 529137 ** 2 >= L * z, 'V * 81 * 529137 ** 2 >= L * z')
    lookup = dict(((str(t), r) for t, r in rows))
    t = (((1, 4), 2), 8)
    X, H, V, G, _ = lookup[str(t)]
    g = math.gcd(97, z - 1)
    need(G == g and V * 9 * g * g == L * 97 * (z - 1), 'G == g and V * 9 * g * g == L * 97 * (z - 1)')
    best = min(rows, key=lambda tr: Fraction(tr[1][1] * tr[1][2] ** 100, 1))
    _, (_, Hb, Vb, Gb, _) = best
    N = 2 * k + 4
    records.append(dict(k=k, trees=len(rows), J_over_k=(math.log2(Vb) - math.log2(L)) / k, weighted_over_N=(math.log2(Hb) / 100 + math.log2(Vb) - math.log2(L)) / N))
m = 1
N = 0
u = Fraction(1)
S = Fraction(0)
for i in range(40):
    K = i + 2
    D = K
    mod = 1 << K + 1
    r = ((1 << K) - pow(3, K, mod) * m) % mod
    need(r % 2 == 1, 'r % 2 == 1')
    if r % 3 == 0:
        r += mod
    C = r + 3 * mod
    need(6 * (1 << K) < C < 10 * (1 << K), '6 * (1 << K) < C < 10 * (1 << K)')
    n, rem = divmod(3 ** D * m + C, 1 << K)
    need(rem == 0 and math.gcd(n * C, 6) == 1, 'rem == 0 and math.gcd(n * C, 6) == 1')
    S += Fraction(C * (1 << N), 3 ** (N + K))
    N += K
    u = Fraction((1 << N) * n, 3 ** N)
    need(u == 1 + S and u < 21, 'u == 1 + S and u < 21')
    need(n * (1 << N) < 21 * 3 ** N, 'n * (1 << N) < 21 * 3 ** N')
    need(C ** 1000 > 1 << 951 * K, 'C ** 1000 > 1 << 951 * K')
    m = n
report = dict(tree_checks=records, two_completion_control=dict(edges=40, N=N, u_lt_21=True), normalization_slack='1/51000 from 3^306<2^485')
(HERE / 'exact_controls.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report), flush=True)
