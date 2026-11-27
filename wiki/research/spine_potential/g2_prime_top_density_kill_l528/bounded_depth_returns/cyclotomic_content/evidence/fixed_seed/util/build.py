"""Discovery and serialization for the bounded fixed-seed diagnostic.

The replay module does not import this implementation. All integers are exact.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def valuation(n):
    if not n:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    return (n & -n).bit_length() - 1


def rational(x):
    x = Fraction(x)
    return [x.numerator, x.denominator]


def admissible(z, q, c):
    return (z >= 4 and (z - c) % (q - 2) == 0
            and (z - c) // (q - 2) > 0 and valuation(z) in (2, 3))


def affine(word, q):
    t = o = e = 0
    for digit in word:
        d = int(digit)
        e = q**d * e + 2**(t + d)
        t += d + 1
        o += d
    return t, o, e


def word_data(word, q):
    t, o, e = affine(word, q)
    a = q**o - 2**t
    g = gcd(a, e)
    n = gcd(t, o)
    phi = q**(2 * o // n) + 2**(2 * t // n) if n % 4 == 0 else None
    return dict(word=word, T=t, O=o, E=e, A=a, gcd=g,
                primitive=[a // g, e // g], height=(abs(a) + e) // g,
                positive=abs(a) + e < 2**t * g,
                phi4=phi, full_phi4=phi is not None and e % phi == 0)


def census(q):
    pieces = [str(a) * i + str(b) * j + str(a) * k
              for a, b in ((2, 3), (3, 2))
              for i, j, k in product(range(1, 5), repeat=3)]
    rows = Counter()
    for left, right in product(pieces, repeat=2):
        w = left + right
        if not any(len(w) % p == 0 and w[:p] * (len(w) // p) == w
                   for p in range(1, len(w))):
            rows[w] += 1
    data = [word_data(w, q) for w in sorted(rows)]
    positive = [r for r in data if r['positive']]
    phi = [r['word'] for r in data if r['full_phi4']]
    return dict(q=q, rows=sum(rows.values()), distinct=len(rows),
                positive_rows=sum(rows[r['word']] for r in positive),
                positive_words=[r['word'] for r in positive], phi4_words=phi,
                phi4_rows=sum(rows[w] for w in phi)), data


def state(z, t, o, e, q, c):
    return dict(z=z, T=t, O=o, E=e, depth=valuation(z),
                scale=rational(Fraction(2**t, q**o)),
                terminal=rational(Fraction(2**t * z, q**o)),
                inverse_sum=rational(Fraction(2 * e, q**o)))


def form(z0, raw_a, raw_b, guaranteed):
    g = gcd(raw_a, raw_b)
    a, b = raw_a // g, raw_b // g
    v = a * z0 + b
    h = abs(a) + abs(b)
    m = valuation(v) if v else None
    return dict(raw=[raw_a, raw_b], gcd=g, primitive=[a, b], evaluation=v,
                precision_guaranteed=guaranteed, precision=m, height=h,
                ratio=rational(Fraction(2**m, h)) if v else None,
                status='nonzero' if v else 'zero')


def target(s, d, q, c, seed, power=None):
    cd = q**d - 2**(d + 1)
    theta = -Fraction(c * (cd * s['E'] + 2**(s['T'] + d)), cd * q**s['O'])
    x = seed
    if power is not None:
        theta = 1 + Fraction(22, 7) * theta
        x = power
    n, den = theta.numerator, theta.denominator
    value = x - theta
    v = den * x - n
    return dict(value=[n, den], height=max(abs(n), den),
                primitive=[den, -n], l1_height=abs(n) + den,
                evaluation=rational(value), integer_evaluation=v,
                precision=valuation(v) if v else None,
                status='nonzero' if v else 'zero')


def pullback(states, start, word, q, c, z0):
    s = states[start]
    t, o, e = affine(word, q)
    a = q**o - 2**t
    record = form(z0, a * q**s['O'], a * c * s['E'] + 2**s['T'] * c * e,
                  s['T'] + t)
    return dict(start=start, end=start + len(word), word=word, **record)


def history(z0, q, c, words, cap=10000, a=None):
    if not admissible(z0, q, c) or type(cap) is not int or cap < 0:
        raise ValueError('invalid seed or block cap')
    states = [state(z0, 0, 0, 0, q, c)]
    word = ''
    seen = {z0: 0}
    endpoint = None
    cycle_start = None
    status = 'cap'
    for _ in range(cap):
        s = states[-1]
        d = s['depth']
        numerator = q**d * s['z'] + c * 2**d
        y, remainder = divmod(numerator, 2**(d + 1))
        if remainder:
            raise ValueError('nonintegral block')
        t = s['T'] + d + 1
        o = s['O'] + d
        e = q**d * s['E'] + 2**(s['T'] + d)
        endpoint = state(y, t, o, e, q, c)
        if not admissible(y, q, c):
            status = 'exit'
            break
        word += str(d)
        states.append(endpoint)
        endpoint = None
        if y in seen:
            status = 'cycle'
            cycle_start = seen[y]
            break
        seen[y] = len(states) - 1
    result = dict(q=q, c=c, z0=z0, x0=(z0 - c) // (q - 2), a=a,
                  cap=cap, status=status, word=word, states=states,
                  exit=endpoint, cycle_start=cycle_start)
    switches = []
    signed = variation = Fraction(0)
    beta = {d: -Fraction(c * 2**d, q**d - 2**(d + 1)) for d in (2, 3)}
    coefficient = abs(beta[3] - beta[2]) * (Fraction(22, 7) if a is not None else 1)
    bank = []
    for i, s in enumerate(states):
        if i and s['depth'] != states[i - 1]['depth']:
            old, new = states[i - 1]['depth'], s['depth']
            old_target = target(s, old, q, c, z0)
            new_target = target(s, new, q, c, z0)
            delta = Fraction(*new_target['value']) - Fraction(*old_target['value'])
            row = dict(index=i, old=old, new=new, old_seed=old_target,
                       new_seed=new_target, delta_seed=rational(delta))
            if a is not None:
                power = 3**(3 * a + 2)
                old_power = target(s, old, q, c, z0, power)
                new_power = target(s, new, q, c, z0, power)
                delta *= Fraction(22, 7)
                row.update(old_power=old_power, new_power=new_power,
                           delta_power=rational(delta))
            switches.append(row)
            signed += delta
            variation += abs(delta)
        bank.append(dict(index=i, signed=rational(signed), variation=rational(variation),
                         bound=rational(2 * coefficient * abs(Fraction(*s['terminal']) - z0))))
    result['switches'] = switches
    result['bank_coefficient'] = rational(coefficient)
    result['bank'] = bank
    result['occurrences'] = [pullback(states, i, w, q, c, z0)
                             for w in words for i in range(len(word) - len(w) + 1)
                             if word[i:i + len(w)] == w]
    result['occurrence_counts'] = {
        w: sum(r['word'] == w for r in result['occurrences']) for w in words}
    result['probes'] = []
    return result


def parameters():
    rows = []
    for a in range(6, 1001, 5):
        k = 3 * a + 2
        z, remainder = divmod(7 * (3**k - 1), 22)
        good = not remainder and admissible(z, 3, 1)
        rows.append(dict(a=a, k=k, z=z, remainder=remainder, depth=valuation(z),
                         admissible=good, reason='in_D' if good else 'depth_outside_D'))
    return rows


def fixture_seed(word, q, c):
    """Least positive lattice representative for the word followed by depth 2."""
    t, o, e = affine(word, q)
    modulus = 2**(t + 3)
    z = ((2**t * 4 - c * e) * pow(q**o, -1, modulus)) % modulus
    while not admissible(z, q, c):
        z += modulus
    return z


def produce():
    base, data = census(3)
    five, five_data = census(5)
    candidates = sorted(set(base['positive_words']) - set(base['phi4_words']))
    keep = set(base['positive_words']) | set(five['positive_words']) | set(five['phi4_words'])
    params = parameters()
    main = [history(r['z'], 3, 1, candidates, a=r['a']) for r in params if r['admissible']]
    controls = {}
    for q, c, name in ((3, -1, 'minus'), (5, 1, 'five')):
        controls[name] = [history((q - 2) * x + c, q, c, candidates)
                          for x in range(1, 4097) if admissible((q - 2) * x + c, q, c)]
    anchor = next(h for h in controls['minus'] if h['z0'] == 4)
    anchor['probes'] = [pullback(anchor['states'], 0, '2', 3, -1, 4)]
    fixtures = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for w in ('2323332223', '23223233', '32332222322'):
            forced = '23' + w
            h = history(fixture_seed(forced, q, c), q, c, candidates)
            h['fixture'] = dict(prefix='23', word=w, terminal_depth=2)
            fixtures.append(h)
    config = dict(version=1, parameter_min=6, parameter_max=1000,
                  parameter_modulus=5, parameter_residue=1, control_x_min=1,
                  control_x_max=4096, block_cap=10000,
                  candidates='base_three_positive_without_full_phi4',
                  maps=[[3, 1], [3, -1], [5, 1]])
    return {
        'inputs.json': config,
        'census.json': dict(base=base, five=five, candidates=candidates,
                            base_words=[r for r in data if r['word'] in keep],
                            five_words=[r for r in five_data if r['word'] in keep]),
        'parameters.json': params,
        'histories.json': main,
        'control_minus.json': controls['minus'],
        'control_five.json': controls['five'],
        'fixtures.json': fixtures,
    }
