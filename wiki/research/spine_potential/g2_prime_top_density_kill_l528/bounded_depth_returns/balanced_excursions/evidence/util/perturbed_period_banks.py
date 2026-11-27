"""Complete-content tests of three specified periodic certificate banks.

This does not exhaust periods, cuts, linear combinations or Hankel forms.
"""
from .checks import require
from math import gcd, isqrt
from fractions import Fraction as Q
from .height_clock import valuation_two

def normalized(a, b, precision):
    g = gcd(a, b)
    require(g % 2, 'perturbed_period_banks:16: g % 2')
    a, b = (a // g, b // g)
    require(gcd(a, b) == 1 and a > 0 and (b >= 0), 'perturbed_period_banks:18: gcd(a, b) == 1 and a > 0 and (b >= 0)')
    h = a + b
    return (a, b, g, h, precision - h.bit_length())

def family(slow, stages):
    time = odds = deposit = 0
    product = Q(1)
    rows = []
    for j in range(stages):
        d = 8 + (isqrt(j) if slow else j)
        r = d + 1
        permutation = (0, 2, 1, 3) if j.bit_count() % 2 else (0, 1, 2, 3)
        ds = [d + i for i in permutation]
        deep_odds, deep_length = (sum(ds), sum(ds) + 4)
        stage_odds = deep_odds + 2 * r
        base_time = deep_length + 3 * r
        max_e = (3 ** (stage_odds + 1)).bit_length() - 1 - base_time - 2
        e = max_e - (max_e - 2) % 6 if slow else max_e
        lam = Q(3 ** stage_odds, 2 ** (base_time + e))
        require(e >= 1 and Q(4, 3) <= lam < (Q(256, 3) if slow else Q(8, 3)), 'perturbed_period_banks:38: e >= 1 and Q(4, 3) <= lam < (Q(256, 3) if slow else Q(8, 3))')
        ones_precision = time + d
        ones = normalized(3 ** odds, deposit, ones_precision)
        delta = 3 ** d - 2 ** (d + 1)
        deep_precision = time + 2 * d + 1
        deep = normalized(delta * 3 ** odds, delta * deposit + 2 ** (time + d), deep_precision)
        if slow:
            require(ones[2] == 1, 'perturbed_period_banks:46: ones[2] == 1')
            require(deep[2] == (1 if j == 0 else 3), 'perturbed_period_banks:47: deep[2] == (1 if j == 0 else 3)')
        if j < 8:
            first_e = 3 ** d * deposit + 2 ** (time + d)
            modulus = 2 ** (ones_precision + 1)
            residue = -first_e * pow(3 ** (odds + d), -1, modulus) % modulus
            require(valuation_two(ones[0] * residue + ones[1]) == ones_precision, 'perturbed_period_banks:53: valuation_two(ones[0] * residue + ones[1]) == ones_precision')
            next_e = 3 ** (d + 1) * first_e
            modulus = 2 ** (deep_precision + 1)
            residue = -next_e * pow(3 ** (odds + 2 * d + 1), -1, modulus) % modulus
            require(valuation_two(deep[0] * residue + deep[1]) == deep_precision, 'perturbed_period_banks:59: valuation_two(deep[0] * residue + deep[1]) == deep_precision')
        cut_e, cut, cut_odds = (deposit, time, odds)
        for depth in ds:
            cut_e = 3 ** depth * cut_e + 2 ** (cut + depth)
            cut += depth + 1
            cut_odds += depth
        shallow_precision = cut + 3 * r
        shallow = normalized(3 ** cut_odds, cut_e + 4 * 2 ** cut, shallow_precision)
        require(shallow[2] == 9, 'perturbed_period_banks:68: shallow[2] == 9')
        end_e = 9 ** r * cut_e + 2 ** cut * 4 * (9 ** r - 8 ** r)
        end_odds = cut_odds + 2 * r
        if j < 8:
            next_e = end_e + 2 ** shallow_precision
            modulus = 2 ** (shallow_precision + 1)
            residue = -next_e * pow(3 ** end_odds, -1, modulus) % modulus
            require(valuation_two(shallow[0] * residue + shallow[1]) == shallow_precision, 'perturbed_period_banks:75: valuation_two(shallow[0] * residue + shallow[1]) == shallow_precision')
        if slow:
            for certificate, precision in ((ones, ones_precision), (deep, deep_precision), (shallow, shallow_precision)):
                require(certificate[3] * 2 ** 16 > 2 ** precision, 'perturbed_period_banks:79: certificate[3] * 2 ** 16 > 2 ** precision')
        rows.append({'stage': j, 'depths': ds, 'extra_zeros': e, 'ones_content': ones[2], 'deep_content': deep[2], 'shallow_content': shallow[2], 'surplus_intervals': {'ones': [ones[4], ones[4] + 1], 'deep': [deep[4], deep[4] + 1], 'shallow': [shallow[4], shallow[4] + 1]}})
        product *= lam
        deposit = end_e + 2 ** shallow_precision * (2 ** e - 1)
        time, odds = (shallow_precision + e, end_odds)
        require(product == Q(3 ** odds, 2 ** time), 'perturbed_period_banks:90: product == Q(3 ** odds, 2 ** time)')
    return {'slow_depths_and_congruence_balance': slow, 'rows': rows, 'last': rows[-1], 'maximum_surplus_upper_bound': max((upper for row in rows for _, upper in row['surplus_intervals'].values()))}

def run():
    require(3 ** 665 > 2 ** 1054, 'perturbed_period_banks:98: 3 ** 665 > 2 ** 1054')
    require(3 ** 306 < 2 ** 485, 'perturbed_period_banks:99: 3 ** 306 < 2 ** 485')
    require(Q(26, 51) - (6 * Q(1054, 665) - 9) == Q(1, 33915), 'perturbed_period_banks:100: Q(26, 51) - (6 * Q(1054, 665) - 9) == Q(1, 33915)')
    require(50 * Q(1, 33915) < Q(1, 51), 'perturbed_period_banks:101: 50 * Q(1, 33915) < Q(1, 51)')
    require(gcd(26, 51) == 1, 'perturbed_period_banks:102: gcd(26, 51) == 1')
    m = Q(3 ** 8, 2 ** 9)
    require(Q(8, 3) * (Q(1, 2) / (m - 1) + 4 / m ** 4) < 1, 'perturbed_period_banks:104: Q(8, 3) * (Q(1, 2) / (m - 1) + 4 / m ** 4) < 1')
    require(Q(1054, 665) > Q(26, 17), 'perturbed_period_banks:105: Q(1054, 665) > Q(26, 17)')
    result = {'scope': 'Only the stated three forms at the specified stage cuts', 'families': [family(False, 96), family(True, 256)], 'status': 'PASS'}
    return result
