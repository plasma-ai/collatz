"""Recompute the scoped coverage probes; no saved search output is read."""

from fractions import Fraction as Q
from itertools import product

from . import completion_candidates, filter_square, paired_prefix
from . import source_price, two_context_slopes, window_checks


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def retimings(data):
    states = tuple(product((2, 3), repeat=2))
    words = {(2, 2): '110', (2, 3): '011', (3, 2): '1110', (3, 3): '1011'}
    forms = {}
    for state in states:
        a, b = Q(17, 32), Q(-75 if state[0] == 2 else -55, 32)
        row = {(a, b): 0}
        for k, bit in enumerate(words[state][:3], 1):
            a, b = (3*a/2, (3*b+1)/2) if bit == '1' else (a/2, b/2)
            row[a, b] = k
        forms[state] = row
    shifts = set()
    for record in data['records']:
        k = tuple(forms[s][Q(record['slopes'][i]), Q(record['beta'][i])]
                  for i, s in enumerate(states))
        shifts.add(k)
        for (s, t), word in zip(data['edges'], record['code']):
            si, ti = states.index(tuple(s)), states.index(tuple(t))
            require(len(word) == s[0]+1+k[ti]-k[si], 'retimed edge length')
        require(record['smaller_than_A'], 'strict positive source contraction below A')
        require(not record['contained']['D23'] and not record['contained']['A'],
                'absence of a complete D23 or A-image starting language')
        require(Q(record['slopes'][0]) >= Q(17, 32), 'no all-state improvement over B')
    allowed = (((0, 1), (0, 1, 2), (0, 1), (0, 1, 2, 3)) if data['guard'] == 0
               else ((0, 1, 3), (0, 1, 2, 3), (0, 1), (0, 1, 2, 3)))
    require(shifts == set(product(*allowed)), 'complete exact retiming list')
    require(len(shifts) == len(data['records']), 'no duplicate maps')
    return len(shifts)


def run(checks):
    prefix = paired_prefix.predecessor_test()
    local = paired_prefix.window_boundary_test()
    checks.check('prefix transducer, two ordinary guarded sources and local nonbinary windows',
                 prefix['periodic_checks'] == 16380
                 and prefix['guards'] == {'8': 167, '9': 36}
                 and len(prefix['positive_finite_examples']) == 2
                 and [r['digit'] for r in local] == [-1, 2])
    square = filter_square.run()
    checks.check('complete simultaneous F and F-squared graph and contracted acyclicity',
                 square['vertices'] == 65536 and square['edges'] == 230
                 and all(c['size'] == c['edges'] for c in square['recurrent']))
    price = source_price.run()
    checks.check('fixed-source zero-digit branch, exact telescopes and paid excursion',
                 price['blocks'] == 80 and price['zero_refinements'] == 67
                 and price['paid_excursion']['peak_price'] == '51/2'
                 and price['paid_excursion']['peak_inverse_value'] == 34155733832
                 and len(price['same_price_fixture']) == 10)
    windows = window_checks.run()
    checks.check('five short templates and four complete windows on one convergent pair',
                 len(windows['negative_shadow_tests']) == 5
                 and windows['complete_pair'] == {'input': '2^4096', 'output': 3}
                 and [w['steps'] for w in windows['complete_windows']] == [252]*4)
    candidate = completion_candidates.forward_candidates()
    checks.check('all inverse depths through a finite source candidate reduction',
                 candidate['stop'] == 'range' and candidate['last_input'] == 99999
                 and candidate['targets'] == 1515 and candidate['candidates'] == 1590
                 and candidate['hits'] == [])
    for guard, count, tuples in ((0, 48, 167626), (2, 96, 1217723)):
        contexts = two_context_slopes.run(guard)
        if guard == 2:
            require(sum(len(r['contained']['B']) == 4 for r in contexts['records']) == 16,
                    'sixteen B-language retimings from every context')
        checks.check(f'complete two-context varying-slope model with {guard} forced future bits',
                     contexts['slope_tuples'] == tuples and retimings(contexts) == count)
