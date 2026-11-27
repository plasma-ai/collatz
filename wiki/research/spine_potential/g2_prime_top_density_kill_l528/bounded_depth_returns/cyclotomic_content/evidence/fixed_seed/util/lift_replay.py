"""Replay supplied dyadic lifts by modular exponentiation and literal orbits.

No discovery search or import from lift_build is used. Giant residual seeds are
deliberately not materialized, and their records cannot pass as full evaluations.
"""

from fractions import Fraction
from math import gcd

from .replay import check_history, closed, pack, require, unpack, v2


def check_modular(row):
    word, depth, a = row['word'], row['terminal_depth'], row['a']
    require(depth in (2, 3) and a >= 6 and a % 5 == 1 and a % 2 == 0,
            'lift parameter and terminal domain')
    t, o, e = closed(word, 3)
    bits = t + depth + 1
    residue = (2**(t + depth) - e) * pow(3**o, -1, 2**bits) % 2**bits
    require((row['cylinder_bits'], row['cylinder_residue']) == (bits, residue),
            'exact prescribed-word cylinder')
    require(residue % 4 == 0 and bits >= 3, 'four-divisible cylinder')
    require((7 * (pow(3, 3 * a + 2, 2**(bits + 1)) - 1) - 22 * residue)
            % 2**(bits + 1) == 0, 'dyadic lift with the division-by-two precision paid')
    # Order exactly 2^(bits-2) proves uniqueness of the even parameter class.
    require(pow(729, 2**(bits - 2), 2**(bits + 1)) == 1
            and pow(729, 2**(bits - 3), 2**(bits + 1)) == 1 + 2**bits,
            'exact elementary dyadic order')
    require(a - 5 * 2**(bits - 1) < 6, 'least admissible CRT representative')
    require(pow(3, 3 * a + 2, 11) == 1, 'integer seed numerator divisible by eleven')
    # For k>=3, 7*(3^k-1)/22 > 2^(k-2), so at least k-1 bits are necessary.
    require(row['raw_seed_bit_lower_bound'] == 3 * a + 1, 'exact seed-size lower bound')
    precision = bits + 64
    require(row['evaluation_bits'] == precision, 'declared modular precision')
    seed = row['seed_residue']
    require(type(seed) is int and 0 <= seed < 2**precision, 'canonical seed residue')
    require((22 * seed - 7 * (pow(3, 3 * a + 2, 2**(precision + 1)) - 1))
            % 2**(precision + 1) == 0, 'same parameter at the full modular precision')
    states = row['states']
    require(len(states) == len(word) + 1, 'all modular prefixes retained')
    for i, s in enumerate(states):
        ti, oi, ei = closed(word[:i], 3)
        numerator = 3**oi * seed + ei
        require(numerator % 2**ti == 0, 'complete prefix division is integral')
        zi = (numerator // 2**ti) % 2**(precision - ti)
        di = int(word[i]) if i < len(word) else depth
        require(s == dict(T=ti, O=oi, E=ei, residue=zi, bits=precision - ti,
                          depth=di, terminal_offset=pack(Fraction(ei, 3**oi))),
                'exact modular prefix and retained terminal offset')
        require(zi != 0 and v2(zi) == di < precision - ti, 'exact prefix depths')
        if i:
            prev = states[i - 1]
            d = int(word[i - 1])
            require((3**d * prev['residue'] + 2**d - 2**(d + 1) * zi)
                    % 2**prev['bits'] == 0, 'modular block transition')
    expected_switches = []
    signed = variation = Fraction(0)
    for i in range(1, len(states)):
        old, new = states[i - 1]['depth'], states[i]['depth']
        if old == new:
            continue
        s = states[i]
        theta = {}
        for d in (old, new):
            beta = -Fraction(2**d, 3**d - 2**(d + 1))
            theta[d] = 1 + Fraction(22, 7) * (2**s['T'] * beta - s['E']) / 3**s['O']
        delta = theta[new] - theta[old]
        require(abs(delta) == Fraction(72 * 2**s['T'], 7 * 3**s['O']),
                'signed switch magnitude on the lifted prefix')
        expected_switches.append(dict(index=i, old=old, new=new,
                                     old_target=pack(theta[old]), new_target=pack(theta[new]),
                                     delta=pack(delta)))
        signed += delta
        variation += abs(delta)
    require(row['switches'] == expected_switches, 'all signed lifted switches')
    offset = unpack(states[-1]['terminal_offset'])
    require(0 < offset < 4 and abs(signed) <= variation <= Fraction(144, 7) * offset,
            'modular-prefix bank uses the real terminal offset, not a zero endpoint')
    if row['candidate'] is None:
        require(row['scope'] == 'full_integer' and row['pullback'] is None
                and row['history_asset'] == f'lift_a_{a}.json', 'literal fixture scope')
    else:
        candidate = row['candidate']
        require(word == '23' + candidate and row['scope'] == 'modular_prefix_only'
                and row['history_asset'] is None, 'modular residual fixture scope')
        start = 2
        s = states[start]
        tw, ow, ew = closed(candidate, 3)
        defect = 3**ow - 2**tw
        raw = [defect * 3**s['O'], defect * s['E'] + 2**s['T'] * ew]
        content = gcd(*raw)
        pair = [v // content for v in raw]
        require(content % 2 == 1 and gcd(*pair) == 1, 'lifted primitive content')
        value = (pair[0] * seed + pair[1]) % 2**precision
        exact = v2(value) if value else None
        height = sum(map(abs, pair))
        expected = dict(start=start, end=len(word), raw=raw, gcd=content, primitive=pair,
                        height=height, precision_guaranteed=s['T'] + tw,
                        evaluation=None, evaluation_residue=value, modulus_bits=precision,
                        precision=exact, precision_lower_bound=exact if exact is not None else precision,
                        ratio=pack(Fraction(2**exact, height)) if exact is not None else None)
        require(row['pullback'] == expected, 'modular pullback is not a full integer evaluation')
        require(expected['precision_lower_bound'] >= expected['precision_guaranteed'],
                'lifted return divisibility')
    return len(expected_switches)


def check_lifts(assets, candidates):
    data = assets['lifts.json']
    require(set(data) == {'version', 'literal_parameter_cap', 'evaluation_extra_bits', 'rows'}
            and data['version'] == 1 and data['literal_parameter_cap'] == 50000
            and data['evaluation_extra_bits'] == 64, 'lifting contract')
    specs = [('23', 2, None), ('32', 3, None), ('232', 2, None), ('3232', 3, None)] + [
        ('23' + w, 2, w) for w in ('2323332223', '23223233', '32332222322')]
    rows = data['rows']
    require([(r['word'], r['terminal_depth'], r['candidate']) for r in rows] == specs,
            'complete prescribed lifting fixtures')
    literal = []
    modular = []
    for row in rows:
        check_modular(row)
        if row['scope'] == 'full_integer':
            require(row['a'] <= 50000, 'literal parameter ceiling before exponentiation')
            h = assets[row['history_asset']]
            require(h['a'] == row['a'] and h['cap'] == 10000, 'same literal lift parameter')
            counts = check_history(h, candidates)
            end = len(row['word'])
            require(h['word'].startswith(row['word']) and h['states'][end]['depth'] == row['terminal_depth'],
                    'actual lifted word and terminal depth')
            require(h['z0'] % 2**row['evaluation_bits'] == row['seed_residue'],
                    'literal and modular original seeds coincide')
            require(counts['switches'] >= 2, 'nonvacuous signed-switch fixture')
            runs = 1 + sum(left != right for left, right in zip(h['word'], h['word'][1:]))
            literal.append(dict(a=h['a'], word=h['word'], status=h['status'], runs=runs,
                                bits=h['z0'].bit_length(), **counts))
        else:
            require(row['candidate'] in candidates and row['a'] > 50000,
                    'residual fixture and disclosed materialization limit')
            require(row['raw_seed_bit_lower_bound'] > 12 * 2**30 * 8,
                    'one residual seed alone exceeds twelve GiB before representation overhead')
            modular.append(dict(a=row['a'], word=row['word'], bits=row['cylinder_bits'],
                                precision=row['pullback']['precision']))
    require([r['a'] for r in literal] == [1196, 4966, 8876, 40806], 'literal fixture identities')
    require(literal[-1]['word'] == '3232' and literal[-1]['runs'] == 4,
            'four maximal constant-depth runs in the accepted word')
    return dict(literal=literal, modular_only=modular)
