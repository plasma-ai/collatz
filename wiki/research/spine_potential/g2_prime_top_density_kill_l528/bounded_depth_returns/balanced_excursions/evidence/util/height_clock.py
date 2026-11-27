"""Exact original-seed certificates for balanced excursion tapes.

The experiment checks specified forms and their complete odd content. It
does not screen unrelated residual-word classes or infer any general-H2 supplier.
"""
from .checks import require
from math import gcd
from .tail_minimum_bridge import parameters

def deposit_deep(d, copies):
    e, length = (0, 0)
    for _ in range(copies):
        e = 3 ** d * e + 2 ** (length + d)
        length += d + 1
    return (e, length)

def valuation_two(x):
    require(x, 'height_clock:23: x')
    return (abs(x) & -abs(x)).bit_length() - 1

def one_family(copies, count=64):
    time, odds, deposit = (0, 0, 0)
    rows = []
    for j in range(count):
        d, r, e, lam, c, _ = parameters(j, copies)
        deep_e, deep_time = deposit_deep(d, copies)
        cut = time + deep_time
        cut_odds = odds + copies * d
        cut_e = 3 ** (copies * d) * deposit + 2 ** time * deep_e
        raw_a = 3 ** cut_odds
        raw_b = cut_e + 4 * 2 ** cut
        content = gcd(raw_a, raw_b)
        require(content == 9, 'height_clock:40: content == 9')
        a, b = (raw_a // 9, raw_b // 9)
        require(gcd(a, b) == 1 and a > 0 and (b > 0), 'height_clock:42: gcd(a, b) == 1 and a > 0 and (b > 0)')
        precision = cut + 3 * r
        height = a + b
        quality_floor = precision - height.bit_length()
        plateau_e = 4 * (9 ** r - 8 ** r)
        plateau_time = 3 * r
        end_e = 9 ** r * cut_e + 2 ** cut * plateau_e
        end_odds = cut_odds + 2 * r
        require(precision == cut + plateau_time, 'height_clock:52: precision == cut + plateau_time')
        if j < 8:
            next_e = end_e + 2 ** precision
            modulus = 2 ** (precision + 1)
            z_residue = -next_e * pow(3 ** end_odds, -1, modulus) % modulus
            value = a * z_residue + b
            require(valuation_two(value) == precision, 'height_clock:59: valuation_two(value) == precision')
        if copies == 4:
            require(height * 2 ** 16 > 2 ** precision, 'height_clock:61: height * 2 ** 16 > 2 ** precision')
        rows.append({'stage': j, 'depth': d, 'shallow_runs': r, 'prefix_time': cut, 'prefix_odds': cut_odds, 'precision': precision, 'height_bits': height.bit_length(), 'surplus_strict_lower_bound': quality_floor, 'full_odd_content': content})
        deposit = end_e + 2 ** precision * (2 ** e - 1)
        time = precision + e
        odds = end_odds
        require(3 ** (copies * d + 2 * r) == lam * 2 ** (deep_time + 3 * r + e), 'height_clock:71: 3 ** (copies * d + 2 * r) == lam * 2 ** (deep_time + 3 * r + e)')
    return {'deep_blocks': copies, 'rows': rows, 'last_surplus_interval': [rows[-1]['surplus_strict_lower_bound'], rows[-1]['surplus_strict_lower_bound'] + 1]}

def run():
    result = {'scope': 'Specified original-seed 110-periodic forms only', 'families': [one_family(k) for k in (1, 2, 4)], 'status': 'PASS'}
    return result
