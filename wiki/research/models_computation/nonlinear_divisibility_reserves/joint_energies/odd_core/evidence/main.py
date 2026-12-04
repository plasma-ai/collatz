"""Replay the finite odd-core fit and its exact global counterexample.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py

Both default and --quick replay all 334 stated core edges, 216 native sources
including all 191 packet edges, literal intermediate guards, both failed
prototype lists, the 541->203 counterexample and 32 creation inputs, and
four signed/quinary control cycles. Arithmetic uses
Python integers and Fraction; no optimizer, network, or stopping-time oracle
is used. The complete terminal machine is read from L9883's retained model.
Expected runtime is a few seconds. This is author evidence for the stated
finite test and native refutation only. The specified 149-term formula
fails globally; general paired-profile construction remains open. The
normalization and lower-bound proofs are separate mathematical arguments.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import pairwise

from util import readout as r

from tools import Checker, evidence_parser


def replay() -> dict[str, object]:
    """Recompute the stated finite successes and native counterexamples."""
    data = json.loads((r.ASSETS / 'tests.json').read_text())
    coefficients, rank = r.candidate()
    even, full = r.lift(rank)
    edges = data['odd_core_edges']
    r.require(
        len(edges) == len({m for m, _, _ in edges}) == 334,
        'declared distinct core coverage',
    )
    core_set = {m for m, _, _ in edges}
    r.require(
        {m for m in range(5, 512, 2) if m % 3} <= core_set,
        'all odd units 5 through 511',
    )
    margins = []
    for m, target, weight in edges:
        r.literal_core(m, target, weight)
        r.require(
            rank(m) >= (2 * m).bit_length() ** 2, 'quadratic floor at tested source'
        )
        margin = rank(m) - rank(target) - weight
        r.require(margin >= 0, 'finite odd-core payment')
        margins.append(margin)
    r.require(min(margins) == 2, 'exact minimum finite margin')
    native, packet = r.expected_sources()
    r.require(
        data['native_sources'] == native and len(native) == 216, 'native coverage'
    )
    r.require(
        len(packet) == len(set(packet)) == 191 and set(packet) <= set(native),
        'all packet edges',
    )
    initial_cores = {n >> r.valuation(n) for n in native if n % 2 == 0} - {1}
    r.require(initial_cores <= core_set, 'native even sources covered by core tests')
    for n in native:
        r.require(n > 1 and n % 3, 'native source and halt guard')
        r.require(full(n) > full(r.model.step(n)), 'literal native strict payment')
        if n % 2 == 0:
            e, k = r.exit_odd(n // 2)
            r.require(even(n) >= even(e) + k + 1, 'compressed even payment')
    for text, values in data['named_rank_values'].items():
        n = int(text)
        r.require([full(n), full(r.model.step(n))] == values, 'named exact rank values')
    for a in (2, 3, 7, 64, 128, 256):
        for m in (1, 5, 7, 13, 31, 89):
            r.require(
                even((2**a) * m) - even((2 ** (a - 1)) * m) == 1,
                'halving normalization',
            )
    r.require(even(2) == 1 and even(1) == rank(1) == 0, 'halt normalization')
    controls = []
    _, arbitrary = r.lift(rank, proving_domain=False)
    for a, c, cycle in r.model.CONTROL_CYCLES:
        drops = []
        for n, target in zip(cycle, cycle[1:] + cycle[:1], strict=True):
            r.require(r.model.step(n, a, c) == target, 'literal control cycle')
            drops.append(arbitrary(n) - arbitrary(target))
        r.require(sum(drops) == 0 and min(drops) <= 0, 'control obstruction')
        controls.append(drops)
    prototypes = json.loads((r.ASSETS / 'prototypes.json').read_text())
    failures = {}
    for name, record in prototypes.items():
        trial = r.prototype(record)
        trial_even, trial_full = r.lift(trial)
        for m, target, weight in record['fit_edges']:
            r.literal_core(m, target, weight)
            r.require(
                trial(m) - trial(target) >= weight, "prototype's stated finite fit"
            )
        for n in native:
            r.require(
                trial_full(n) > trial_full(r.model.step(n)),
                'prototype native first test',
            )
        for row in record['counterexamples']:
            m, target, weight = row['odd_core'], row['target_core'], row['clock']
            r.literal_core(m, target, weight)
            r.require(
                trial(m) - trial(target) == row['drop'] < weight,
                'exact failed prototype',
            )
            e, _ = r.exit_odd(m)
            r.require(
                row['even_source'] == 2 * m and row['even_exit'] == e,
                'compressed counterexample',
            )
            r.require(m in core_set, 'prototype failure included in signed first test')
        for row in record['creation_holdouts']:
            m, target, weight = row['source_core'], row['target_core'], row['clock']
            r.require(m == (row['u'] << row['k']) - 1, 'literal creation family')
            r.literal_core(m, target, weight)
            drop = trial(m) - trial(target)
            r.require(
                drop == row['drop'] and (drop >= weight) == row['passed'],
                'creation holdout verdict',
            )
            r.require(m in core_set, 'creation holdout included in signed first test')
        first = record['counterexamples'][0]
        failures[name] = [first['even_source'], first['even_exit']]
        m = first['odd_core']
        e, k = r.exit_odd(m)
        r.require(
            trial_even(2 * m) < trial_even(e) + k + 1, 'first witness fails full GAP1'
        )
    r.require(
        list(failures.values()) == [[82, 62], [190, 728]],
        'retained competing prototype failures',
    )
    types = Counter(
        (key[2][0] if key[0] == 'guard' else key[0]) for key, _ in coefficients
    )
    r.require(
        dict(types) == {'local': 35, 'mix': 38, 'pair': 25, 'prod': 16, 'wedge': 35},
        'finite feature composition',
    )
    witness = json.loads((r.ASSETS / 'global_failure.json').read_text())
    m, target, weight = witness['core_edge']
    r.literal_core(m, target, weight)
    r.require(
        [rank(m), rank(target), rank(m) - rank(target) - weight]
        == witness['core_values'],
        'exact signed-list global failure',
    )
    r.require(
        all(
            rank(x) >= rank(r.macro(x)[0]) + r.macro(x)[1]
            for x in range(513, m, 2)
            if x % 3
        ),
        'no earlier failure between the fitted range and 541',
    )
    path = witness['literal_path']
    for source, image in pairwise(path):
        r.require(
            source > 1 and source % 3 and r.model.step(source) == image,
            'literal counterexample path and guards',
        )
    r.require(
        [full(x) for x in path] == witness['lifted_values'],
        'exact lifted counterexample values',
    )
    r.require(
        [r.observation(m)[0], r.observation(target)[0]] == witness['states'],
        'actual source and image terminal states',
    )
    creation_failures = []
    creation_count = 0
    for k in witness['creation_k']:
        for u in witness['creation_u']:
            source = (u << k) - 1
            if source < 5 or source % 3 == 0:
                continue
            image, clock = r.macro(source)
            r.literal_core(source, image, clock)
            margin = rank(source) - rank(image) - clock
            creation_count += 1
            if margin < 0:
                creation_failures.append([k, u, margin])
    r.require(
        creation_count == 32 and creation_failures == witness['creation_failures'],
        'complete stated creation test, including all five native failures',
    )
    return {
        'coefficients': len(coefficients),
        'core_edges': len(edges),
        'minimum_margin': min(margins),
        'native_edges': len(native),
        'packet_edges': len(packet),
        'controls': len(controls),
        'prototype_failures': failures,
        'signed_list_failure': witness['core_edge'],
        'creation_failures': creation_failures,
        'scope': 'Finite payment and exact global refutation of this coefficient list.',
    }


def main() -> int:
    """Run the complete exact evidence and propagate every failure."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = replay()
        print(json.dumps(result, sort_keys=True))
        checker.check(
            'exact finite readout, native guards, failed prototypes and controls', True
        )
    except (ArithmeticError, ValueError, KeyError, IndexError, OSError) as error:
        checker.check(
            'exact finite readout, native guards, failed prototypes and controls',
            False,
            str(error),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
