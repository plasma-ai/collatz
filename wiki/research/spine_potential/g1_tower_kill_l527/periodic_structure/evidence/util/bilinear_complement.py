"""First test of distinct-factor exact lifting after the square-lift obstruction.

The central low-height specialization fails primary precision. The general
coupled selector in (c,j) remains open; no cycle census is performed.
"""
from checks import check
import json
from pathlib import Path

def vp(n, p):
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k
count = 0
for e in range(2, 11):
    x = 1 << e
    for c in range(1, 129):
        for j in range(-4, 5):
            for s in (-1, 1):
                b = (2 * x + 1) * c - (s + 1) * (x + 1) + j * x * x
                C = c * b - 2 * s * c + s + 1 + s * j * (1 - x)
                if b <= 0 or C <= 0:
                    continue
                F1 = c * x * x - s * x + s
                F2 = b * x * x - s * x - s
                Fn = C * x ** 4 - s * x * x - 1
                R = j * x ** 4 - (s + 1) * x ** 3 + (s - 1) * x * x - 2 * s * x - 2 * s
                check(F1 * F2 == Fn, 'F1 * F2 == Fn')
                check(F2 - (2 * x + 1) * F1 == R, 'F2 - (2 * x + 1) * F1 == R')
                for q in (3, 5):
                    check(vp(Fn, q) == vp(F1, q) + vp(F2, q), 'vp(Fn, q) == vp(F1, q) + vp(F2, q)')
                    if R:
                        check(min(vp(F1, q), vp(F2, q)) <= vp(abs(R), q), 'min(vp(F1, q), vp(F2, q)) <= vp(abs(R), q)')
                count += 1
rows = []
for e in range(4, 65):
    x = 1 << e
    for q, s in [(3, 1), (3, -1), (5, 1)]:
        c = x // 2 + (1 if s == 1 else 0)
        b = x // 2 - (1 if s == 1 else 0)
        C = x * x // 4 + (-2 if s == 1 else 1)
        F1, F2 = (c * x * x - s * x + s, b * x * x - s * x - s)
        Fn = C * x ** 4 - s * x * x - 1
        check(F1 * F2 == Fn, 'F1 * F2 == Fn')
        check(F1 % q or F2 % q, 'F1 % q or F2 % q')
        check(0 < F1 < x ** 3 and 0 < F2 < x ** 3, '0 < F1 < x ** 3 and 0 < F2 < x ** 3')
        epsnew = -s
        eta = vp(C * (x * x + epsnew) - s, 2)
        check(eta in (0, 1), 'eta in (0, 1)')
        k = vp(x * x + epsnew, q)
        H = (1 << eta) * x ** 4
        check(q ** k < x, 'q ** k < x')
        check(q ** vp(Fn, q) < x ** 3 < H // q ** k, 'q ** vp(Fn, q) < x ** 3 < H // q ** k')
        if e in (4, 8, 16, 32, 64):
            rows.append({'q': q, 's': s, 'e': e, 'eta': eta, 'cut': k, 'valuation': vp(Fn, q)})
out = {'identity_cases': count, 'central_cases': 61 * 3, 'central_precision_examples': rows, 'scope': 'central j=-1 family only; general changing c,j selection remains open'}
critical = []
for e in range(4, 65):
    x = 1 << e
    c, b = (x + 2, 3 * x)
    C = 3 * x * x + 6 * x - 4
    F1, F2 = (c * x * x - x + 1, b * x * x - x - 1)
    Fn = C * x ** 4 - x * x - 1
    R = -2 * (x + 1) ** 2 * (x * x - x + 1)
    check(F1 * F2 == Fn, 'F1 * F2 == Fn')
    check(F2 - (2 * x + 1) * F1 == R, 'F2 - (2 * x + 1) * F1 == R')
    k = vp(x * x - 1, 3)
    check(3 ** k <= 3 * e, '3 ** k <= 3 * e')
    check(3 ** vp(abs(R), 3) <= 27 * e * e, '3 ** vp(abs(R), 3) <= 27 * e * e')
    check(3 ** vp(Fn, 3) <= 27 * e * e * max(F1, F2) < 81 * e * e * x ** 3, '3 ** vp(Fn, 3) <= 27 * e * e * max(F1, F2) < 81 * e * e * x ** 3')
    if e >= 22:
        check(x > 243 * e ** 3, 'x > 243 * e ** 3')
        check(3 ** vp(Fn, 3) < x ** 4 // 3 ** k, '3 ** vp(Fn, 3) < x ** 4 // 3 ** k')
    if e in (5, 7, 9, 21, 22, 27):
        critical.append({'e': e, 'vF1': vp(F1, 3), 'vF2': vp(F2, 3), 'vR': vp(abs(R), 3)})
check(2 ** 22 > 243 * 22 ** 3 and 2 * 22 ** 3 > 23 ** 3, '2 ** 22 > 243 * 22 ** 3 and 2 * 22 ** 3 > 23 ** 3')
out['critical_wrap'] = {'cases': 61, 'examples': critical, 'excluded_tail_e': 22}
out['scope'] = 'central j=-1 and j=-2 families only; general changing c,j selection remains open'
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out), flush=True)
