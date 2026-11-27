"""Separate arithmetic validation of every retained nested-exponent cylinder.

No decoder or constructor helper is imported. The proof reducing all h in a
class to the displayed residue is in the guarded-run-interchange proof; this checks every finite
identity used by that reduction and each compiled input row.
"""
from paths import OUT, ASSETS
import json
from fractions import Fraction as F
from pathlib import Path

def affine(word):
    A = F(1)
    B = F(0)
    a = b = 0
    for ch in word:
        if ch == 'o':
            A *= F(3, 2)
            B *= F(3, 2)
            a += 1
            b += 1
        elif ch == 'u':
            A *= F(3, 4)
            B = (3 * B + 1) / 4
            a += 1
            b += 2
        elif ch == 'p':
            A /= 4
            B = (B + 1) / 4
            b += 2
        else:
            raise ValueError(ch)
    return (A, B, a, b)

def check(ok, message):
    if not ok:
        raise ValueError(message)
p = OUT
data = json.loads((p / 'power_exponent_cover_16.json').read_text())
D = data['binary_depth']
M = 2 ** D
period = data['period']
alpha = data['alpha']
check(D == 16 and period == 16384, 'domain')
check(pow(3, period, M) == 1, 'period')
h0 = D - 2
check((pow(9, 2 ** h0, 2 ** (h0 + 3 + D)) - 1) // 2 ** (h0 + 3) % M == alpha, 'cofactor')
paid = set()
for row in data['certificates']:
    h = row['h']
    B = row['B']
    W = row['D_word']
    par = row['offset']
    check(h not in paid and 0 <= h < period, 'duplicate/range')
    paid.add(h)
    actual = (pow(3, h + 1, M) * alpha - 1) % M
    cost = 0
    for ch in B:
        literal = 'o' if actual % 2 else 'u' if actual % 4 == 0 else 'p'
        check(ch == literal, 'binary guard')
        actual = (3 * actual + 1) // 2 if ch == 'o' else 3 * actual // 4 if ch == 'u' else (actual - 2) // 4
        cost += 1 if ch == 'o' else 2
    check(cost <= D, 'precision')
    AB, BB, aB, bB = affine(B)
    AW, BW, aW, bW = affine(W)
    AC, BC, aC, bC = affine(par['C'])
    d = aB - aW
    t = par['t']
    s = d - t
    check(BB == BW and bB == bW, 'constant match')
    check(-2 * AC + BC == -F(3) ** t * F(2) ** (d - t - 2), 'coefficient match')
    da = aC - t
    db = bC + d - t - 2
    ell = (da + 1) // 2
    ratio = F(2) ** (db - 3 * ell) * F(3) ** (2 * ell - da)
    check(ratio == F(row['ratio']) and ratio < 1, 'price')
    check(14 + 1 + s >= 0 and 2 ** 14 >= max(1, ell), 'uniform run and reserve bounds')
    check(row['h_min'] <= 14, 'global safe lower bound')
missing = set(data['missing_classes'])
check(paid.isdisjoint(missing) and paid | missing == set(range(period)), 'partition')
check(len(paid) == 8859 and len(missing) == 7525, 'counts')
check(all((h in paid for h in range(0, period, 2))), 'even classes')
check(43 in paid, 'displayed repaired class')
check((9 ** 128 - 1) // 2 ** 10 % 512 == 61, 'base cofactor mod512')
check(pow(3, 128, 512) == 1 and (pow(3, 44, 512) * 61 - 1) % 512 == 236, 'nested class43')
out = dict(checked_cylinders=len(paid), missing=len(missing), safe_h_min=14, nested_h_class='43 mod128', global_coverage=False)
(p / 'verify_power_cover.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
