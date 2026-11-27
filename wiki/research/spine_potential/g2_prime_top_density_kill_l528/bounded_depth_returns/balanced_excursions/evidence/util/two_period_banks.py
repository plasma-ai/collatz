"""Exact first tests for two periodic banks on balanced excursion tapes.

Full original-prefix forms, complete gcds, and first-disagreement precision
are computed with integers. The infinite growth proof is in the retained proofs.
"""
from .checks import require
from fractions import Fraction as Q
from math import gcd
from .tail_minimum_bridge import parameters
from .height_clock import deposit_deep, valuation_two

def family(name, counts):
    time = odds = deposit = 0
    product = Q(1)
    z = Q(4)
    rows = []
    for j, copies in enumerate(counts):
        d, r, e, lam, constant, _ = parameters(j, copies)
        delta = 3 ** d - 2 ** (d + 1)
        deep_a = delta * 3 ** odds
        deep_b = delta * deposit + 2 ** (time + d)
        deep_g = gcd(deep_a, deep_b)
        require(deep_g % 2 and deep_a > 0 and (deep_b > 0), 'two_period_banks:27: deep_g % 2 and deep_a > 0 and (deep_b > 0)')
        deep_a //= deep_g
        deep_b //= deep_g
        require(gcd(deep_a, deep_b) == 1, 'two_period_banks:30: gcd(deep_a, deep_b) == 1')
        deep_precision = time + copies * (d + 1) + 2
        deep_height = deep_a + deep_b
        require(deep_height * deep_g < 11 * 3 ** (odds + d), 'two_period_banks:33: deep_height * deep_g < 11 * 3 ** (odds + d)')
        deep_e, deep_length = deposit_deep(d, copies)
        cut = time + deep_length
        cut_odds = odds + copies * d
        cut_e = 3 ** (copies * d) * deposit + 2 ** time * deep_e
        if j < 8:
            next_e = 9 * cut_e + 2 ** (cut + 2)
            modulus = 2 ** (deep_precision + 1)
            residue = -next_e * pow(3 ** (cut_odds + 2), -1, modulus) % modulus
            require(valuation_two(deep_a * residue + deep_b) == deep_precision, 'two_period_banks:46: valuation_two(deep_a * residue + deep_b) == deep_precision')
        shallow_a = 3 ** cut_odds
        shallow_b = cut_e + 4 * 2 ** cut
        shallow_g = gcd(shallow_a, shallow_b)
        require(shallow_g == 9, 'two_period_banks:51: shallow_g == 9')
        shallow_a //= 9
        shallow_b //= 9
        shallow_precision = cut + 3 * r
        shallow_height = shallow_a + shallow_b
        require(gcd(shallow_a, shallow_b) == 1, 'two_period_banks:56: gcd(shallow_a, shallow_b) == 1')
        plateau_e = 4 * (9 ** r - 8 ** r)
        end_e = 9 ** r * cut_e + 2 ** cut * plateau_e
        end_odds = cut_odds + 2 * r
        if j < 8:
            next_e = end_e + 2 ** shallow_precision
            modulus = 2 ** (shallow_precision + 1)
            residue = -next_e * pow(3 ** end_odds, -1, modulus) % modulus
            require(valuation_two(shallow_a * residue + shallow_b) == shallow_precision, 'two_period_banks:64: valuation_two(shallow_a * residue + shallow_b) == shallow_precision')
        deep_lower = deep_precision - deep_height.bit_length()
        shallow_lower = shallow_precision - shallow_height.bit_length()
        rows.append({'stage': j, 'deep_blocks': copies, 'depth': d, 'deep_content_bits': deep_g.bit_length(), 'deep_surplus_interval': [deep_lower, deep_lower + 1], 'shallow_surplus_interval': [shallow_lower, shallow_lower + 1], 'best_surplus_strict_lower_bound': max(deep_lower, shallow_lower)})
        product *= lam
        z = lam * z + constant
        require(z < 10 * product, 'two_period_banks:74: z < 10 * product')
        deposit = end_e + 2 ** shallow_precision * (2 ** e - 1)
        time = shallow_precision + e
        odds = end_odds
        require(product == Q(3 ** odds, 2 ** time), 'two_period_banks:78: product == Q(3 ** odds, 2 ** time)')
        require(z == Q(4 * 3 ** odds + deposit, 2 ** time), 'two_period_banks:79: z == Q(4 * 3 ** odds + deposit, 2 ** time)')
    return {'name': name, 'rows': rows, 'last': rows[-1]}

def run():
    schedules = [(f'constant_{k}', [k] * 64) for k in (1, 2, 3, 4)]
    schedules += [('mixed_1_2_3_4', [1 + j % 4 for j in range(64)]), ('increasing', list(range(1, 17))), ('eventually_three', [4, 1, 2, 4] + [3] * 60)]
    result = {'scope': 'Two original-seed periodic banks on the specified stage grammar', 'families': [family(name, counts) for name, counts in schedules], 'status': 'PASS'}
    return result
