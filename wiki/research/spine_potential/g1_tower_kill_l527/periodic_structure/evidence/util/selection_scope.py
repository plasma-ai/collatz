"""Check reported finite coverage after all selection legs have recomputed it.

These files are disposable outputs made earlier by this same entry-point run.
The retained inputs are the explicit domains and witnesses below and in each
leg; no cached verdict is used by evidence/main.py.
"""

from __future__ import annotations

import json
from pathlib import Path

from checks import check
from cyclotomic import numerator

OUT = Path(__file__).resolve().parent.parent / 'output'


def read(name):
    return json.loads((OUT / f'{name}.json').read_text())


factor = read('cyclotomic')
expected_pairs = (48400, 3136, 511225, 4, 1, 225)
check(
    tuple(row['counts']['pairs'] for row in factor['equal_clock_pairs'])
    == expected_pairs,
    'complete equal-clock pair domains',
)
for row, expected in zip(factor['arbitrary_splits'], (480700, 19448)):
    check(row['counts']['words'] == expected, 'complete arbitrary-half word domain')
check(
    factor['arbitrary_splits'][0]['counts']['factor_distinct'] == 32,
    'native nonrepeated proper-factor cancellation count',
)
check(
    factor['arbitrary_splits'][0]['counts'].get('closed_distinct', 0) == 0,
    'proper-factor cancellation does not close in the declared domain',
)
w = (1, 1, 1, 3, 6, 2, 5, 7)
check(
    numerator(9, w) == 7184711 == 14753 * 487,
    'named arbitrary-half proper-factor witness',
)
check(
    (1 << sum(w)) - 9 ** len(w) == 14753 * 1631,
    'named witness retains a nontrivial residual denominator',
)

collision = read('factor_collisions')
row = next(r for r in collision if (r['Q'], r['u'], r['n'], r['h']) == (9, 8, 26, 1))
check(
    row['clock']
    and row['seeds'] == 480700
    and row['unordered_distinct_collisions'] == 310,
    'complete native equal-clock collision domain',
)
check(row['closures'] == 0, 'none of these native proper-factor collisions closes')
a = (1, 1, 2, 3, 2, 3, 9, 5)
b = (1, 5, 8, 6, 2, 1, 2, 1)
sa, sb = numerator(9, a), numerator(9, b)
check((sa, sb) == (8455823, 1330322843), 'named distinct equal-clock numerators')
check(sb - sa == 12 * ((1 << 26) + 9**8), 'named factor cancellation')
check(
    (sa + 12 * (1 << 26)) % ((1 << 26) - 9**8) != 0,
    'named cancellation fails the residual closure condition',
)

rec = read('recurrence_lift')
check(
    tuple(
        rec[k]
        for k in (
            'square_identities',
            'critical_valuation_checks',
            'exact_lift_checks',
            'five_checks',
        )
    )
    == (9600, 399, 3405, 3000),
    'complete recurrence and lift domains',
)
check(
    [r['image_size'] for r in rec['images']] == [1, 2, 4, 11, 31, 92, 274, 821],
    'complete fixed-parity square images',
)
check(
    rec['example']['common_residue'] == 190 and rec['example']['next_digits_differ'],
    'exponents two and fifty-six agree exactly through the stated precision',
)
local = read('local_residues')
check(
    len(local) == 24 and sum(r['genuine_cycle'] for r in local) == 2,
    'CRT countermodels are distinguished from the two genuine controls',
)
crt = next(r for r in local if r['d'] == 2 and r['h'] == 2)
check(
    (crt['m'], crt['n'], crt['K0'], crt['K1'], crt['genuine_cycle'])
    == (7, 19, 6, 2, False),
    'named residue-only countermodel fails the edge equalities',
)
tolls = read('toll_lattice')
check(len(tolls) == 27, 'complete specified toll boxes')
for qs, ks, bound, total, hits in (
    ((9, 9), (3, 4), 47, 256, 5),
    ((9, 9, 9), (3, 3, 4), 47, 4096, 13),
    ((3, 3, 3), (2, 2, 2), 1, 1, 1),
):
    r = next(
        r for r in tolls if (tuple(r['Qs']), tuple(r['Ks']), r['B']) == (qs, ks, bound)
    )
    check((r['total'], r['hits']) == (total, hits), 'named exact toll-box control')

power = read('power_lifts')
check(
    power['norms']['counts']
    == {'cases': 56320, 'three_valuation_cases': 5280, 'unit_matches': 0},
    'complete norm domain and same-sign match count',
)
check(power['square_checks'] == 65408, 'complete positive square-lift domain')
parity = read('parity_repunit')
for name, clocks, passes in (
    ('native', 14374, 0),
    ('negative', 3508, 2),
    ('five', 25740, 2),
):
    stats = parity['counts'][name]
    check(
        sum(v for k, v in stats.items() if k.startswith('clocks_')) == clocks,
        'complete finite parity-factor clocks for ' + name,
    )
    check(
        sum(v for k, v in stats.items() if k.startswith('size_')) == passes,
        'finite parity-factor size passes for ' + name,
    )
    check(
        stats.get('first_drop_pass', 0) == passes
        and stats.get('decoder_cycle', 0) == passes,
        'first drop and full decoder are separately checked for ' + name,
    )
check(len(parity['admissions']) == 4, 'all parity-factor admissions retained')
five = next(r for r in parity['admissions'] if r['q'] == 5 and r['eta'] == 1)
check((five['k'], five['w'], five['a0']) == (0, 7, 2), 'odd-excess zero-cut control')
check(
    five['cycle']['word'] == [1, 4, 1, 4] and five['cycle']['banks'] == [1, 3, 1, 3],
    'odd-excess control has the required exact integer cycle',
)
print('Selection identities, finite coverage and named witnesses checked.', flush=True)
