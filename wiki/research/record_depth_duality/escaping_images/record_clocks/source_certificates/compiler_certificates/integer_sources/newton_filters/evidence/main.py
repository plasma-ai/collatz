"""Exact finite evidence for source-paid mixed finite-difference filters.

Checks the sharp binary error formula, integral cone identities, retained
primitive rays, strict finite separators, symbolic coin factors, balanced
repairs, two placements on one positive source, and the branching avoiding
language. Includes literal 3x-1 and 5x+1 cycles and an infinite unrestricted
8-ary source. Standard library and tools.Checker/evidence_parser only; no LP,
network, output files or floating comparison enters an obligation. The full
run replays the 322124-digit factor; --quick omits that one factor only.
Expected runtime: a few minutes, one thread and below 4 GiB. Finite replay
does not prove the asymptotic arguments, source-specific recurrence or E9.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from util import coins, core, interfaces, repairs

from tools import Checker, evidence_parser

need = core.need


def retained_rays():
    data = json.loads((Path(__file__).parent / 'assets/rays.json').read_text())
    sources = {name: int(g) for name, g in data['binary_sources'].items()}
    tapes = {}
    for name, g in sources.items():
        _, bits = interfaces.native(g, 150)
        need(len(bits) == 150, 'one complete binary fixture')
        tapes[name] = bits
    need('000' not in ''.join(map(str, tapes['no000'])), 'avoiding fixture')
    need(len(data['pure_rays']) == 40, 'full two-fixture pure-ray grid')
    complement_count = 0
    for row in data['pure_rays']:
        support = row['p_support']
        p = [0] * (1 + max(j for j, _ in support))
        for j, coefficient in support:
            need(
                isinstance(coefficient, int) and coefficient > 0,
                'positive integer input',
            )
            p[j] = coefficient
        need(gcd(*p) == 1, 'primitive ray height retained')
        bits = tapes[row['name']]
        g = sources[row['name']]
        core.audit_ray(bits, p, row['q'], row['m'], g=g)
        if row['q'] == 0:
            m = row['m']
            outputs = [
                sum(p[j] * bits[i + j] for j in range(len(p))) for i in range(m + 1)
            ]
            complements = [
                sum(p[j] * (1 - bits[i + j]) for j in range(len(p)))
                for i in range(m + 1)
            ]
            need(
                len(set(complements)) == 1 and outputs[0] + complements[0] == sum(p),
                'feasible positive cone is complement invariant',
            )
            states = core.state_path(g, bits)
            need(
                all(
                    8 * (-1 - states[i + 1]) == 9 * (-1 - states[i]) + 1 - e
                    for i, e in enumerate(bits)
                ),
                'same-source exact reflection',
            )
            complement_count += 1
    need(complement_count == 10, 'all order-zero complement checks')
    digits = []
    z = 166
    for _ in range(100):
        e = (-z) % 8
        digits.append(e)
        z = (9 * z + e) // 8
    need(len(data['unrestricted_pure']) == 8, 'full unrestricted pure grid')
    for row in data['unrestricted_pure']:
        p = [0] * (1 + max(j for j, _ in row['p_support']))
        for j, coefficient in row['p_support']:
            p[j] = coefficient
        core.audit_ray(digits, p, row['q'], row['m'], g=166, digit_bound=7)
    need(len(data['unrestricted_mixed']) == 18, 'full unrestricted mixed grid')
    qualified = 0
    for row in data['unrestricted_mixed']:
        generators = [(z['q'], z['j']) for z in row['generators']]
        weights = [z['weight'] for z in row['generators']]
        result = core.audit_mixed(
            digits, row['m'], generators, weights, g=166, digit_bound=7
        )
        qualified += result['guarded']
    need(qualified == 15, 'exact qualified control rays, other rays remain unqualified')


def separators():
    bits = list(map(int, '101011101'))
    need(core.cylinder(bits) == 83822471, 'strict mixed witness source')
    rows = [
        (4, 5, 2, 3),
        (-14, -18, -9, -11),
        (2, 0, -3, 2),
        (0, -6, 0, 11),
        (-1, 0, 0, 0),
    ]
    expected = [(2, 1, 1, 1, 1), (1, 1, 1, 1), (3, 3, 3), (20, 20), (15,)]
    for q, (row, targets) in enumerate(zip(rows, expected)):
        ds = core.differences(bits, q + 1)
        dots = tuple(sum(row[i] * ds[i + j] for i in range(4)) for j in range(5 - q))
        need(
            dots == targets and min(dots) > 0,
            'every available pure-order column separated',
        )
    mixed = core.audit_mixed(
        bits, 4, [(0, 0), (1, 0), (1, 1), (1, 2), (1, 3)], [1, 2, 2, 1, 1]
    )
    need(
        mixed['c'] == [-1, 0, 1, 0, 1] and int(mixed['state']) == 156532736,
        'exact mixed polynomial and positive native state',
    )
    need(
        mixed['floor'] == '134185503/7649' and mixed['endpoint'] == '241954199',
        'same endpoint and weighted price',
    )
    bits = list(map(int, '1010111'))
    need(core.cylinder(bits) == 2033543, 'smaller pure-order obstruction source')
    for q, row in enumerate([(0, 1, 2, 2), (0, 1, 0, -4), (0, 1, 0, 0)]):
        ds = core.differences(bits, q + 1)
        need(
            all(sum(row[i] * ds[i + j] for i in range(4)) > 0 for j in range(3 - q)),
            'smaller pure-order strict separator',
        )
    bits = list(map(int, '0010111'))
    for q, j in [(0, 0), (1, 0), (1, 1), (1, 2)]:
        ds = core.differences(bits, q + 1)
        need(
            sum(v * ds[i + j] for i, v in enumerate([5, 9, 7])) > 0,
            'order-one short-endpoint obstruction',
        )
    support = [
        91,
        92,
        113,
        171,
        172,
        173,
        174,
        175,
        188,
        189,
        190,
        204,
        205,
        206,
        207,
        219,
        220,
        221,
        222,
        223,
    ]
    zeros = {(n + 1) * (n + 2) // 2 - 1 for n in range(30)}
    bits = [int(i not in zeros) for i in range(272)]
    p = [int(j in support) for j in range(224)]
    need(len(support) == 20, 'sparse-tape height-one counterexample')
    core.audit_ray(bits, p, 0, 48)


def thresholds():
    result = core.formula_audit()
    need(result['checks'] == 640, 'complete sharp-threshold grid')
    need(
        all(
            lo == -core.B(q) and hi == core.B(q)
            for q, (lo, hi) in result['error_extrema'].items()
        ),
        'both exact extremes attained',
    )
    need(core.normal_form() == 420, 'complete integral-normal-form grid')


def delays():
    for a in (3, 5, 9, 17, 33, 65, 71):
        core.delay(a)
    result = repairs.delay_placements()
    need(
        result['length'] == 3177 and result['source_bits'] == 9529,
        'five certificates on the same complete source',
    )


def coin_cases(full):
    cases = [(1, 5), (1, 17), (2, 8), (2, 12), (2, 24), (3, 10), (4, 7)]
    if full:
        cases.append((4, 11))
    for s, t in cases:
        row = coins.audit(s, t)
        need(
            row['strict'] == ((s, t) != (4, 7)),
            'exact finite superiority, including failed small parameter',
        )
        print('coin', row)


def balanced_and_placements():
    for s, t, n in [(1, 5, 120), (2, 8, 2080), (3, 6, 5208), (4, 7, 67256)]:
        row = repairs.balanced(s, t)
        need(
            row['N'] == n and row['order'] == s - 1,
            'balanced complete endpoint and order drop',
        )
    row = repairs.placements()
    need(
        row['N'] == 19500 and row['source_bits'] == 58499,
        'two late placements on one original integer',
    )


def interfaces_and_controls():
    need(
        interfaces.joint() == {'sources': 1024, 'pairs': 46080},
        'full coincidence-transport grid',
    )
    need(
        interfaces.closed_interval()['periodic_words'] == 510,
        'four exceptional integer codes',
    )
    controls = interfaces.controls()
    need(
        [row['path'] for row in controls]
        == [
            [5, 7, 10],
            [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
            [13, 33, 83, 208, 104, 52, 26],
            [17, 43, 108, 54, 27, 68, 34],
        ],
        'complete literal control cycles retained',
    )
    need(
        interfaces.avoidance()['checked_sources'] == 67,
        'branching avoiding family native realizers',
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('Reduced coverage: omitting the 322124-digit coin factor only.')
    checker = Checker()
    clauses = [
        ('sharp difference thresholds and integral normal form', thresholds),
        ('retained integer rays and unrestricted infinite control', retained_rays),
        ('strict mixed extension and sparse-tape counterexamples', separators),
        ('symbolic delay repair and five unchanged-source placements', delays),
        (
            'coin hierarchy, every guard and exact price comparison',
            lambda: coin_cases(not args.quick),
        ),
        (
            'balanced repair and two late unchanged-source placements',
            balanced_and_placements,
        ),
        (
            'exact interfaces, avoiding language and literal control cycles',
            interfaces_and_controls,
        ),
    ]
    for name, run in clauses:
        try:
            run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
