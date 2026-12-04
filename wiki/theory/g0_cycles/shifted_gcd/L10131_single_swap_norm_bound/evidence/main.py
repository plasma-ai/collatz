"""Sparse word norm bounds and selected-root quotient coordinates for L10131.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical finite coverage. No output file is written.
"""
from tools import Checker, evidence_parser
evidence_parser('Sparse word norm bounds and selected-root quotient coordinates for L10131.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from math import gcd
import json
from pathlib import Path
from sympy import Poly, Symbol, resultant
X = Symbol('X')

def core(word):
    m, n = (len(word), sum(word))
    count, coeff, ds = (0, [], [])
    for j in range(m):
        if j:
            count += word[-j]
        coeff.append(2 ** (n - count) * 3 ** count)
        ds.append(m * count - n * j)
    f = Poly(sum((c * X ** j for j, c in enumerate(coeff))), X)
    h = Poly(2 ** n - 3 ** n * X ** m, X)
    norm = abs(int(resultant(f, h, X)))
    require(norm, 'norm')
    v2, v3 = (m * n - max(ds), n * (m - 1) + min(ds))
    require(norm % (2 ** v2 * 3 ** v3) == 0, 'norm % (2 ** v2 * 3 ** v3) == 0')
    raw = norm // (2 ** v2 * 3 ** v3)
    require(gcd(raw, 6) == 1, 'gcd(raw, 6) == 1')
    return raw
mechanical, perturbed, examples = (0, 0, [])
for m, n in ((5, 2), (7, 3), (11, 7), (17, 11), (23, 15), (29, 19)):
    require(gcd(m, n) == 1, 'gcd(m, n) == 1')
    word = tuple(((j + 1) * n // m - j * n // m for j in range(m)))
    require(core(word) == 1, 'core(word) == 1')
    mechanical += 1
    for j in range(m - 1):
        if word[j] == word[j + 1]:
            continue
        changed = list(word)
        changed[j], changed[j + 1] = (changed[j + 1], changed[j])
        value = core(changed)
        require(value < 12 ** m, 'value < 12 ** m')
        perturbed += 1
        if value > 1 and len(examples) < 8:
            examples.append({'word': ''.join(map(str, changed)), 'core': str(value)})
require(2 ** 844 > 2 ** 230 * 521 * 534 ** 14 * 12 ** 2, '2 ** 844 > 2 ** 230 * 521 * 534 ** 14 * 12 ** 2')
require(2 ** 422 * 2 ** 14 > 12 * 3 ** 14, '2 ** 422 * 2 ** 14 > 12 * 3 ** 14')
result = dict(mechanical_checks=mechanical, adjacent_swap_checks=perturbed, examples=examples, symbolic_norm_bound='R*<12^m', all_m_size_comparison='qualified by the L328 input of L10122')

import json
from pathlib import Path
a, b = (3 ** 266, 2 ** 422)

def bezout(m, n):
    old_r, r, old_u, u, old_v, v = (m, n, 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_u, u = (u, old_u - q * u)
        old_v, v = (v, old_v - q * v)
    require(old_r == 1 and m * old_u + n * old_v == 1, 'old_r == 1 and m * old_u + n * old_v == 1')
    return (old_u, old_v)
rows = []
for m, n in ((5, 2), (7, 3), (11, 7), (23, 15), (29, 19)):
    d = b ** m * 2 ** n - a ** m * 3 ** n
    require(d > 0, 'd > 0')
    x, y = (a * pow(b, -1, d) % d, 3 * pow(2, -1, d) % d)
    u, v = bezout(m, n)
    t = pow(y, u, d) * pow(x, -v, d) % d
    require(pow(t, m, d) == y, 'pow(t, m, d) == y')
    require(pow(t, n, d) == pow(x, -1, d), 'pow(t, n, d) == pow(x, -1, d)')
    require((2 ** 156 - pow(y, 266, d) * pow(t, n, d)) % d == 0, '(2 ** 156 - pow(y, 266, d) * pow(t, n, d)) % d == 0')
    rows.append(dict(m=m, n=n, divisor_bits=d.bit_length(), U=u, V=v))

raise SystemExit(CHECKER.finish())
