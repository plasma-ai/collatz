"""Exact witness replay, using closed deposits and literal shortcut orbits.

No imports from the discovery implementation. A violation raises ValueError,
including under optimized Python. No hash or cached verdict is accepted.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def require(test, message):
    if not test:
        raise ValueError(message)


def v2(n):
    require(n != 0, 'zero does not have a finite valuation')
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def pack(value):
    value = Fraction(value)
    return [value.numerator, value.denominator]


def unpack(value):
    require(isinstance(value, list) and len(value) == 2, 'rational pair schema')
    n, d = value
    require(type(n) is int and type(d) is int and d > 0 and gcd(n, d) == 1,
            'rational must be reduced with positive denominator')
    return Fraction(n, d)


def domain(z, q, c):
    return z >= 4 and (z - c) % (q - 2) == 0 and z > c and v2(z) in (2, 3)


def closed(word, q):
    require(set(word) <= {'2', '3'}, 'depth alphabet')
    ds = list(map(int, word))
    t = sum(d + 1 for d in ds)
    o = sum(ds)
    e = sum(q**sum(ds[j + 1:]) * 2**(sum(x + 1 for x in ds[:j]) + d)
            for j, d in enumerate(ds))
    return t, o, e


def check_word(row, q):
    w = row['word']
    t, o, e = closed(w, q)
    a = q**o - 2**t
    g = gcd(a, e)
    n = gcd(t, o)
    phi = q**(2 * (o // n)) + 2**(2 * (t // n)) if n % 4 == 0 else None
    require(g > 0 and g % 2 == 1, 'full word content is odd')
    expected = dict(word=w, T=t, O=o, E=e, A=a, gcd=g,
                    primitive=[a // g, e // g], height=(abs(a) + e) // g,
                    positive=abs(a) + e < 2**t * g,
                    phi4=phi, full_phi4=phi is not None and e % phi == 0)
    require(row == expected, f'word arithmetic: {q}, {w}')


def check_census(data):
    pieces = [a * i + b * j + a * k for a, b in (('2', '3'), ('3', '2'))
              for i, j, k in product(range(1, 5), repeat=3)]
    # A proper power is exactly a word equal to a nontrivial cyclic rotation.
    counts = Counter(x + y for x in pieces for y in pieces
                     if x + y not in (x + y + x + y)[1:-1])
    require((sum(counts.values()), len(counts)) == (16000, 11616), 'grid coverage')
    summaries = {}
    symbolic = set()
    for q, key in ((3, 'base'), (5, 'five')):
        positives, full = [], []
        for w in sorted(counts):
            t, o, e = closed(w, q)
            a = q**o - 2**t
            if abs(a) + e < 2**t * gcd(a, e):
                positives.append(w)
            n = gcd(t, o)
            if n % 4 == 0:
                ob, tb = o // n, t // n
                if e % (q**(2 * ob) + 2**(2 * tb)) == 0:
                    full.append(w)
                if q == 3:
                    coefficients = Counter()
                    ds = list(map(int, w))
                    for j, d in enumerate(ds):
                        quotient, rem = divmod(sum(ds[j + 1:]), 2 * ob)
                        exponent = sum(x + 1 for x in ds[:j]) + d + 2 * tb * quotient
                        coefficients[rem, exponent] += (-1)**quotient
                    if not any(coefficients.values()):
                        symbolic.add(w)
        expected = dict(q=q, rows=16000, distinct=11616,
                        positive_rows=sum(counts[w] for w in positives),
                        positive_words=positives, phi4_words=full,
                        phi4_rows=sum(counts[w] for w in full))
        require(data[key] == expected, f'full finite census q={q}')
        summaries[key] = expected
    base, five = summaries['base'], summaries['five']
    require((len(base['positive_words']), len(base['phi4_words']), len(symbolic)) == (48, 6, 6),
            '48/6/6 calibration')
    require(set(base['phi4_words']) == symbolic < set(base['positive_words']), 'same six')
    require(len(five['positive_words']) == 0 and len(five['phi4_words']) == 6,
            'base-five control census')
    candidates = sorted(set(base['positive_words']) - symbolic)
    require(data['candidates'] == candidates and len(candidates) == 42, '42 exact candidates')
    keep = sorted(set(base['positive_words']) | set(five['positive_words']) | set(five['phi4_words']))
    for q, key in ((3, 'base_words'), (5, 'five_words')):
        require([r['word'] for r in data[key]] == keep, 'retained word coverage')
        for row in data[key]:
            check_word(row, q)
    # Changing the sign changes E to -E, preserving this entire gcd/height census.
    return candidates


def shortcut_endpoint(z, d, q, c):
    require(domain(z, q, c) and v2(z) == d, 'actual integer departure')
    x = (z - c) // (q - 2)
    for _ in range(d):
        require(x > 0 and x % 2 == 1, 'every declared odd step is actual')
        x = (q * x + c) // 2
    require(x > 0 and x % 2 == 0, 'one actual even step after the odd run')
    x //= 2
    require(x > 0, 'positive shortcut endpoint')
    return (q - 2) * x + c


def check_state(s, prefix, z0, q, c):
    t, o, e = closed(prefix, q)
    require((s['T'], s['O'], s['E']) == (t, o, e), 'complete prefix data')
    z = s['z']
    require(type(z) is int and z > 0 and q**o * z0 + c * e == 2**t * z,
            'affine identity at this endpoint')
    require(s['depth'] == v2(z), 'actual endpoint depth')
    require(unpack(s['scale']) == Fraction(2**t, q**o), 'prefix scale')
    terminal = unpack(s['terminal'])
    inverse_sum = unpack(s['inverse_sum'])
    require(terminal == Fraction(2**t * z, q**o) > 0, 'nonzero real endpoint term')
    require(inverse_sum == Fraction(2 * e, q**o), 'inverse sum')
    require(terminal - c * inverse_sum / 2 == z0, 'real inverse identity')
    if prefix:
        require(0 < inverse_sum < (8 if q == 3 else Fraction(8, 17)), 'geometric sum bound')
        require(terminal.denominator == q**o, 'terminal denominator retains the full odd power')


def check_form(row, h):
    start, end, word = row['start'], row['end'], row['word']
    require(type(start) is int and type(end) is int and 0 <= start < end < len(h['states']),
            'occurrence endpoints')
    require(end - start == len(word) and h['word'][start:end] == word,
            'the candidate actually occurs on this history')
    q, c, z0 = h['q'], h['c'], h['z0']
    s, last = h['states'][start], h['states'][end]
    t, o, e = closed(word, q)
    defect = q**o - 2**t
    raw_a = defect * q**s['O']
    raw_b = defect * c * s['E'] + 2**s['T'] * c * e
    require(row['raw'] == [raw_a, raw_b], 'full preceding prefix pullback')
    g = gcd(raw_a, raw_b)
    require(row['gcd'] == g and g % 2 == 1, 'full odd gcd after pullback')
    a, b = row['primitive']
    require((a * g, b * g) == (raw_a, raw_b) and gcd(a, b) == 1,
            'primitive pair and exact divisions')
    v = a * z0 + b
    guaranteed = s['T'] + t
    require(g * v == 2**guaranteed * (last['z'] - s['z']), 'signed endpoint defect')
    height = abs(a) + abs(b)
    require(row['evaluation'] == v and row['height'] == height, 'same-seed value and height')
    require(row['precision_guaranteed'] == guaranteed, 'guaranteed precision')
    if not v:
        require(row['status'] == 'zero' and row['precision'] is None and row['ratio'] is None,
                'zero is a nonvanishing failure, never a certificate')
    else:
        m = v2(v)
        require(row['status'] == 'nonzero' and row['precision'] == m >= guaranteed,
                'exact nonzero precision')
        require(unpack(row['ratio']) == Fraction(2**m, height), 'primitive height paid exactly once')
        require(2**m <= abs(v) <= z0 * height, 'fixed-seed integer consumer')


def check_target(row, s, d, h, power=False):
    q, c, z0 = h['q'], h['c'], h['z0']
    beta = -Fraction(c * 2**d, q**d - 2**(d + 1))
    theta = (2**s['T'] * beta - c * s['E']) / q**s['O']
    argument = z0
    if power:
        theta = 1 + Fraction(22, 7) * theta
        argument = 3**(3 * h['a'] + 2)
    n, den = theta.numerator, theta.denominator
    require(unpack(row['value']) == theta and den % 2 == 1, 'exact reduced switch target')
    require(row['primitive'] == [den, -n] and row['height'] == max(abs(n), den)
            and row['l1_height'] == abs(n) + den, 'switch primitive pair and both heights')
    v = den * argument - n
    require(unpack(row['evaluation']) == argument - theta and row['integer_evaluation'] == v,
            'switch evaluation at the same original argument')
    if v:
        require(row['status'] == 'nonzero' and row['precision'] == v2(v), 'switch precision')
        require(2**v2(v) <= abs(v) <= argument * row['l1_height'], 'switch integer consumer')
    else:
        require(row['status'] == 'zero' and row['precision'] is None, 'zero switch form')
    return theta


def check_history(h, candidates, complete=True):
    q, c, z0 = h['q'], h['c'], h['z0']
    require([q, c] in [[3, 1], [3, -1], [5, 1]] and domain(z0, q, c), 'map and seed domain')
    require(h['x0'] == (z0 - c) // (q - 2), 'correct shifted lattice')
    a = h['a']
    if a is not None:
        require((q, c) == (3, 1) and a >= 6 and a % 5 == 1
                and 22 * z0 == 7 * (3**(3 * a + 2) - 1), 'original Z_a seed')
    states, word = h['states'], h['word']
    require(len(states) == len(word) + 1 and states[0]['z'] == z0, 'prefix coverage')
    for i, s in enumerate(states):
        check_state(s, word[:i], z0, q, c)
        require(domain(s['z'], q, c), 'every retained boundary is in D on its lattice')
        if i < len(word):
            require(s['depth'] == int(word[i]), 'actual word digit')
            require(shortcut_endpoint(s['z'], int(word[i]), q, c) == states[i + 1]['z'],
                    'literal shortcut steps reach the retained endpoint')
    cap = h['cap']
    require(type(cap) is int and cap >= 0 and len(word) <= cap, 'declared block cap')
    if h['status'] == 'exit':
        require(h['cycle_start'] is None and len(word) < cap, 'exit accounting')
        last, outside = states[-1], h['exit']
        require(outside is not None, 'exit witness required')
        d = last['depth']
        require(shortcut_endpoint(last['z'], d, q, c) == outside['z'], 'literal exit block')
        check_state(outside, word + str(d), z0, q, c)
        require(not domain(outside['z'], q, c), 'exit is outside D')
    elif h['status'] == 'cycle':
        j = h['cycle_start']
        require(type(j) is int and 0 <= j < len(word) and h['exit'] is None,
                'cycle witness indices')
        require(states[j]['z'] == states[-1]['z'], 'actual integer cycle closure')
        # The only retained control cycle is the constant depth-two anchor.
        # Its infinite word has no mixed-depth residual candidate.
        require((q, c, z0, word, j) == (3, -1, 4, '2', 0), 'declared control cycle')
        require(all('3' in w for w in candidates), 'no residual candidate on the cycle')
    elif h['status'] == 'cap':
        require(not complete, 'cap exhaustion does not establish complete coverage')
        require(len(word) == cap and h['exit'] is None and h['cycle_start'] is None,
                'partial cap accounting')
    else:
        raise ValueError('unknown history completion status')
    expected_hits = [(w, i, i + len(w)) for w in candidates
                     for i in range(len(word) - len(w) + 1) if word[i:i + len(w)] == w]
    actual_hits = [(r['word'], r['start'], r['end']) for r in h['occurrences']]
    require(actual_hits == expected_hits, 'all and only occurring candidates, including overlaps')
    require(h['occurrence_counts'] == {w: sum(x[0] == w for x in expected_hits) for w in candidates},
            'explicit zero and nonzero occurrence counts')
    for row in h['occurrences'] + h['probes']:
        check_form(row, h)
    switch_indices = [i for i in range(1, len(states)) if states[i - 1]['depth'] != states[i]['depth']]
    require([r['index'] for r in h['switches']] == switch_indices, 'all switches, including last boundary')
    betas = {d: -Fraction(c * 2**d, q**d - 2**(d + 1)) for d in (2, 3)}
    factor = Fraction(22, 7) if a is not None else Fraction(1)
    coefficient = abs(betas[3] - betas[2]) * factor
    require(unpack(h['bank_coefficient']) == coefficient, 'map-specific bank coefficient')
    deltas = {}
    for row in h['switches']:
        i = row['index']
        s = states[i]
        old, new = states[i - 1]['depth'], s['depth']
        require((row['old'], row['new']) == (old, new), 'switch direction')
        left = check_target(row['old_seed'], s, old, h)
        right = check_target(row['new_seed'], s, new, h)
        delta = (betas[new] - betas[old]) * Fraction(2**s['T'], q**s['O'])
        require(unpack(row['delta_seed']) == right - left == delta, 'signed seed switch identity')
        prev = states[i - 1]
        previous_target = (2**prev['T'] * betas[old] - c * prev['E']) / q**prev['O']
        require(previous_target == left, 'old target persists through its run')
        require(row['old_seed']['precision'] == s['T'] + 2, 'old seed precision at switch')
        require(row['new_seed']['precision'] >= s['T'] + 3, 'leading dyadic cancellation')
        if a is not None:
            left_power = check_target(row['old_power'], s, old, h, power=True)
            right_power = check_target(row['new_power'], s, new, h, power=True)
            require(unpack(row['delta_power']) == right_power - left_power == factor * delta,
                    'signed power switch identity')
            require(row['old_power']['precision'] == s['T'] + 3, 'old power precision T+3')
        deltas[i] = factor * delta
    require(len(h['bank']) == len(states), 'bank covers every accepted prefix')
    signed = variation = Fraction(0)
    for i, (row, s) in enumerate(zip(h['bank'], states, strict=True)):
        delta = deltas.get(i, 0)
        signed += delta
        variation += abs(delta)
        bound = 2 * coefficient * abs(unpack(s['terminal']) - z0)
        require(row == dict(index=i, signed=pack(signed), variation=pack(variation), bound=pack(bound)),
                'retained signed bank and real endpoint bound')
        current_target = (2**s['T'] * betas[s['depth']] - c * s['E']) / q**s['O']
        require(signed == factor * (current_target - betas[states[0]['depth']]),
                'signed changes telescope to the current target')
        require(abs(signed) <= variation <= bound, 'finite terminal-bank inequality')
    return dict(blocks=len(word), switches=len(switch_indices), occurrences=len(expected_hits))


def check_parameters(rows):
    require([r['a'] for r in rows] == list(range(6, 1001, 5)), 'complete parameter grid')
    for row in rows:
        a = row['a']
        k = 3 * a + 2
        z, rem = divmod(7 * (3**k - 1), 22)
        good = rem == 0 and domain(z, 3, 1)
        require(row == dict(a=a, k=k, z=z, remainder=rem, depth=v2(z), admissible=good,
                            reason='in_D' if good else 'depth_outside_D'), 'parameter and exclusion witness')
    return [r for r in rows if r['admissible']]


def check_all(assets):
    expected_inputs = dict(version=1, parameter_min=6, parameter_max=1000,
                           parameter_modulus=5, parameter_residue=1, control_x_min=1,
                           control_x_max=4096, block_cap=10000,
                           candidates='base_three_positive_without_full_phi4',
                           maps=[[3, 1], [3, -1], [5, 1]])
    require(assets['inputs.json'] == expected_inputs, 'declared input contract')
    candidates = check_census(assets['census.json'])
    params = check_parameters(assets['parameters.json'])
    main = assets['histories.json']
    require([h['a'] for h in main] == [r['a'] for r in params], 'all admissible histories once')
    require([h['z0'] for h in main] == [r['z'] for r in params], 'same original parameters')
    totals = {}
    for name, rows in [('family', main), ('minus', assets['control_minus.json']),
                       ('five', assets['control_five.json']), ('fixtures', assets['fixtures.json'])]:
        if name in ('minus', 'five'):
            q, c = (3, -1) if name == 'minus' else (5, 1)
            seeds = [(q - 2) * x + c for x in range(1, 4097) if domain((q - 2) * x + c, q, c)]
            require([h['z0'] for h in rows] == seeds, 'complete control input grid')
            require(all((h['q'], h['c'], h['a']) == (q, c, None) for h in rows), 'control map identity')
        values = []
        for h in rows:
            require(h['cap'] == 10000, 'production cap identity')
            values.append(check_history(h, candidates))
        totals[name] = dict(histories=len(rows), statuses=dict(Counter(h['status'] for h in rows)),
                            blocks=sum(v['blocks'] for v in values),
                            max_blocks=max(v['blocks'] for v in values),
                            max_time=max(h['states'][-1]['T'] for h in rows),
                            switches=sum(v['switches'] for v in values),
                            occurrences=sum(v['occurrences'] for v in values))
    fixtures = assets['fixtures.json']
    require([(h['q'], h['c'], h['fixture']['word']) for h in fixtures] == [
        (q, c, w) for q, c in ((3, 1), (3, -1), (5, 1))
        for w in ('2323332223', '23223233', '32332222322')], 'nonvacuous fixture coverage')
    for h in fixtures:
        f = h['fixture']
        require(h['a'] is None and f['prefix'] == '23' and f['terminal_depth'] == 2, 'fixture scope')
        end = 2 + len(f['word'])
        require(h['word'].startswith('23' + f['word']) and h['states'][end]['depth'] == 2,
                'fixture is a real integer occurrence with its preceding prefix')
        require(any(r['start'] == 2 and r['word'] == f['word'] for r in h['occurrences']), 'fixture pullback retained')
    anchor = next(h for h in assets['control_minus.json'] if h['z0'] == 4)
    require(len(anchor['probes']) == 1 and anchor['probes'][0]['status'] == 'zero', 'zero-form control retained')
    require(totals['family']['histories'] == 75 and totals['family']['statuses'] == {'exit': 75},
            'complete family exit coverage')
    require(totals['family']['occurrences'] == 0 and totals['family']['max_time'] == 8,
            'finite nonoccurrence and maximum future time')
    require(all(h['states'][-1]['T'] < h['z0'].bit_length() and h['states'][-1]['T'] < 4 * h['a']
                for h in main), 'finite restricted future inequalities')
    return totals
