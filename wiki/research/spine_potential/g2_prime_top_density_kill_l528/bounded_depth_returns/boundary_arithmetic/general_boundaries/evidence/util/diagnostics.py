"""Targeted author checks of signed repair, primitive height, and formal words.

Inputs retain one complete signed fixture, three modular residual occurrences,
and nine separate integer controls. This is finite author evidence only.
"""

import itertools
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

from .core import affine, require, v2

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((HERE / 'assets' / name).read_text())


def target(T, O, E, d):
    cd = 3**d - 2 ** (d + 1)
    return -F(cd * E + 2 ** (T + d), cd * 3**O)


def primitive(theta):
    return theta.denominator, -theta.numerator


def signed_test():
    h = load('signed_fixture.json')
    a = h['a']
    Z = 7 * (3 ** (3 * a + 2) - 1) // 22
    require(Z.bit_length() == 194030, 'full seed bit length')
    z = Z
    word = tuple(map(int, h['word']))
    for i, d in enumerate(word):
        require(v2(z) == d, ('full departure', i))
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        require(v2(z) in (2, 3), ('full endpoint', i))
    d = v2(z)
    exit_z = (3**d * z + 2**d) // 2 ** (d + 1)
    require(v2(exit_z) == h['exit_depth'] and v2(exit_z) not in (2, 3), 'literal exit')
    deltas = []
    checks = []
    for row in h['switches']:
        i = row['index']
        T, O, E = affine(word[:i])
        old = target(T, O, E, row['old'])
        new = target(T, O, E, row['new'])
        oldp, newp = 1 + F(22, 7) * old, 1 + F(22, 7) * new
        delta = newp - oldp
        require(delta == F(*row['delta_power']), ('signed delta', i))
        deltas.append(delta)
        for key, theta, argument in (
            ('old_seed', old, Z),
            ('new_seed', new, Z),
            ('old_power', oldp, 3 ** (3 * a + 2)),
            ('new_power', newp, 3 ** (3 * a + 2)),
        ):
            A, B = primitive(theta)
            val = A * argument + B
            require([A, B] == row[key]['primitive'], ('primitive', i, key))
            require(
                val != 0 and v2(abs(val)) == row[key]['precision'],
                ('precision', i, key),
            )
            require(abs(A) + abs(B) == row[key]['l1_height'], ('height', i, key))
        checks.append(
            dict(
                index=i,
                delta=[delta.numerator, delta.denominator],
                seed_precision=row['new_seed']['precision'],
                seed_pair=row['new_seed']['primitive'],
                seed_height=row['new_seed']['l1_height'],
            )
        )
    T, O, E = affine(word)
    excess = F(E, 3**O)
    signed = sum(deltas, F(0))
    variation = sum(map(abs, deltas), F(0))
    require(signed == F(*h['bank'][-1]['signed']), 'signed bank')
    require(variation == F(*h['bank'][-1]['variation']), 'variation bank')
    require(variation <= F(144, 7) * excess, 'terminal bound')
    require(excess.denominator == 3**O, 'terminal denominator')

    require(signed == -F(6784, 6561), 'signed total')
    require(variation == F(115328, 6561), 'total variation')
    require(excess == F(50456, 59049), 'terminal offset')

    # Pull the last form all the way to the maximal root of this boundary.
    J, K = 4 * a + 3, 3 * a + 2
    root = (28 * 16**a - 8) // 11
    carry = (8 * 3**K - 28 * 16**a) // 11
    require(2**J * Z == 3**K * root + carry, 'complete past')
    A, B = h['switches'][-1]['new_seed']['primitive']
    AA, BB = A * 3**K, A * carry + B * 2**J
    content = math.gcd(AA, BB)
    AA, BB = AA // content, BB // content
    val = AA * root + BB
    require(val * content == 2**J * (A * Z + B), 'full root pullback')
    require(content == 1 and v2(val) == 163245, 'root primitive precision')
    require((abs(AA) + abs(BB)).bit_length() == 194049, 'root height cost')
    return dict(
        a=a,
        future_time=T,
        seed_bits=Z.bit_length(),
        switches=checks,
        signed=[signed.numerator, signed.denominator],
        variation=[variation.numerator, variation.denominator],
        terminal_offset=[excess.numerator, excess.denominator],
        root_pullback=dict(
            past_time=J,
            past_odd_count=K,
            root_bits=root.bit_length(),
            content=content,
            precision=v2(val),
            height_bits=(abs(AA) + abs(BB)).bit_length(),
        ),
    )


def modular_test():
    checked = []
    for row in load('lifts.json')['rows']:
        if row['scope'] != 'modular_prefix_only':
            continue
        a, p = row['a'], row['pullback']
        bits = p['modulus_bits']
        mod = 2**bits
        Zr = (7 * (pow(3, 3 * a + 2, 22 * mod) - 1) % (22 * mod)) // 22
        require(Zr == row['seed_residue'], 'modular seed')
        word = tuple(map(int, row['word']))
        z = Zr
        remaining = bits
        for i, d in enumerate(word):
            require(v2(z) == d, ('modular actual depth', a, i))
            z = (3**d * z + 2**d) // 2 ** (d + 1)
            remaining -= d + 1
            z %= 2**remaining
        require(v2(z) == row['terminal_depth'], 'modular terminal D')
        start, end = p['start'], p['end']
        t, o, Ep = affine(word[:start])
        Tw, Ow, Ew = affine(word[start:end])
        D = 3**Ow - 2**Tw
        A, B = D * 3**o, D * Ep + 2**t * Ew
        g = math.gcd(A, B)
        require([A, B] == p['raw'] and g == p['gcd'], 'full preceding prefix')
        A, B = A // g, B // g
        require([A, B] == p['primitive'] and A + B == p['height'], 'modular primitive')
        ev = (A * Zr + B) % mod
        require(ev != 0 and ev == p['evaluation_residue'], 'nonzero evaluation residue')
        require(v2(ev) == p['precision'] < bits, 'exact modular valuation')
        require(p['evaluation'] is None, 'no full evaluation claimed')
        checked.append(
            dict(
                a=a,
                word=row['word'],
                start=start,
                prefix_time=t,
                prefix_odd_count=o,
                prefix_carry=Ep,
                primitive=[A, B],
                content=g,
                height=A + B,
                precision=v2(ev),
                seed_bit_lower_bound=3 * a + 1,
                full_evaluation=None,
            )
        )
    require(len(checked) == 3, 'modular occurrence coverage')
    return checked


def fixture_controls():
    checked = []
    for hist in load('fixtures.json'):
        q, c, z = hist['q'], hist['c'], hist['z0']
        require(z == (q - 2) * hist['x0'] + c, 'control lattice')
        for i, d in enumerate(map(int, hist['word'])):
            require(v2(z) == d, 'fixture depth')
            num = q**d * z + c * 2**d
            require(num % 2 ** (d + 1) == 0, 'fixture integrality')
            z = num // 2 ** (d + 1)
            require(z == hist['states'][i + 1]['z'], 'fixture endpoint')
        require(v2(z) in (2, 3), 'fixture final D')
        for occ in hist['occurrences']:
            A, B = occ['primitive']
            val = A * hist['z0'] + B
            require(val == occ['evaluation'] and val != 0, 'fixture full evaluation')
            require(v2(abs(val)) == occ['precision'], 'fixture full precision')
        checked.append(
            dict(q=q, c=c, z0=hist['z0'], occurrences=len(hist['occurrences']))
        )
    require(
        len(checked) == 9 and sum(r['occurrences'] for r in checked) == 12,
        'control coverage',
    )
    return checked


def norm_and_tm():
    count = 0
    for n in range(1, 11):
        for w in itertools.product((2, 3), repeat=n):
            T, O, E = affine(w)
            require(math.gcd(3**O, E) == 1, 'primitive full segment')
            require(3**O > 2**T, 'supercritical height')
            count += 1
    bits = 512
    word = tuple(2 + (i.bit_count() % 2) for i in range(160))
    T, O, E = affine(word)
    require(T > bits, 'TM precision')
    r = -E * pow(3, -O, 2**bits) % 2**bits
    small_relations = []
    H = 64
    for A in range(-H, H + 1):
        for B in range(-H, H + 1):
            if A == B == 0:
                continue
            C = -(A * r * r + B * r) % 2**bits
            if C > 2 ** (bits - 1):
                C -= 2**bits
            if abs(C) <= H:
                small_relations.append((A, B, C))
    require(not small_relations, 'small formal TM algebraic relation')
    return dict(
        full_segment_checks=count,
        tm_bits=bits,
        tm_blocks=len(word),
        tm_polynomial_degree=2,
        tm_coefficient_bound=H,
        tm_small_relations=small_relations,
    )
