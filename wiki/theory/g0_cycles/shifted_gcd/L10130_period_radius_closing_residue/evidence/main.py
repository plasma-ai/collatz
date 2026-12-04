"""Complete period-radius identities and exact closing residues for L10130.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical finite coverage. No output file is written.
"""
from tools import Checker, evidence_parser
evidence_parser('Complete period-radius identities and exact closing residues for L10130.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
K = 1551848006402113504948370330097145984603738386486617026684794267558205
A = 3 ** 266

@lru_cache(None)
def cls2(future):
    r, exponent = (1 << future[-1], future[-1] + 1)
    for s in reversed(future[:-1]):
        r = (r - K) * pow(3, -(s - 156), 1 << exponent) % (1 << exponent) << s
        exponent += s
    return (r, 1 << exponent)

@lru_cache(None)
def cls3(past):
    r, modulus = (K % A, A)
    for s in past:
        modulus *= 3 ** (s - 156)
        r = (K + 3 ** (s - 156) * r * pow(2, -s, modulus)) % modulus
    return (r, modulus)

@lru_cache(None)
def context(word):
    j = len(word) // 2
    r2, m2 = cls2(word[j:])
    r3, m3 = cls3(word[:j])
    return (r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3)

def v2(z):
    require(z > 0, 'z > 0')
    return (z & -z).bit_length() - 1

def step(z):
    s = v2(z)
    require(s in (422, 423), 's in (422, 423)')
    return 3 ** (s - 156) * (z >> s) + K

from fractions import Fraction
from math import gcd
a, b = (3 ** 266, 2 ** 422)

def closure(word):
    P, Q, S = (1, 1, 0)
    for bit in word:
        ai, bi = (3 ** (266 + bit), 2 ** (422 + bit))
        S = ai * S + bi * Q
        P *= ai
        Q *= bi
    return (P, Q, S)

def cyclic_context(word, i):
    j = len(word) - 1
    return tuple((422 + word[(i + k) % len(word)] for k in range(-j, j + 1)))
margin = Fraction(3 * K * b, 2 * a * (b - a))
require(0 < margin < Fraction(1, 2 ** 189), '0 < margin < Fraction(1, 2 ** 189)')
rows, phases = ([], 0)
words = [(0,), (0, 0, 0, 1, 1), (0,) * 21 + (1, 1), (0, 0, 1, 1, 0, 1, 1), (0, 1, 0, 1, 1, 0, 1, 0), (0,) * 7 + (1,) * 4]
words += [w for m in range(2, 7) for w in product((0, 1), repeat=m) if w == min((w[i:] + w[:i] for i in range(m))) and (not any((m % d == 0 and w == w[:d] * (m // d) for d in range(1, m))))]
for word in dict.fromkeys(words):
    P, Q, S = closure(word)
    D = Q - P
    if D <= 0:
        continue
    q_values, c_signs, gcd_values = (set(), set(), set())
    for i in range(len(word)):
        rotated = word[i:] + word[:i]
        Pi, Qi, Si = closure(rotated)
        require((Pi, Qi) == (P, Q), '(Pi, Qi) == (P, Q)')
        rho, M = context(cyclic_context(word, i))
        require(M == 2 * P * Q // 3 ** word[i], 'M == 2 * P * Q // 3 ** word[i]')
        require(3 ** word[i] * M == 2 * P * Q, '3 ** word[i] * M == 2 * P * Q')
        require(Fraction(Si, P * Q) < Fraction(b, a ** len(word) * (b - a)), 'Fraction(Si, P * Q) < Fraction(b, a ** len(word) * (b - a))')
        require(K * Si * 2 ** 189 < M, 'K * Si * 2 ** 189 < M')
        z = Fraction(K * Si, D)
        p, q = (z.numerator, z.denominator)
        require(0 < p < M and gcd(q, M) == 1, '0 < p < M and gcd(q, M) == 1')
        k, rem = divmod(q * rho - p, M)
        require(rem == 0 and 0 <= k < q and (gcd(k, q) == 1), 'rem == 0 and 0 <= k < q and (gcd(k, q) == 1)')
        g = gcd(D, K * Si)
        C, rem = divmod(K * Si - D * rho, M)
        require(rem == 0 and C == -g * k, 'rem == 0 and C == -g * k')
        require(-D < C <= 0, '-D < C <= 0')
        R = -K * Si * pow(M, -1, D) % D
        require(C == -R and rho == (K * Si + M * R) // D, 'C == -R and rho == (K * Si + M * R) // D')
        require((C == 0) == (q == 1) == (D == g), '(C == 0) == (q == 1) == (D == g)')
        require(gcd(D, C) == g, 'gcd(D, C) == g')
        q_values.add(q)
        gcd_values.add(g)
        c_signs.add((C > 0) - (C < 0))
        phases += 1
    require(len(q_values) == len(gcd_values) == 1, 'len(q_values) == len(gcd_values) == 1')
    row = {'word': ''.join(map(str, word)), 'period': len(word), 'D_bits': D.bit_length(), 'reduced_denominator_bits': q.bit_length(), 'gcd_bits': g.bit_length(), 'C_signs': sorted(c_signs), 'all_period_radius_identities': True}
    rows.append(row)
changed_K = b - a
P, Q, S = closure((0,))
D = Q - P
M = 2 * a * b
rho = b
require(changed_K * S - D * rho == 0, 'changed_K * S - D * rho == 0')
require(0 < changed_K * S < M, '0 < changed_K * S < M')
require(Fraction(a, b) * rho + changed_K == rho, 'Fraction(a, b) * rho + changed_K == rho')
require(rho % (2 * b) == b and (rho - changed_K) % a == 0, 'rho % (2 * b) == b and (rho - changed_K) % a == 0')
result = {'constant_margin_below_two_minus_189': True, 'complete_words': len(rows), 'phases': phases, 'rows': rows, 'changed_offset_control': {'offset': str(changed_K), 'ordinary_phase': str(b), 'C': 0, 'raw_numerator_below_modulus': True}}

raise SystemExit(CHECKER.finish())
