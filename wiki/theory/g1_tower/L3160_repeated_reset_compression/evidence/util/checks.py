"""Exact first tests for compressing constant-depth reset blocks.

The finite identities do not prove Evertse's theorem or an all-H1 supplier.
Run under the campaign memory wrapper. Only standard-library arithmetic.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from util.harness import ck


def v2(n):
    ck(n, 'exact identity: n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def realizer(d0, blocks):
    """One positive bank realizes all specified resets, with exact odd banks."""
    depths = [d0] + [d for d, length in blocks for _ in range(length)]
    exponent = carry = clock = 0
    for left, right in zip(depths, depths[1:]):
        carry = 3**left * carry + 2**clock
        exponent += left
        clock += right + 1
    modulus = 2 ** (clock + 1)
    bank = (2**clock - carry) * pow(3**exponent, -1, modulus) % modulus
    ck(bank > 0 and bank % 2, 'exact identity: bank > 0 and bank % 2')
    banks = [bank]
    for left, right in zip(depths, depths[1:]):
        numerator = 3**left * banks[-1] + 1
        ck(v2(numerator) == right + 1, 'exact identity: v2(numerator) == right + 1')
        banks.append(numerator // 2 ** (right + 1))
    return (depths, banks)


def compressed(y0, blocks, multiplier=3, offset=1):
    """Exit coordinate y=multiplier**d*m, one-even-gap reset blocks."""
    ratios = [F(multiplier**d, 2 ** (d + 1)) for d, _ in blocks]
    fixed_offsets = [offset * ratio / (ratio - 1) for ratio in ratios]
    powers = [ratio**length for ratio, (_, length) in zip(ratios, blocks)]
    direct = F(y0)
    for ratio, (_, length) in zip(ratios, blocks):
        for _ in range(length):
            direct = ratio * (direct + offset)
    terms = [(F(y0) + fixed_offsets[0]) * prod(powers)]
    for j in range(len(blocks) - 1):
        terms.append((fixed_offsets[j + 1] - fixed_offsets[j]) * prod(powers[j + 1 :]))
    terms.append(-fixed_offsets[-1])
    ck(sum(terms) == direct, 'exact identity: sum(terms) == direct')
    denominator = prod((multiplier**d - 2 ** (d + 1) for d, _ in blocks))
    clock = sum(((d + 1) * length for d, length in blocks))
    coordinates = [term * denominator * 2**clock for term in terms]
    ck(
        all((term.denominator == 1 for term in coordinates)),
        'exact identity: all((term.denominator == 1 for term in coordinates))',
    )
    coordinates = [int(term) for term in coordinates]
    ck(
        sum(coordinates) == denominator * 2**clock * direct,
        'exact identity: sum(coordinates) == denominator * 2 ** clock * direct',
    )
    return (direct, coordinates)


def outside(n):
    n = abs(n)
    if not n:
        return 0
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n


def run():
    checks = 0
    for count in range(1, 5):
        for lengths in product(range(1, 4), repeat=count):
            blocks = list(zip(range(2, count + 2), lengths))
            depths, banks = realizer(2, blocks)
            y0 = 9 * banks[0]
            endpoint, coordinates = compressed(y0, blocks)
            ck(
                endpoint == 3 ** depths[-1] * banks[-1],
                'exact identity: endpoint == 3 ** depths[-1] * banks[-1]',
            )
            ck(coordinates[0] > 0, 'exact identity: coordinates[0] > 0')
            ck(
                all((term < 0 for term in coordinates[1:])),
                'exact identity: all((term < 0 for term in coordinates[1:]))',
            )
            ck(sum(coordinates) > 0, 'exact identity: sum(coordinates) > 0')
            for mask in range(1, 1 << len(coordinates)):
                ck(
                    sum((x for j, x in enumerate(coordinates) if mask >> j & 1)) != 0,
                    'exact identity: sum((x for j, x in enumerate(coordinates) if mask >> j & 1)) != 0',
                )
                checks += 1
            clock = sum(((d + 1) * length for d, length in blocks))
            ck(
                v2(sum(coordinates)) == clock,
                'exact identity: v2(sum(coordinates)) == clock',
            )
            checks += 1
    for depth in range(2, 9):
        for length in range(1, 9):
            _, banks = realizer(depth, [(depth, length)])
            a, b = (3**depth, 2 ** (depth + 1))
            residual = (a - b) * banks[0] + 1
            ck(residual % b**length == 0, 'exact identity: residual % b ** length == 0')
            ck(
                (a - b) * banks[0] >= b**length - 1,
                'exact identity: (a - b) * banks[0] >= b ** length - 1',
            )
            checks += 1
    for multiplier, offset, depth, bank in ((3, 1, 1, 1), (3, -1, 2, 1)):
        for length in (1, 2, 5):
            y0 = multiplier**depth * bank
            endpoint, _ = compressed(y0, [(depth, length)], multiplier, offset)
            ck(endpoint == y0, 'exact identity: endpoint == y0')
            a, b = (multiplier**depth, 2 ** (depth + 1))
            ck(
                (a - b) * bank + offset == 0,
                'exact identity: (a - b) * bank + offset == 0',
            )
            checks += 1
    ck(
        2 ** (2 + 3) == 5**2 + (2**3 - 1),
        'exact identity: 2 ** (2 + 3) == 5 ** 2 + (2 ** 3 - 1)',
    )
    ck((2**2 - 1) % 3 == 0, 'exact identity: (2 ** 2 - 1) % 3 == 0')
    checks += 2
    for levels in (10, 30, 100):
        total = 3 * sum(range(2, levels + 2))
        selected = 3 * sum(range(levels - 1, levels + 2))
        print(f'h3 levels={levels}: final_three_plateau_mass={F(selected, total)}')
    for level in (8, 16, 32):
        total = sum((d * 2**d for d in range(2, level + 1)))
        selected = sum((d * 2**d for d in (level - 1, level)))
        print(
            f'dyadic level={level}: final_two_mass={F(selected, total)}, coefficient_depth_to_mass={F(2 * level - 1, total)}'
        )
    for count in range(1, 5):
        for ds in product(range(2, 5), repeat=count):
            blocks = [(d, 2) for d in ds]
            depths, banks = realizer(4, blocks)
            y0 = 81 * banks[0]
            endpoint, coordinates = compressed(y0, blocks)
            ck(
                endpoint == 3 ** depths[-1] * banks[-1],
                'exact identity: endpoint == 3 ** depths[-1] * banks[-1]',
            )
            ck(
                coordinates[0] > sum((-term for term in coordinates[1:] if term < 0)),
                'exact identity: coordinates[0] > sum((-term for term in coordinates[1:] if term < 0))',
            )
            remainder = list(coordinates)
            while True:
                found = False
                for mask in range(1, 1 << len(remainder)):
                    if sum((x for j, x in enumerate(remainder) if mask >> j & 1)) == 0:
                        ck(mask & 1 == 0, 'exact identity: mask & 1 == 0')
                        remainder = [
                            x for j, x in enumerate(remainder) if not mask >> j & 1
                        ]
                        found = True
                        break
                if not found:
                    break
            ck(
                sum(remainder) == sum(coordinates),
                'exact identity: sum(remainder) == sum(coordinates)',
            )
            ck(
                remainder[0] == coordinates[0],
                'exact identity: remainder[0] == coordinates[0]',
            )
            checks += 1
    for width in range(1, 5):
        for ds in product(range(2, 5), repeat=width):
            slope, intercept = (F(1), F(0))
            for d in ds:
                ratio = F(3**d, 2 ** (d + 1))
                slope, intercept = (ratio * slope, ratio * (intercept + 1))
            fixed_offset = intercept / (slope - 1)
            ck(1 < fixed_offset <= 9, 'exact identity: 1 < fixed_offset <= 9')
            ck(
                (fixed_offset * (3 ** sum(ds) - 2 ** (sum(ds) + width))).denominator
                == 1,
                'exact identity: (fixed_offset * (3 ** sum(ds) - 2 ** (sum(ds) + width))).denominator == 1',
            )
            for repeats in (1, 2, 4):
                direct = F(101)
                for _ in range(repeats):
                    for d in ds:
                        direct = F(3**d, 2 ** (d + 1)) * (direct + 1)
                compressed_value = slope**repeats * (101 + fixed_offset) - fixed_offset
                ck(
                    direct == compressed_value,
                    'exact identity: direct == compressed_value',
                )
                checks += 1
    for level in (20, 40, 80):
        lengths = {d: (5**d + 4**d - 1) // 4**d for d in range(2, level + 1)}
        total = sum((d * lengths[d] for d in lengths))
        last = level * lengths[level]
        last_three = sum((d * lengths[d] for d in range(level - 2, level + 1)))
        print(
            f'five_fourths level={level}: last={F(last, total)}, last_three={F(last_three, total)}, coefficient_depth_to_mass={F(3 * level - 3, total)}'
        )
    for q in (2, 3, 5, 10, 20, 40):
        ds = list(range(2, q + 2))
        hs = [3**d - 2 ** (d + 1) for d in ds]
        delta = lcm(*hs)
        cs = [F(3**d, h) for d, h in zip(ds, hs)]
        ck(
            all((gcd(a, b) == 1 for a, b in zip(hs, hs[1:]))),
            'exact identity: all((gcd(a, b) == 1 for a, b in zip(hs, hs[1:])))',
        )
        correction = [int(delta * (right - left)) for left, right in zip(cs, cs[1:])]
        correction.append(int(-delta * cs[-1]))
        ck(
            gcd(*(outside(t) for t in correction)) == 1,
            'exact identity: gcd(*(outside(t) for t in correction)) == 1',
        )
        outside_base = delta ** (q + 1) // prod((h * h for h in hs))
        ck(
            delta * prod((outside(t) for t in correction)) == outside_base,
            'exact identity: delta * prod((outside(t) for t in correction)) == outside_base',
        )
        clock = 3 * sum((d + 1 for d in ds))
        if q >= 5:
            ck(outside_base > 2**clock, 'exact identity: outside_base > 2 ** clock')
        print(
            f'h3 q={q}: minimal_denominator_bits={delta.bit_length()}, outside_product_floor_bits={outside_base.bit_length() - 1}, clock={clock}'
        )
        checks += 4
    print(
        'Finite identity and control checks complete; asymptotic claims are proved in prose.'
    )
