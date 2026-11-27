"""Exact complete-return certificates, including a finite-space minimum enclosure.

Default and --quick agree. Requires installed numpy/scipy and tools; no search,
floating optimization, Haar quadrature or file output. All norms include the
multiplier and entire product. Run single-threaded under a 4 GiB memory ceiling.
"""

import json
from fractions import Fraction as F
from pathlib import Path
from tools import evidence_parser
from util.checks import checker, check
from util.polynomials import (
    energy,
    norm2,
    orbit,
    parse,
    product,
    scalar_run,
    run_case,
    one_step,
    complete_next,
)
from util.full_support import full_run
from util.zero import zero_run

evidence_parser(__doc__).parse_args()
assets = Path(__file__).parent / 'assets'
certs = json.loads((assets / 'return_trials.json').read_text())
check(
    'three fixed source-return comparisons',
    [(c['source'], c['old_cut'], c['new_cut']) for c in certs]
    == [(3, 2, 5), (65535, 23, 26), (27, 2, 4)],
)


def compare(actual, expected, keys):
    for key in keys:
        check('exact certificate field ' + key, actual[key] == expected[key])


for cert in certs:
    n, oldN, newN = cert['source'], cert['old_cut'], cert['new_cut']
    rows = cert['old_polynomial']
    h, den = parse(rows)
    check(
        'old origin and analytic zero row',
        h.get((0, 0)) == den and all(t > 0 or (t, x) == (0, 0) for t, x in h),
    )
    next_cut = complete_next(orbit(n, newN + 3), oldN)
    if n == 3:
        check(
            'cut five stops at the last even state before the next odd',
            next_cut == newN + 1 and orbit(n, newN + 1)[-2:] == [2, 1],
        )
    else:
        check('complete following odd/even return including next odd', next_cut == newN)
    scalar = scalar_run(str(n), n, oldN, newN, h, den)
    compare(
        scalar,
        cert['scalar'],
        (
            'old',
            'forced',
            'final',
            'full_gradient_terms',
            'gradient_zero_time_terms',
            'full_last_time',
            'zero_row_l1',
        ),
    )
    _, _, joint = run_case(str(n), n, oldN, newN, h, den)
    compare(
        joint, cert['joint'], ('old_energy', 'forced_energy', 'independent_sum_energy')
    )
    for block in ('time', 'zero', 'joint'):
        compare(
            joint[block],
            cert['joint'][block],
            ('energy', 'saving', 'coefficients', 'time_zero_l1', 'full_last_time'),
        )
    check(
        'independent block savings are not the joint saving',
        joint['independent_sum_energy'] != joint['joint']['energy'],
    )
    zero = zero_run(str(n), n, oldN, newN, rows, cert['zero'])
    compare(
        zero,
        cert['zero'],
        (
            'old',
            'forced',
            'final',
            'before_zero',
            'time_modes',
            'zero_modes',
            'final_product_terms',
            'full_last_time',
            'zero_row_l1',
        ),
    )
    full = full_run(str(n), n, oldN, newN, rows, cert['full_support'])
    compare(
        full,
        cert['full_support'],
        (
            'old',
            'forced',
            'final',
            'minimum_lower',
            'residual_squared',
            'support_size',
            'product_rows',
            'full_last_time',
            'zero_row_l1',
        ),
    )
    check(
        'finite optimized class still has a positive return cost',
        F(full['minimum_lower']) > F(full['old']),
    )
    check(
        'trial zero row has exactly zero logarithmic mean', F(full['zero_row_l1']) < 1
    )
    if n == 65535:
        check(
            'full deep enclosure and zero row',
            F(full['minimum_lower']) == F(19669813082909600471, 10**18)
            and F(full['final']) == F(19669813082912837633, 10**18)
            and F(full['old']) == F(23796585862173137, 1250000000000000)
            and F(full['minimum_lower']) - F(full['old']) > F(253, 400)
            and full['support_size'] == 48120
            and full['full_last_time'] == 72
            and F(full['zero_row_l1']) == F(818588467, 10**9),
        )

spatial = json.loads((assets / 'spatial_trials.json').read_text())
for rows, cert in zip(spatial['polynomials'], spatial['cases']):
    h, den = parse(rows)
    xs = orbit(cert['source'], cert['cut'])
    check('spatial initial complete norm', energy(h, den, xs) == F(cert['initial']))
    for expected in cert['steps']:
        h, den, actual = one_step(h, den, xs)
        compare(
            actual,
            expected,
            ('k', 'r', 'old', 'new', 'full_last_time', 'terms', 'time_zero_terms'),
        )

transport = spatial['transport']
h, den = parse([(j, 2 * j, str(F(-3, 8) ** j)) for j in range(5)])
check('spatial transport old norm', energy(h, den, orbit(3, 2)) == F(transport['old']))
check(
    'spatial transport forced norm',
    energy(h, den, orbit(3, 5)) == F(transport['forced']),
)
for expected in transport['steps']:
    h, den, actual = one_step(h, den, orbit(3, 5))
    compare(
        actual,
        expected,
        ('k', 'r', 'old', 'new', 'full_last_time', 'terms', 'time_zero_terms'),
    )
check(
    'spatial transport final complete cost',
    energy(h, den, orbit(3, 5)) == F(transport['final']),
)

# Whole small zero-row correction; every product row remains in the norm.
h = {(0, 0): 209, (0, 1): 12, (1, 2): -45, (1, 3): -48, (2, 5): -29}
check(
    'small exact Schur improvement',
    energy(h, 209, orbit(3, 3)) == F(714, 209) < F(24, 7),
)
check('small terminal row', max(t for t, x in product(h, orbit(3, 3))) == 4)
check('small zero-row normalization', F(12, 209) < 1)

# A parameter-Hardy trial need not lie in the bidisk polynomial class.
h, den = parse([(j, -2 * j, str(F(-3, 8) ** j)) for j in range(9)])
check(
    'spatial Laurent complete trial below isolated bidisk origin',
    energy(h, den, orbit(4, 2)) < 3,
)
for a, c, n, period in ((3, 1, 1, 2), (3, -1, 1, 1), (3, -1, 5, 3), (5, 1, 13, 7)):
    check(
        'periodic complete control',
        energy({(0, 0): 1, (period, 0): -1}, 1, orbit(n, 30, a, c)) == 2 + 2 * period,
    )
check(
    'source 27 initial run is not pd',
    3 * ((28 & -28).bit_length() - 1) == 6
    and 3 * ((32 & -32).bit_length() - 1) - 6 == 9,
)
raise SystemExit(checker.finish())
