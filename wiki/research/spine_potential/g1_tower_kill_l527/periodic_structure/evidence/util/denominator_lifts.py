"""Counterexample tests for the denominator height argument; finite scope only."""
from checks import check
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
out = {'cases': 0, 'small_branch': 0, 'large_branch': 0, 'controls': {}}
for e in range(6, 15):
    x = 1 << e
    for D in range(1, min(64, x // 64) + 1):
        for v in sorted(set(range(1, 65)) | {max(1, x // (24 * D) + j) for j in (-1, 0, 1)}):
            for s in (-1, 1):
                for eps in (-1, 1):
                    F = 2 * v * x * x - s * x + s * eps
                    L = F * F // gcd(D, F * F)
                    w = s * (x * x + 1) * pow(2 * x ** 4, -1, L) % L
                    if w == 0:
                        w = L
                    newF = 2 * w * x ** 4 - s * (x * x + 1)
                    check(D * newF % (F * F) == 0, 'D * newF % (F * F) == 0')
                    G = D * newF // (F * F)
                    check(G > 0, 'G > 0')
                    g = -s - 2 * s * eps * x + (4 * v * eps - 4 * s) * x * x + (12 * v - 6 * s * eps) * x ** 3
                    check((G - D * g) % x ** 4 == 0, '(G - D * g) % x ** 4 == 0')
                    if s == 1:
                        check(G >= x - D, 'G >= x - D')
                    else:
                        check(G != D and G >= x + D, 'G != D and G >= x + D')
                    if 24 * D * v < x:
                        check(D * x ** 3 <= D * g < x ** 4, 'D * x ** 3 <= D * g < x ** 4')
                        check(G >= D * x ** 3, 'G >= D * x ** 3')
                        out['small_branch'] += 1
                    else:
                        out['large_branch'] += 1
                    check(w >= Fraction(v * v * G, 2 * D), 'w >= Fraction(v * v * G, 2 * D)')
                    check(2304 * D ** 3 * w >= x ** 3, '2304 * D ** 3 * w >= x ** 3')
                    out['cases'] += 1
for q in (3, 5):
    count = 0
    for e in range(2, 12):
        x = 1 << e
        for s in (-1, 1):
            for eps in (-1, 1):
                for v in range(1, 33):
                    F = 2 * v * x * x - s * x + s * eps
                    M, C = (1, F)
                    while C % q == 0:
                        M *= q
                        C //= q
                    for w in (1, 2, 3, s * (x * x + 1) * pow(2 * x ** 4, -1, M * M) % (M * M) or M * M):
                        newF = 2 * w * x ** 4 - s * (x * x + 1)
                        J = F * F // gcd(F * F, newF)
                        check((J % q != 0) == (newF % (M * M) == 0), '(J % q != 0) == (newF % (M * M) == 0)')
                        check(C * C * newF % (F * F) == 0 if newF % (M * M) == 0 else C * C * newF % (F * F) != 0, 'C * C * newF % (F * F) == 0 if newF % (M * M) == 0 else C * C * newF % (F * F) != 0')
                        count += 1
    out['controls'][str(q)] = count
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out), flush=True)
