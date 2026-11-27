"""Adversarial exact tests for either-factor, either-parity denominator height.

The proof, not this finite grid, supplies the unbounded statement. The explicit
negative-three polynomial counterexample tests the necessary old bit filter.
"""
from checks import check
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
count = 0
branches = {'small': 0, 'large': 0}

def v2(n):
    return (n & -n).bit_length() - 1
for e in range(6, 15):
    x = 1 << e
    for D in range(1, min(64, x // 64) + 1):
        for c in sorted(set(range(1, 129)) | {max(1, x // (12 * D) + j) for j in (-1, 0, 1)}):
            for s in (-1, 1):
                for eps in (-1, 1):
                    if v2(c * (x + eps) - s) > 1:
                        continue
                    check(c >= 2 or s * eps == -1, 'c >= 2 or s * eps == -1')
                    F = c * x * x - s * x + s * eps
                    L = F * F // gcd(D, F * F)
                    for epsp in (-1, 1):
                        cp = s * (x * x - epsp) * pow(x ** 4, -1, L) % L or L
                        Fn = cp * x ** 4 - s * x * x + s * epsp
                        check(D * Fn % (F * F) == 0, 'D * Fn % (F * F) == 0')
                        G = D * Fn // (F * F)
                        g = s * epsp + 2 * s * epsp * eps * x + (s * (3 * epsp - 1) - 2 * c * epsp * eps) * x * x + (s * eps * (4 * epsp - 2) - 6 * c * epsp) * x ** 3
                        check((G - D * g) % x ** 4 == 0, '(G - D * g) % x ** 4 == 0')
                        check(G >= x - D if s * epsp == -1 else G >= x + D, 'G >= x - D if s * epsp == -1 else G >= x + D')
                        if 12 * D * c < x:
                            if epsp == -1:
                                check(D * x ** 3 <= D * g < Fraction(3, 4) * x ** 4, 'D * x ** 3 <= D * g < Fraction(3, 4) * x ** 4')
                            else:
                                check(-Fraction(3, 4) * x ** 4 < D * g < 0, '-Fraction(3, 4) * x ** 4 < D * g < 0')
                            check(G >= D * x ** 3, 'G >= D * x ** 3')
                            branches['small'] += 1
                        else:
                            branches['large'] += 1
                        check(cp >= Fraction(c * c * G, 4 * D), 'cp >= Fraction(c * c * G, 4 * D)')
                        check(1152 * D ** 3 * cp >= x ** 3, '1152 * D ** 3 * cp >= x ** 3')
                        count += 1
x = 1 << 12
F = x * x + x + 1
G = 2 * x * x - 2 * x + 1
cp = 2 * x * x + 2 * x + 3
check(G * F * F == cp * x ** 4 + x * x + 1, 'G * F * F == cp * x ** 4 + x * x + 1')
check(1152 * cp < x ** 3, '1152 * cp < x ** 3')
check(v2(x - 1 + 1) == 12, 'v2(x - 1 + 1) == 12')
check(3 * 9721 * 5 ** 14 < 2 ** 48, '3 * 9721 * 5 ** 14 < 2 ** 48')
check(2 ** 256 > 2 ** 48 * 256 ** 15, '2 ** 256 > 2 ** 48 * 256 ** 15')
check(2 * 256 ** 15 > 257 ** 15, '2 * 256 ** 15 > 257 ** 15')
out = {'cases': count, 'branches': branches, 'missing_bit_counterexample': {'s': -1, 'eps': -1, 'eps_new': -1, 'x': x, 'c': 1, 'D': 1, 'G': G, 'c_new': cp, 'old_bit': 12}}
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out), flush=True)
