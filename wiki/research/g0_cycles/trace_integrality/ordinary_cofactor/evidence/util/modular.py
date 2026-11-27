"""Test the proposed finite-2-adic shortcut without an integer size box."""
from fractions import Fraction
from pathlib import Path
import json
from monotone import setup
P = Path(__file__).resolve().parents[1] / 'output'
b = 272927
states = [2266993, 3536953, 5441893, 8299303, 6292709, 9575527, 7249877, 11011279, 8326691, 3156625, 4871401, 7443565, 11301811, 4272295, 3272453, 5045143, 3852089, 5914597, 9008359, 6824501, 10373215, 7848143, 5954339]
word = [1, 1, 1, 2, 1, 2, 1, 2, 3, 1, 1, 1, 3, 2, 1, 2, 1, 1, 2, 1, 2, 2, 3]
K, A = (len(states), sum(word))
if not (K, A) == (23, 37):
    raise ArithmeticError('Failed obligation: (K, A) == (23, 37)')
M = max(states)
hs = []
for x in states:
    h = 0
    while x << h + 1 <= M:
        h += 1
    hs.append(h)
vs = [e + hs[i] - hs[(i + 1) % K] for i, e in enumerate(word)]
zs = [Fraction(x << h, b) for x, h in zip(states, hs)]
start = min(range(K), key=zs.__getitem__)
zs, hs, vs = [xs[start:] + xs[:start] for xs in (zs, hs, vs)]
expected_v, lo, hi = setup(K, A)
if not (vs == expected_v and max(hs) <= 2):
    raise ArithmeticError('Failed obligation: vs == expected_v and max(hs) <= 2')
if not sum((h > 0 for h in hs)) == 9:
    raise ArithmeticError('Failed obligation: sum((h > 0 for h in hs)) == 9')
if not (M < 8 * min(states) and min(states) > b):
    raise ArithmeticError('Failed obligation: M < 8 * min(states) and min(states) > b')
if not all((3 * zs[i] + (1 << hs[i]) == (1 << vs[i]) * zs[(i + 1) % K] for i in range(K))):
    raise ArithmeticError('Failed obligation: all((3 * zs[i] + (1 << hs[i]) == (1 << vs[i]) * zs[(i + 1) % K] for i in range(K)))')
if not any((z.denominator > 1 for z in zs)):
    raise ArithmeticError('Failed obligation: any((z.denominator > 1 for z in zs))')
checks = []
for p in [3, 4, 8, 16, 32, 64, 128]:
    mod = 1 << p + 2
    residues = [z.numerator * pow(z.denominator, -1, mod) % mod for z in zs]
    if not all(((r & -r).bit_length() - 1 == h for r, h in zip(residues, hs))):
        raise ArithmeticError('Failed obligation: all(((r & -r).bit_length() - 1 == h for r, h in zip(residues, hs)))')
    if not all(((3 * residues[i] + (1 << hs[i]) - (1 << vs[i]) * residues[(i + 1) % K]) % mod == 0 for i in range(K))):
        raise ArithmeticError('Failed obligation: all(((3 * residues[i] + (1 << hs[i]) - (1 << vs[i]) * residues[(i + 1) % K]) % mod == 0 for i in range(K)))')
    if not all(((3 * residues[i] + (1 << hs[i]) >> vs[i]) % (1 << p) == residues[(i + 1) % K] % (1 << p) for i in range(K))):
        raise ArithmeticError('Failed obligation: all(((3 * residues[i] + (1 << hs[i]) >> vs[i]) % (1 << p) == residues[(i + 1) % K] % (1 << p) for i in range(K)))')
    checks.append(dict(precision=p, common_modulus=mod, rows_satisfied=K, residues_outside_integer_box=sum((not a <= r <= c for a, r, c in zip(lo, residues, hi)))))
out = dict(K=K, A=A, denominator=b, q=9, lifts=[[z.numerator, z.denominator] for z in zs], heights=hs, mechanical_word=vs, checks=checks)
(P / 'modular.json').write_text(json.dumps(out, indent=2) + '\n')
print('compatible rational unit-forcing rows at all listed precisions:', checks)
