"""Exact controls for the gap from original sources to companion domains.

All lifts are finite controls. No lift is asserted to be one infinite seed.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
from util.binary_carry_controls import literal

P, Q, D = 243, 128, 115
A, B, H = 44329, 73769, 14720


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def crt(a, m, b, n):
    need(gcd(m, n) == 1, 'coprime CRT inputs')
    return a + m * ((b - a) * pow(m, -1, n) % n), m * n


def prefix_residue(word):
    modulus = Q ** len(word)
    r = (
        D
        * sum(int(bit) * Q**i * pow(P, -i - 1, modulus) for i, bit in enumerate(word))
        % modulus
    )
    return r, modulus


def legal_prefix(y, length):
    word = []
    for i in range(length):
        a, s = divmod(y, Q)
        if s not in (0, 1):
            return ''.join(word), y, s
        word.append(str(s))
        y = P * a + s
    return ''.join(word), y, None


def guarded_bad_lift(k):
    # At the next 01, the input is legal but the 001/110 grammar fails.
    word = '001' * k + '01'
    r, modulus = prefix_residue(word)
    r, modulus = crt(r, modulus, 107, D)
    y, modulus = crt(r, modulus, pow(2, -1, B), B)
    if y < 107:
        y += modulus
    need((2 * y - 1) % B == 0 and y % D == 107, 'complete source guard')
    need((A * y + H) % B == 0, 'ordinary integer companion')
    yp = (A * y + H) // B
    need(107 <= yp < y and yp % D == 107, 'strict same-class descent')
    actual, _, bad = legal_prefix(y, len(word))
    need(actual == word and bad is None, 'actual input prefix')
    actual_out, endpoint, bad = legal_prefix(yp, len(word))
    need(
        actual_out == '010' * k + '0' and bad not in (None, 0, 1),
        'companion exits at the prescribed next input bit',
    )
    native_in = literal(y, word)
    native_out = literal(yp, actual_out)
    need(y < B * D * Q ** len(word), 'canonical finite source price')
    return {
        'k': k,
        'input': word,
        'output_before_exit': actual_out,
        'y': y,
        'companion': yp,
        'source_modulus': modulus,
        'source_bits': y.bit_length(),
        'output_bad_residue': bad,
        'output_endpoint': endpoint,
        'native_input': native_in,
        'native_output': native_out,
    }


def prefix_values(p, q, n):
    rho = F(q, p)
    return [
        (bits, (1 - rho) * sum(int(b) * rho**i for i, b in enumerate(bits)))
        for bits in product((0, 1), repeat=n)
    ]


def difference_test(p, q, n):
    values = prefix_values(p, q, n)
    counts = Counter()
    patterns = {}
    for a, x in values:
        for b, y in values:
            delta = tuple(u - v for u, v in zip(a, b))
            diff = x - y
            need(
                diff not in patterns or patterns[diff] == delta,
                'unique signed expansion',
            )
            patterns[diff] = delta
            counts[diff] += 1
    need(len(patterns) == 3**n, 'all signed digit patterns are distinct')
    for value, delta in patterns.items():
        need(counts[value] == 2 ** delta.count(0), 'free coordinates count')
        if value:
            need(value.denominator != 1, 'nonzero finite signed sum is nonintegral')
    modulus = q**n
    residues = [
        x.numerator * pow(x.denominator, -1, modulus) % modulus for _, x in values
    ]
    overlap_one = sum((x - 1) % modulus in residues for x in residues)
    need(overlap_one == 1, 'translation by one has one surviving cylinder')
    return {
        'P': p,
        'Q': q,
        'n': n,
        'signed_values': len(patterns),
        'translation_one_prefix_overlap': overlap_one,
    }


def disjunctive_repeat_test():
    prefix = ''
    rows = []
    for n in range(1, 8):
        all_words = [''.join(b) for b in product('01', repeat=n)]
        w = prefix + ''.join(all_words)
        prefix = w + w
        need(all(b in prefix for b in all_words), 'all finite n-words occur')
        need(prefix[: len(w)] == prefix[len(w) :], 'linear-distance exact repeat')
        rows.append(
            {
                'order': n,
                'repeat_length': len(w),
                'repeat_positions': [0, len(w)],
                'prefix_length': len(prefix),
                'all_words_of_order_present': len(all_words),
            }
        )
    return rows


def repeat_constraint_rank(start, gap, length):
    # The input code is 001 for bit 0 and 110 for bit 1. A repeated
    # substring imposes affine equations on independent block bits.
    edges = []
    offsets = (0, 0, 1)
    for j in range(length):
        i, k = start + j, start + gap + j
        edges.append((i // 3, k // 3, offsets[i % 3] ^ offsets[k % 3]))
    nodes = sorted({x for u, v, _ in edges for x in (u, v)})
    parent = {x: x for x in nodes}
    parity = dict.fromkeys(nodes, 0)

    def find(x):
        if parent[x] != x:
            old = parent[x]
            parent[x], p = find(old)
            parity[x] ^= p
        return parent[x], parity[x]

    rank = 0
    for u, v, rhs in edges:
        ru, pu = find(u)
        rv, pv = find(v)
        if ru == rv:
            if pu ^ pv != rhs:
                return None  # impossible repeat
        else:
            parent[ru] = rv
            parity[ru] = pu ^ pv ^ rhs
            rank += 1
    return rank


def coded_repeat_test():
    cases = 0
    impossible = 0
    worst = None
    for length in range(3, 61):
        for start in range(3):
            for gap in range(1, 2 * length + 1):
                rank = repeat_constraint_rank(start, gap, length)
                cases += 1
                if rank is None:
                    impossible += 1
                    continue
                floor = length // 3 - 1
                need(rank >= floor, 'exponential repeat probability bound')
                margin = rank - floor
                if worst is None or margin < worst['margin']:
                    worst = {
                        'start_mod_3': start,
                        'gap': gap,
                        'length': length,
                        'rank': rank,
                        'margin': margin,
                    }
    return {
        'cases': cases,
        'inconsistent_cases': impossible,
        'least_rank_margin': worst,
    }


def run():
    rho = F(Q, P)
    r = F(Q, P + Q)  # U_2((01)^infinity), also its real value.
    need(r == (1 - rho) * rho / (1 - rho**2), 'periodic rational point')
    need(2 * r - r == r, 'one-point affine witness')
    output = {
        'guarded_bad_lifts': [guarded_bad_lift(k) for k in (0, 1, 2, 4, 8, 16, 32)],
        'signed_difference_tests': [
            difference_test(p, q, n)
            for p, q in ((5, 4), (243, 128), (3125, 128))
            for n in range(1, 7)
        ],
        'single_rational_point': {
            'point': str(r),
            'map': '2z-r',
            'slope_v2': 1,
            'cylinder_valuation_step': 7,
        },
        'disjunctive_repetition': disjunctive_repeat_test(),
        'coded_repeat_rank': coded_repeat_test(),
    }
    return output
