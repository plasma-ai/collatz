"""Exact occupation-vector checks for the combined countable reset grammar.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import Counter
from fractions import Fraction
from util.heads import A, M, O, core, correction, eligible
from util.excursions import fast_q, height, parameters, reset
from util.record_checks import clean, norm, plus
from util.blocks import block_length, block_reset

def advance(g):
    out = Counter()
    for x, a in g.items():
        y = fast_q(x)
        if y != O:
            out[y] += a
    return clean(out)

def main():
    sources = [(19, 1), (4, 28735), (3, 1), (5, 1), (13, 1), (253, 1)]
    for r in (13, 253):
        x = (r, 1)
        sources.append(reset(x)[0])
        sources.append((1, (2 * height(x) - 1) // 3))
    labels = [{'source': x, 'state': x, 'record': height(x), 'weight': Fraction(1, (1 << x[0]) * x[1] ** 2), 'charge': 0, 'events': []} for x in sorted(set(sources))]
    original = Counter({d['state']: d['weight'] for d in labels})

    def choose(x, record):
        if x == O or not core(x):
            return None
        par = parameters(x)
        if par and par[1] >= par[0]:
            d = par[0]
            p, g = reset(x)
            if 9 ** d * height(p) <= 8 ** d * record:
                return (p, g, d, 'excursion')
        if eligible(x):
            p, g = correction(x)
            if M * height(p) <= A * record:
                return (p, g, 1, 'W')
        k = block_length(x)
        if k:
            p, g = block_reset(x)
            if 9 ** k * height(p) <= 8 ** k * record:
                return (p, g, k, 'OOE')
        return None

    def resets(time):
        total = Counter()
        for d in labels:
            while True:
                selected = choose(d['state'], d['record'])
                if selected is None:
                    break
                p, g, charge, kind = selected
                d['events'].append({'time': time, 'kind': kind, 'charge': charge, 'from': d['state'], 'to': p})
                d['charge'] += charge
                d['state'], d['record'] = (p, height(p))
                require(9 ** d['charge'] * height(p) <= 8 ** d['charge'] * height(d['source']), "grammar_checks: 9 ** d['charge'] * height(p) <= 8 ** d['charge'] * height(d['source'])")
                require(norm(g) <= 8 * charge, 'grammar_checks: norm(g) <= 8 * charge')
                for z, a in g.items():
                    total[z] += d['weight'] * a
        return clean(total)
    initial = resets(-1)
    pulses = [[initial, initial.copy()]]
    original_occ, altered_occ = (Counter(), Counter())
    max_collision = 0
    max_error = Fraction(0)
    for horizon in range(1, 401):
        original_occ = plus(original_occ, original)
        physical, multiplicity = (Counter(), Counter())
        for d in labels:
            if d['state'] != O:
                physical[d['state']] += d['weight']
                multiplicity[d['state']] += 1
        max_collision = max(max_collision, max(multiplicity.values(), default=0))
        altered_occ = plus(altered_occ, physical)
        expected, spent = (Counter(), Fraction(0))
        for pulse in pulses:
            pulse[1] = advance(pulse[1])
            expected = plus(expected, plus(pulse[0], pulse[1], -1))
            spent += norm(pulse[0])
        error = plus(original_occ, altered_occ, -1)
        require(error == expected and norm(error) <= 2 * spent, 'grammar_checks: error == expected and norm(error) <= 2 * spent')
        max_error = max(max_error, norm(error))
        original = advance(original)
        for d in labels:
            d['state'] = fast_q(d['state'])
        new = resets(horizon - 1)
        if new:
            pulses.append([new, new.copy()])
    out = {'horizons': 400, 'sources': len(labels), 'max_labels_at_one_state': max_collision, 'max_occupation_difference_l1': str(max_error), 'all_absorbed': all((d['state'] == O for d in labels)), 'labels': [{k: v for k, v in d.items() if k != 'weight'} for d in labels], 'all_identity_checks_passed': True}
    print(json.dumps({k: v for k, v in out.items() if k not in ('labels', 'max_occupation_difference_l1')}, indent=2))
