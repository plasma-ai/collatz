"""Ordinary zero sources, projected carry controls and finite radius exclusions for L10129.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical finite coverage. No output file is written.
"""
from tools import Checker, evidence_parser
evidence_parser('Ordinary zero sources, projected carry controls and finite radius exclusions for L10129.').parse_args()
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

rows = []
for j in range(6):
    exits, zero_edges = ({}, [])
    for word in product((422, 423), repeat=2 * j + 1):
        rho, modulus = context(word)
        require(0 < rho < modulus, '0 < rho < modulus')
        z, count = (rho, 0)
        while v2(z) in (422, 423) and count < j + 8:
            if count <= j:
                require(v2(z) == word[j + count], 'v2(z) == word[j + count]')
            z = step(z)
            count += 1
        exits[count] = exits.get(count, 0) + 1
        for new in (422, 423):
            nr, nm = context(word[1:] + (new,))
            difference = step(rho) - nr
            carry = F(difference, nm)
            if carry.denominator == 1 and carry >= 0:
                zero_edges.append({'word': ''.join((str(s - 422) for s in word)), 'new': new - 422, 'next_carry': str(carry)})
    row = {'radius': j, 'windows': 2 ** (2 * j + 1), 'survival_counts': exits, 'zero_edges': zero_edges}
    rows.append(row)

from collections import Counter, defaultdict
from fractions import Fraction
N = 11839660693375499763094865902530833059878748532867040171455559530
rows, witnesses = ([], {})
for j, J in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5)):
    groups = defaultdict(list)
    signs, survival, fine_edges = (Counter(), Counter(), 0)
    for fine in product((422, 423), repeat=2 * J + 1):
        z, fine_modulus = context(fine)
        require(0 < z < fine_modulus, '0 < z < fine_modulus')
        edge = fine[J - j:J + j + 2]
        rho, modulus = context(edge[:-1])
        next_rho, next_modulus = context(edge[1:])
        h, rem = divmod(z - rho, modulus)
        next_z = step(z)
        next_h, next_rem = divmod(next_z - next_rho, next_modulus)
        require(rem == next_rem == 0 and h >= 0 and (next_h >= 0), 'rem == next_rem == 0 and h >= 0 and (next_h >= 0)')
        c = Fraction((3 ** (edge[j] - 156) * rho + 2 ** edge[j] * (K - next_rho)) * 2 ** edge[-1], 2 ** edge[j] * next_modulus)
        require(c.denominator == 1, 'c.denominator == 1')
        require(2 ** edge[-1] * next_h == 3 ** (edge[0] - 156) * h + c, '2 ** edge[-1] * next_h == 3 ** (edge[0] - 156) * h + c')
        raw_u, urem = divmod((z >> 17) - N, 3 ** 82)
        require(z % 2 ** 17 == urem == 0 and raw_u > 0 and (raw_u % 243 == 2), 'z % 2 ** 17 == urem == 0 and raw_u > 0 and (raw_u % 243 == 2)')
        sign = (next_h > h) - (next_h < h)
        signs[sign] += 1
        if sign not in witnesses:
            witnesses[sign] = {'coarse_radius': j, 'fine_radius': J, 'fine_word': ''.join((str(s - 422) for s in fine)), 'coarse_edge': ''.join((str(s - 422) for s in edge)), 'z': str(z), 'next_z': str(next_z), 'h': str(h), 'next_h': str(next_h), 'c': str(c)}
        current = z
        for s in fine[J:]:
            require(v2(current) == s, 'v2(current) == s')
            current = step(current)
        survival[v2(current)] += 1
        for new in (422, 423):
            nr, nm = context(fine[1:] + (new,))
            fine_carry = Fraction(next_z - nr, nm)
            fine_edges += fine_carry.denominator == 1 and fine_carry >= 0
        groups[edge].append(z)
    require(len(groups) == 2 ** (2 * j + 2), 'len(groups) == 2 ** (2 * j + 2)')
    expected = 2 ** (2 * J - 2 * j - 1)
    require(all((len(values) == len(set(values)) == expected for values in groups.values())), 'all((len(values) == len(set(values)) == expected for values in groups.values()))')
    require(fine_edges == 0, 'fine_edges == 0')
    row = {'coarse_radius': j, 'fine_radius': J, 'coarse_edges': len(groups), 'sources_per_edge': expected, 'source_bits_min': min((z.bit_length() for values in groups.values() for z in values)), 'source_bits_max': max((z.bit_length() for values in groups.values() for z in values)), 'coarse_carry_signs': dict(signs), 'first_unspecified_valuation': dict(survival), 'full_fine_edges': fine_edges}
    rows.append(row)

r0, m0 = context((422,))
r1, m1 = context((422, 422, 422))
t, rem = divmod(r1 - r0, m0)
require(rem == 0 and t > 0 and (t.bit_length() == 844), 'rem == 0 and t > 0 and (t.bit_length() == 844)')

raise SystemExit(CHECKER.finish())
