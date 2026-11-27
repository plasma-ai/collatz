"""Exact verification of cycle identities, controls, and failed repairs."""
from .support import require
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
from .rotation_defect import data, rots, strip
from .rounding_test import graph

def oddpart(n):
    return n // (n & -n)
out = {}
edges = 0
for u, es in graph(1, 20000).items():
    if u % 2 == 0:
        continue
    n = 2 * u - 1
    a = 3 * n + 1
    f = (a & -a).bit_length() - 1
    m = a >> f
    expected = {(m >> j, f + j) for j in range(1, m.bit_length()) if (m >> j) % 2}
    actual = {(2 * v - 1, k + 1) for v, k, _ in es}
    require(actual == expected, 'press_checks: actual == expected')
    if not es:
        b = (3 * u - 1).bit_length() - 1
        require(b % 2 == 1 and 3 * u - 1 == 2 ** b, 'press_checks: b % 2 == 1 and 3 * u - 1 == 2 ** b')
    edges += len(es)
out['ordinary_successor_prefix_edges'] = edges
prefixes = []
for N in (1, 2, 3, 5, 10, 30, 100):
    c = 1215 * pow(512, -N, 217) % 217
    if c % 2:
        c += 217
    while c % 5 == 0:
        c += 434
    u0 = (c * 512 ** N - 1215) // 217
    require(217 * u0 + 1215 == c * 512 ** N and u0 > 0 and u0 % 5, 'press_checks: 217 * u0 + 1215 == c * 512 ** N and u0 > 0 and u0 % 5')
    u = u0
    first = []
    for j in range(N):
        require(u % 1024 == 169, 'growing family starts an exact odd return')
        v = (3 * u + 5) // 16
        require(16 * v == 3 * u + 5 and v % 32 == 0, 'press_checks: 16 * v == 3 * u + 5 and v % 32 == 0')
        path = [u, v]
        for _ in range(5):
            require(v % 2 == 0, 'press_checks: v % 2 == 0')
            v = 3 * v // 2
            path.append(v)
        require(v == (729 * u + 1215) // 512 and v > u and v % 2 == 1, 'press_checks: v == (729 * u + 1215) // 512 and v > u')
        for a, b, e in zip(path, path[1:], (4, 1, 1, 1, 1, 1)):
            na, nb = (14 * a - 5, 14 * b - 5)
            require(na > 5 and nb > 5 and na % 2 and nb % 2, 'press_checks: na > 5 and nb > 5 and na % 2 and nb % 2')
            require(gcd(na, 5) == gcd(nb, 5) == 1, 'press_checks: gcd(na, 5) == gcd(nb, 5) == 1')
            require(3 * na + 5 == 2 ** e * nb, 'press_checks: 3 * na + 5 == 2 ** e * nb')
        if j == 0:
            first = path
        u = v
    require(217 * u + 1215 == c * 729 ** N, 'press_checks: 217 * u + 1215 == c * 729 ** N')
    prefixes.append(dict(N=N, c=c, start=u0, end=u, first_return=first if N <= 3 else None))
out['growing_shared_ratio_prefixes'] = prefixes
w = (1, 3, 1, 1, 1, 3)
mid = (1, 1, 3, 1, 1, 3)
z = (1, 1, 1, 3, 1, 3)
D, H, T, tau = data(w)
Tmid = data(mid)[2]
Tz = data(z)[2]
require(z in rots(w), 'press_checks: z in rots(w)')
require((D, H, T, tau, Tmid, Tz) == (295, 2, 290, 5, 236, 200), 'press_checks: (D, H, T, tau, Tmid, Tz) == (295, 2, 290, 5, 236, 200)')
require((T - Tmid, Tmid - Tz) == (54, 36), 'press_checks: (T - Tmid, Tmid - Tz) == (54, 36)')
require(T - Tz == 2 * 3 ** 2 * 5, 'press_checks: T - Tz == 2 * 3 ** 2 * 5')
require(54 % 5 and 36 % 5 and ((54 + 36) % 5 == 0), 'press_checks: 54 % 5 and 36 % 5 and ((54 + 36) % 5 == 0)')
out['separated_swap_failure'] = dict(word=w, rotation=z, T=(T, Tmid, Tz), tau=tau, local_window_defect=5)
w = (1, 3, 1, 3, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 3, 1, 3, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 1, 3, 3, 1, 3, 1, 1)
D, H, T, tau = data(w)
M = 2 ** H - 1
Ts = [data(v)[2] for v in rots(w)]
Cs = [2 * M * t - D for t in Ts]
require((len(w), sum(w), H, D, tau) == (41, 65, 2, 420491770248316829, 1), 'press_checks: (len(w), sum(w), H, D, tau) == (41, 65, 2, 420491770248316829, 1)')
require(min(Cs) > D, 'press_checks: min(Cs) > D')
require(all((gcd(c, D) == 1 and c % 2 for c in Cs)), 'press_checks: all((gcd(c, D) == 1 and c % 2 for c in Cs))')
for i, e in enumerate(w):
    require(3 * Cs[i] + D == 2 ** e * Cs[(i + 1) % len(w)], 'press_checks: 3 * Cs[i] + D == 2 ** e * Cs[(i + 1) % len(w)]')
gg = 0
for c in Cs:
    gg = gcd(gg, c + D)
require(gg == 6, 'press_checks: gg == 6')
best = min(((strip(Ts[i] - Ts[j]), i, j) for i, j in combinations(range(len(w)), 2)))
require(best[0] == 141403349055077137, 'press_checks: best[0] == 141403349055077137')
require(M * best[0] > D, 'press_checks: M * best[0] > D')
require(min(map(strip, Ts)) == best[0], 'press_checks: min(map(strip, Ts)) == best[0]')
require(len(set(Cs)) == 41, 'press_checks: len(set(Cs)) == 41')
j = next((j for j in range(len(w)) if w[j] == 1 and w[(j + 1) % len(w)] == H + 1))
A, B, C = (Ts[(j + k) % len(w)] for k in range(3))
dd = (B - A, C - B)
require(gcd(abs(dd[0]), abs(dd[1])) == tau, 'press_checks: gcd(abs(dd[0]), abs(dd[1])) == tau')
require(gcd(strip(dd[0]), strip(dd[1])) == tau, 'press_checks: gcd(strip(dd[0]), strip(dd[1])) == tau')
transport_checks = 0
for i, j in combinations(range(len(w)), 2):
    if w[i] > w[j]:
        i, j = (j, i)
    a, b = (w[i], w[j])
    sh = (2 ** (b - a) - 1) // M
    require(2 ** (b - a) - 1 == M * sh, 'press_checks: 2 ** (b - a) - 1 == M * sh')
    require(2 ** b * (Ts[(i + 1) % len(w)] - Ts[(j + 1) % len(w)]) == 3 * (2 ** (b - a) * Ts[i] - Ts[j]) - D * sh, 'press_checks: 2 ** b * (Ts[(i + 1) % len(w)] - Ts[(j + 1) % len(w)]) == 3 * (2 ** (b - a) * Ts[i] - Ts[j]) - D * sh')
    if a == b:
        require(strip(Ts[(i + 1) % len(w)] - Ts[(j + 1) % len(w)]) == strip(Ts[i] - Ts[j]), 'press_checks: strip(Ts[(i + 1) % len(w)] - Ts[(j + 1) % len(w)]) == strip(Ts[i] - Ts[j])')
    transport_checks += 1
out['pair_transport_checks'] = transport_checks
blocks = []
ones = 0
start = next((i for i in range(len(w)) if w[i] > 1))
for e in rots(w)[(start + 1) % len(w)]:
    if e == 1:
        ones += 1
    else:
        blocks.append(ones + 1)
        ones = 0
require(sum(blocks) == len(w), 'press_checks: sum(blocks) == len(w)')
out['one_difference_counterexample'] = dict(word=w, block_lengths=blocks, D=D, H=H, tau=tau, minimum_numerator=min(Cs), denominator=D, G=gg, min_stripped_difference=best[0], minimizing_phases=best[1:], failed_bound_ratio=str(F(M * best[0], D)), triple=(A, B, C), two_differences=dd, stripped_two_differences=(strip(dd[0]), strip(dd[1])))
w = (1, 3, 1, 1, 5, 1, 1, 1, 5, 1, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 3, 1, 3, 1, 1, 1, 1, 5, 1, 1, 1)
D, H, T, tau = data(w)
M = 2 ** H - 1
Ts = [data(v)[2] for v in rots(w)]
Cs = [2 * M * t - D for t in Ts]
require((len(w), sum(w), H, D, tau) == (41, 65, 2, 420491770248316829, 1), 'press_checks: (len(w), sum(w), H, D, tau) == (41, 65, 2, 420491770248316829, 1)')
require(min(Cs) > D and len(set(Cs)) == 41, 'press_checks: min(Cs) > D and len(set(Cs)) == 41')
for i, e in enumerate(w):
    require(gcd(Cs[i], D) == 1 and Cs[i] % 2, 'press_checks: gcd(Cs[i], D) == 1 and Cs[i] % 2')
    require(3 * Cs[i] + D == 2 ** e * Cs[(i + 1) % len(w)], 'press_checks: 3 * Cs[i] + D == 2 ** e * Cs[(i + 1) % len(w)]')
cc = set(map(strip, Ts))
best = min(min(cc), min((strip(x - y) for x, y in combinations(cc, 2))))
raw = min((strip(x - y) for x, y in combinations(Ts, 2)))
require(best == 141020520918489197 and M * best > D, 'press_checks: best == 141020520918489197 and M * best > D')
require(raw == 30050451933363223 and M * raw < D, 'press_checks: raw == 30050451933363223 and M * raw < D')
out['normalized_core_pair_counterexample'] = dict(word=w, D=D, H=H, tau=tau, normalized_certificate=best, raw_certificate=raw, minimum_numerator=min(Cs), normalized_recipe_fails=True, combined_recipe_fails=False)
out['controls'] = []
for w in ((1, 1, 3), (1, 1, 1, 1, 4), (1, 1, 1, 4), (2,)):
    D, H, T, tau = data(w)
    require(tau == 1, 'press_checks: tau == 1')
    out['controls'].append(dict(word=w, D=D, H=H, tau=tau, rho=str(F(2 ** H - 1, D))))
require(2 ** 7 - 5 ** 3 == 3 < 15, 'press_checks: 2 ** 7 - 5 ** 3 == 3 < 15')
out['multiplier_five'] = dict(word=(1, 1, 5), D=3, M=15, tau=1, rho=5)
print(json.dumps(out, indent=2))
