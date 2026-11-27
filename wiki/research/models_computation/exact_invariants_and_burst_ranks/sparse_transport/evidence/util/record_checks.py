"""Counterexample to an ungated induced clock and exact record-gated occupation checks.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import Counter
from fractions import Fraction
from util.heads import A, K, M, O, core, correction, eligible, pstep, push, qstep

def clean(g):
    return Counter({x: a for x, a in g.items() if a and x != O})

def plus(g, h, sign=1):
    z = g.copy()
    for x, a in h.items():
        z[x] += sign * a
    return clean(z)

def norm(g):
    return sum((abs(a) for a in g.values()))

def reduce(x, record=None):
    events = []
    while x != O:
        if x[0] == 1:
            y, kind = (qstep(x), 'A')
        elif not core(x):
            y, kind = ((x[0] - 1, x[1]), 'B')
        elif eligible(x):
            y, kind = (pstep(x), 'W')
            size = (1 << y[0]) * y[1]
            if record is not None and M * size > A * record:
                break
            if record is not None:
                record = size
        else:
            break
        events.append([x, kind, y])
        x = y
    return (x, record, events)

def induced(source, gate):
    x, record, initial = reduce(source, (1 << source[0]) * source[1] if gate else None)
    seen, events = ({}, [])
    for _ in range(1000):
        key = (x, record)
        if x == O or key in seen:
            break
        seen[key] = len(events)
        qx = qstep(x)
        y, record, path = reduce(qx, record)
        events.append([x, qx, path, y])
        x = y
    return {'source': source, 'gate': gate, 'initial': initial, 'events': events, 'end': x, 'cycle_from': seen.get((x, record))}

def occupation_check():
    modulus = 3 ** 29
    v0 = (K * (A + M) + M * M) * pow(A * A, -1, modulus) % modulus
    unit = v0 + modulus * ((3 - v0) * pow(modulus, -1, 4) % 4)
    sources = [(19, 1), (4, 28735), (5, 1), (2, 7), (1, 349525), (4, unit)]
    labels = [{'source': x, 'state': x, 'record': (1 << x[0]) * x[1], 'weight': Fraction(1, (1 << x[0]) * x[1] ** 2), 'resets': 0} for x in sources]
    original = Counter({d['state']: d['weight'] for d in labels})

    def reset_all():
        k = Counter()
        for d in labels:
            while True:
                x = d['state']
                if x == O or not eligible(x):
                    break
                p = pstep(x)
                height = (1 << p[0]) * p[1]
                if M * height > A * d['record']:
                    break
                p, local = correction(x)
                for z, a in local.items():
                    k[z] += d['weight'] * a
                d['state'], d['record'] = (p, height)
                d['resets'] += 1
                source = d['source']
                require(M ** d['resets'] * height <= A ** d['resets'] * ((1 << source[0]) * source[1]), "record_checks: M ** d['resets'] * height <= A ** d['resets'] * ((1 << source[0]) * source[1])")
        return clean(k)
    pulses = [(-1, reset_all())]
    original_occ, modified_occ = (Counter(), Counter())
    for horizon in range(1, 151):
        original_occ = plus(original_occ, original)
        modified = Counter()
        for d in labels:
            if d['state'] != O:
                modified[d['state']] += d['weight']
        modified_occ = plus(modified_occ, modified)
        expected, spent = (Counter(), Fraction(0))
        for time, k in pulses:
            power = horizon - 1 - time
            if power < 1:
                continue
            tail = k.copy()
            for _ in range(power):
                tail = push(tail)
            expected = plus(expected, plus(k, tail, -1))
            spent += norm(k)
        actual = plus(original_occ, modified_occ, -1)
        require(actual == expected, 'record_checks: actual == expected')
        require(norm(actual) <= 2 * spent, 'record_checks: norm(actual) <= 2 * spent')
        original = push(original)
        for d in labels:
            d['state'] = qstep(d['state'])
        pulses.append((horizon - 1, reset_all()))
    require(all((d['state'] == O for d in labels)), "record_checks: all((d['state'] == O for d in labels))")
    return {'horizons': 150, 'sources': sources, 'resets': [d['resets'] for d in labels], 'occupation_difference_l1': str(norm(plus(original_occ, modified_occ, -1))), 'all_absorbed': True}

def main():
    unsafe = induced((4, 28735), False)
    require(len(unsafe['events']) == 4 and unsafe['cycle_from'] == 0, "record_checks: len(unsafe['events']) == 4 and unsafe['cycle_from'] == 0")
    gated = induced((4, 28735), True)
    require(gated['end'] == O and gated['cycle_from'] is None, "record_checks: gated['end'] == O and gated['cycle_from'] is None")
    out = {'unsafe_induced': unsafe, 'gated_induced': gated, 'physical_time_occupation': occupation_check()}
    print(json.dumps({'unsafe_cycle_length': 4, 'gated_induced_steps_to_absorption': len(gated['events']), 'physical_time_occupation': out['physical_time_occupation']}, indent=2))
