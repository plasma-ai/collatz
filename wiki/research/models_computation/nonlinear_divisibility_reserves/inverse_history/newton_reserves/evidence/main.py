"""Exact author evidence for actual-history Newton reserves.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py

Default and --quick run all seven deterministic legs. --part selects one.
Integer and Fraction arithmetic reconstructs literal native paths, unique
inverse roots, Newton carries, the complete small-root exceptions to the
bounded-switch theorem, and the retained counterexamples. Finite first tests
of the unbounded-switch and current-size candidates remain explicitly finite.
There is no optimizer, network, prior success dependency, or Lean input.
Expected runtime is under a minute. Universal contraction and growth arguments
are in the mathematical pages; no global floor or Collatz solution is checked.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    current_envelope,
    current_size,
    forcing,
    max_reserve,
    newton,
    normal_form,
    root_reserve,
)

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
LEGS = {
    'normal_form': normal_form.run,
    'newton': newton.run,
    'root_reserve': root_reserve.run,
    'current_size': current_size.run,
    'max_reserve': max_reserve.run,
    'current_envelope': current_envelope.run,
    'forcing': forcing.run,
}


def witness_checks(name, result, checker):
    fixtures = json.loads((BASE / 'assets/witnesses.json').read_text())
    if name == 'normal_form':
        checker.check(
            'declared native dictionary coverage',
            all(
                result[k]['literal_edges'] == 7172
                and result[k]['finite_band_checks'] == 8192
                for k in normal_form.SPECS
            ),
        )
        checker.check(
            'four literal control cycles and halt rejection',
            result['signed_and_quinary_cycles'] == 4 and result['halted_one_rejected'],
        )
    elif name == 'max_reserve':
        expected = {'ge': (9, 0), 'nine': (6370, 2120), 'eleven': (29, 0)}
        for kind, counts in expected.items():
            row = result[kind]['finite_exceptions']
            checker.check(
                f'{kind} complete finite exception coverage',
                (row['actual_roots'], row['literal_edges']) == counts,
            )
        checker.check(
            'nine-map finite exception minimum',
            result['nine']['finite_exceptions']['min_covered_floor'] == '15',
        )
    elif name == 'current_envelope':
        actual = result['nine_native_counterexample']
        retained = fixtures['nine_current_counterexample']
        checker.check(
            'retained literal current-size counterexample',
            json.loads(json.dumps({key: actual[key] for key in retained})) == retained,
        )
    elif name == 'forcing':
        retained = fixtures['forcing_prefix']
        checker.check(
            'retained genuine prefix and exact nonbinary failure',
            json.loads(json.dumps({key: result[key] for key in retained})) == retained,
        )


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', choices=list(LEGS))
    args = parser.parse_args()
    checker = Checker()
    for name, function in LEGS.items():
        if args.part is not None and name != args.part:
            continue
        try:
            result = function()
            output = BASE / 'output'
            output.mkdir(exist_ok=True)
            (output / (name + '.json')).write_text(json.dumps(result, indent=2) + '\n')
            checker.check(name, True)
            witness_checks(name, result, checker)
        except (ArithmeticError, ValueError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
