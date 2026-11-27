"""Variable OOE blocks, complete incoming lists and unequal-time source mergers.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import Counter
from fractions import Fraction
from util.heads import A, M, O, core, correction, eligible, pi, push, qstep, valuation
from util.record_checks import clean, norm, plus
from util.literal import walk

def height(x):
    return (1 << x[0]) * x[1]

def block_length(x):
    if x == O or not core(x):
        return 0
    return valuation(height(x) + 4, 3)[0] // 2

def block_reset(x, k=None):
    maximal = block_length(x)
    if k is None:
        k = maximal
    require(1 <= k <= maximal, 'blocks: 1 <= k <= maximal')
    t = height(x)
    q = (t + 4) // 9 ** k
    require(q % 4 == 0, 'blocks: q % 4 == 0')
    y = 8 ** k * q - 5
    p = pi(y)
    require(0 < y < t - 1 and core(p), 'blocks: 0 < y < t - 1 and core(p)')
    require(9 ** k * height(p) < 8 ** k * t, 'blocks: 9 ** k * height(p) < 8 ** k * t')
    require(walk(y, '110' * k) == t - 1, "blocks: walk(y, '110' * k) == t - 1")
    h, u = p
    require(h == 2 + valuation((1 << 3 * k - 2) * q - 1, 3)[0], 'blocks: h == 2 + valuation((1 << 3 * k - 2) * q - 1, 3)[0]')
    z, local = (p, Counter())
    for _ in range(k):
        require(z != O, 'blocks: z != O')
        local[z] -= 1
        z = qstep(z)
    require(z == x, 'blocks: z == x')
    require(plus(local, push(local), -1) == Counter({x: 1, p: -1}), 'blocks: plus(local, push(local), -1) == Counter({x: 1, p: -1})')
    require(norm(local) == k, 'blocks: norm(local) == k')
    return (p, local)

def incoming(p):
    """Complete finite list for the MAXIMAL-k block reset."""
    h, u = p
    result = []
    if h < 2 or not core(p):
        return result
    n = 3 ** (h - 2) * u + 1
    max_k = valuation(n, 2)[0] // 3
    for k in range(1, max_k + 1):
        q = n // (1 << 3 * k - 2)
        require(q % 4 == 0, 'blocks: q % 4 == 0')
        if valuation(q, 3)[0] > 1:
            continue
        t = 9 ** k * q - 4
        r, v = valuation(t, 2)
        x = (r, v)
        if not core(x):
            continue
        require(block_length(x) == k and block_reset(x)[0] == p, 'blocks: block_length(x) == k and block_reset(x)[0] == p')
        result.append((x, k))
    return result

def all_tail_tests():
    rows = []
    for k in (1, 2, 3, 8, 16, 32, 64):
        for tail in range(10):
            if tail == 0:
                z = 3
            else:
                modulus = 3 ** (tail + 1)
                z = (1 + 3 ** tail) * pow(pow(2, 3 * k + 2, modulus), -1, modulus) % modulus
            x = (2, 4 * 9 ** k * z - 1)
            require(core(x) and block_length(x) == k, 'blocks: core(x) and block_length(x) == k')
            p, g = block_reset(x)
            require(p[0] == 2 + tail, 'blocks: p[0] == 2 + tail')
            require((x, k) in incoming(p), 'blocks: (x, k) in incoming(p)')
            rows.append({'k': k, 'tail': tail, 'source': x, 'target': p, 'correction_norm': norm(g), 'incoming_count': len(incoming(p))})
    mergers = []
    for length in (1, 2, 4, 8, 16, 32):
        y = 16 * 8 ** length - 5
        p = pi(y)
        pre = incoming(p)
        require(len(pre) >= length, 'blocks: len(pre) >= length')
        required = []
        for i in range(1, length + 1):
            x = pi(16 * 9 ** i * 8 ** (length - i) - 5)
            require((x, i) in pre, 'blocks: (x, i) in pre')
            required.append([x, i])
        mergers.append({'length': length, 'target': p, 'inputs': required, 'all_incoming': pre})
    return (rows, mergers)

def labelled_check():
    labels = []
    sources = [(19, 1), (4, 28735), (3, 1), (5, 1), (7, 1), (2, 7)]
    for k in (1, 2, 4, 8):
        sources.append((2, 4 * 9 ** k - 1))
    for i in range(1, 5):
        sources.append(pi(16 * 9 ** i * 8 ** (4 - i) - 5))
    sources = sorted(set(sources))
    for x in sources:
        labels.append({'source': x, 'state': x, 'record': height(x), 'weight': Fraction(1, (1 << x[0]) * x[1] ** 2), 'block_charge': 0, 'w_charge': 0})
    original = Counter({d['state']: d['weight'] for d in labels})

    def resets():
        total = Counter()
        for d in labels:
            while d['state'] != O:
                x = d['state']
                k = block_length(x)
                if k:
                    p, g = block_reset(x)
                    if 9 ** k * height(p) <= 8 ** k * d['record']:
                        d['block_charge'] += k
                    else:
                        break
                elif eligible(x):
                    p, g = correction(x)
                    if M * height(p) <= A * d['record']:
                        d['w_charge'] += 1
                    else:
                        break
                else:
                    break
                d['state'], d['record'] = (p, height(p))
                for z, weight in g.items():
                    total[z] += d['weight'] * weight
                b, w = (d['block_charge'], d['w_charge'])
                require(9 ** b * M ** w * height(p) <= 8 ** b * A ** w * height(d['source']), "blocks: 9 ** b * M ** w * height(p) <= 8 ** b * A ** w * height(d['source'])")
        return clean(total)
    pulses = [[resets(), None]]
    pulses[0][1] = pulses[0][0].copy()
    exact_occ, altered_occ = (Counter(), Counter())
    max_collision = 0
    for horizon in range(1, 301):
        exact_occ = plus(exact_occ, original)
        physical = Counter()
        counts = Counter()
        for d in labels:
            if d['state'] != O:
                physical[d['state']] += d['weight']
                counts[d['state']] += 1
        max_collision = max(max_collision, max(counts.values(), default=0))
        altered_occ = plus(altered_occ, physical)
        expected, spent = (Counter(), Fraction(0))
        for pulse in pulses:
            pulse[1] = push(pulse[1])
            expected = plus(expected, plus(pulse[0], pulse[1], -1))
            spent += norm(pulse[0])
        actual = plus(exact_occ, altered_occ, -1)
        require(actual == expected and norm(actual) <= 2 * spent, 'blocks: actual == expected and norm(actual) <= 2 * spent')
        original = push(original)
        for d in labels:
            d['state'] = qstep(d['state'])
        new = resets()
        if new:
            pulses.append([new, new.copy()])
    require(all((d['state'] == O for d in labels)), "blocks: all((d['state'] == O for d in labels))")
    return {'horizons': 300, 'max_simultaneous_source_labels': max_collision, 'all_absorbed': True, 'labels': [{key: value for key, value in d.items() if key != 'weight'} for d in labels]}

def main():
    tails, mergers = all_tail_tests()
    occupation = labelled_check()
    print(json.dumps({'tail_tests': len(tails), 'merger_multiplicities': [r['length'] for r in mergers], 'occupation_horizons': occupation['horizons'], 'max_labels_at_one_state': occupation['max_simultaneous_source_labels'], 'sources': len(occupation['labels'])}, indent=2))
