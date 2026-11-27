"""Construct finite boundary-family lift fixtures, without giant integers."""

from fractions import Fraction
from math import gcd

from .build import affine, history, rational, valuation


SPECS = [('23', 2, None), ('32', 3, None), ('232', 2, None), ('3232', 3, None)] + [
    ('23' + w, 2, w) for w in ('2323332223', '23223233', '32332222322')]


def parameter(word, depth):
    t, o, e = affine(word, 3)
    bits = t + depth + 1
    modulus = 2**bits
    residue = (2**(t + depth) - e) * pow(3**o, -1, modulus) % modulus
    large = 2**(bits + 1)
    target = (1 + 22 * residue * pow(7, -1, large)) * pow(9, -1, large) % large
    lift = 0
    for j in range(3, bits + 1):
        if pow(729, lift, 2**(j + 1)) != target % 2**(j + 1):
            lift += 2**(j - 3)
    period = 2**(bits - 1)
    a0 = 2 * lift
    a = a0 + period * ((1 - a0) * pow(period, -1, 5) % 5)
    if a < 6:
        a += 5 * period
    return a, bits, residue


def seed_residue(a, bits):
    # Division by two loses one bit; division by eleven is by an odd unit.
    power = pow(3, 3 * a + 2, 2**(bits + 1))
    return (7 * (power - 1) // 2) * pow(11, -1, 2**bits) % 2**bits


def modular_record(word, depth, candidate):
    a, bits, residue = parameter(word, depth)
    precision = bits + 64
    seed = seed_residue(a, precision)
    states = []
    for i in range(len(word) + 1):
        t, o, e = affine(word[:i], 3)
        z = (3**o * seed + e) // 2**t % 2**(precision - t)
        states.append(dict(T=t, O=o, E=e, residue=z, bits=precision - t,
                           depth=valuation(z), terminal_offset=rational(Fraction(e, 3**o))))
    switches = []
    for i in range(1, len(states)):
        old, new = states[i - 1]['depth'], states[i]['depth']
        if old == new:
            continue
        s = states[i]
        targets = {}
        for d in (old, new):
            cd = 3**d - 2**(d + 1)
            targets[d] = 1 - Fraction(22 * (cd * s['E'] + 2**(s['T'] + d)),
                                      7 * cd * 3**s['O'])
        switches.append(dict(index=i, old=old, new=new,
                             old_target=rational(targets[old]), new_target=rational(targets[new]),
                             delta=rational(targets[new] - targets[old])))
    row = dict(word=word, terminal_depth=depth, candidate=candidate, a=a,
               cylinder_bits=bits, cylinder_residue=residue, evaluation_bits=precision,
               seed_residue=seed, states=states, switches=switches,
               raw_seed_bit_lower_bound=3 * a + 1)
    if candidate is None:
        row.update(scope='full_integer', history_asset=f'lift_a_{a}.json', pullback=None)
    else:
        start = len(word) - len(candidate)
        s = states[start]
        t, o, e = affine(candidate, 3)
        defect = 3**o - 2**t
        raw = [defect * 3**s['O'], defect * s['E'] + 2**s['T'] * e]
        content = gcd(*raw)
        pair = [v // content for v in raw]
        value = (pair[0] * seed + pair[1]) % 2**precision
        exact = valuation(value) if value else None
        row.update(scope='modular_prefix_only', history_asset=None, pullback=dict(
            start=start, end=len(word), raw=raw, gcd=content, primitive=pair,
            height=sum(map(abs, pair)), precision_guaranteed=s['T'] + t,
            evaluation=None, evaluation_residue=value, modulus_bits=precision,
            precision=exact, precision_lower_bound=exact if exact is not None else precision,
            ratio=rational(Fraction(2**exact, sum(map(abs, pair)))) if exact is not None else None))
    return row


def produce_lifts(candidates):
    rows = [modular_record(*spec) for spec in SPECS]
    result = {'lifts.json': dict(version=1, literal_parameter_cap=50000,
                                 evaluation_extra_bits=64, rows=rows)}
    for row in rows:
        if row['scope'] == 'full_integer':
            a = row['a']
            if a > 50000:
                raise ValueError('literal lift exceeds the explicit parameter cap')
            z, remainder = divmod(7 * (3**(3 * a + 2) - 1), 22)
            if remainder:
                raise ValueError('lifted seed is not an integer')
            result[row['history_asset']] = history(z, 3, 1, candidates, a=a)
    return result
