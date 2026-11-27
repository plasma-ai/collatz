"""Exact residue-transfer evidence for L9097--L9102 and their research scope.

Run from the repository root:
  uv run --no-sync python -O <this path>
Default and --quick run the same full finite domains. Expected runtime is a few
minutes, single-threaded, using Python integers/Fractions and the shared Checker.
Every graph is regenerated from its specified rule domain before its potential
is checked; no cached verdict or private input is read. Fixed ordinary path
witnesses are checked from assets without repeating their discovery search.
Outputs go only to ignored output/. The universal cycle selector is not checked
or asserted. Rational and offset controls are never unit-source witnesses.
"""

from __future__ import annotations
import importlib
import json
import sys
from pathlib import Path
from fractions import Fraction
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from audit import CHECK, OUT, need


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    modules = [
        'native_controls',
        'rounding',
        'joint_rounding',
        'fixed_paths',
        'winding',
        'phase_rules',
        'uniform_shifts',
        'joint_shifts',
        'canonical_ternary',
        'ternary_shifts',
        'ternary_triples',
        'small_scales',
        'mixed_charts',
        'excursions',
        'integer_lift',
        'certificates',
    ]
    for name in modules:
        print('Checking', name, flush=True)
        importlib.import_module(name).main()

    def load(name):
        return json.loads((OUT / f'{name}.json').read_text())

    need(
        [r['accepted'] for r in load('rounding')['rows']]
        == [2, 4, 8, 11, 10, 8, 6, 5, 5, 3, 2, 1],
        'canonical single-tile counts',
    )
    need(len(load('joint_shifts')['edges']) == 4284, 'complete stated 59 grammar')
    need(len(load('ternary_triples')['edges']) == 5895, 'complete stated 16/27 grammar')
    need(
        [len(p['edges']) for p in load('small_scales')] == [481, 1380],
        'complete stated small-scale grammars',
    )
    need(
        load('mixed_charts')['single_edges'] == 1621
        and len(load('mixed_charts')['edges']) == 5060,
        'complete stated mixed-chart grammar',
    )
    need(
        load('integer_lift')['counts']
        == dict(
            windows=119,
            ordinary_endpoint_pairs=119,
            three_free_pairs=79,
            decoded_windows=0,
            descends_every_initial_tile=119,
        ),
        'ordinary lift domain and failures',
    )
    need(
        load('integer_lift')['minimum_digits'] == 689,
        'exact retained integer lift height',
    )
    need(
        Fraction(load('winding')['minimum']) > 477, 'exact rational winding lower bound'
    )
    uniform = load('uniform_shifts')
    need(
        uniform['summary']['vertices'] == 1362
        and uniform['summary']['edges'] == 1200
        and uniform['summary']['max_b'] == 21,
        'complete single-tile shift domain',
    )
    for panel in load('phase_rules'):
        need(
            panel['decoded']['all_cyclic_windings_zero']
            and panel['compared']['all_cyclic_windings_zero'],
            'canonical grammar closed-walk potentials',
        )
    phase = load('phase_rules')
    need(
        phase[0]['decoded']['edges'] == 148
        and phase[0]['compared']['edges'] == 142
        and phase[2]['decoded']['edges'] == 80
        and phase[2]['compared']['edges'] == 79,
        'stated canonical grammar counts',
    )
    for panel, compared, cutoff in zip(load('small_scales'), [379, 1267], [117, 546]):
        need(
            panel['panels'][1]['summary']['edges'] == compared
            and panel['panels'][1]['summary']['max_threshold'] == cutoff,
            'small-scale comparison panel',
        )
    triple = load('ternary_triples')
    need(
        triple['panels'][1]['summary']['edges'] == 5268
        and triple['panels'][1]['summary']['max_threshold'] == 935,
        'ternary comparison panel',
    )
    mixed = load('mixed_charts')
    need(
        len(mixed['vertices']) == 609
        and mixed['panels'][1]['summary']['edges'] == 4747
        and mixed['panels'][1]['summary']['max_threshold'] == 308
        and mixed['panels'][2]['summary']['edges'] == 4679,
        'mixed-chart panel scopes',
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
