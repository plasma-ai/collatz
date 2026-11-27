"""Replay the exact 228-edge feature balance and its finite-machine inputs.

Python integers only; no solver or floating arithmetic. Full and --quick
check the same suite: all 920 zero-coordinate equations, all projective
closure transitions, evaluations at every n from 2 through 9999, the 25
training edges, eight counterexamples, four control cycles, a sparse
projective-orbit scope example, and one resolved stopping-count calibration.
Expected runtime: a few seconds. This is
author evidence for the stated fixed machines, not a global rank search.
"""
from copy import deepcopy
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.replay import balance, controls, models, require, sparse_scope, stopping_calibration

ASSETS = Path(__file__).resolve().parent / 'assets'


def load(name):
    return json.loads((ASSETS / name).read_text())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    data = load('feature_balance.json')
    require(data['tables'] == ['projective_0.json', 'projective_1.json', 'mod8.json'],
            'The three specified table paths')
    machines = [load(name) for name in data['tables']]

    def guard():
        require(machines[2]['transitions'] == [[(3 * r + d) % 8 for d in range(3)]
                                               for r in range(8)],
                'Exact source residue modulo eight')

    def damaged_witness():
        damaged = deepcopy(data)
        damaged['witness'][0][2] += 1
        try:
            balance(damaged, machines)
        except ValueError:
            return
        raise ValueError('Altered balance coefficient was accepted')

    operations = (
        ('exact modulo-eight guard', guard),
        ('all 228 literal edges balance all 920 features', lambda: balance(data, machines)),
        ('altered witness is rejected', damaged_witness),
        ('projective closures, presentations, and failed tropical model',
         lambda: models(load('tropical_model.json'), machines[:2])),
        ('four literal signed and quinary native cycles', controls),
        ('infinite sparse projective-orbit scope example', sparse_scope),
        ('resolved trajectory and free-intercept calibration', stopping_calibration),
    )
    for name, operation in operations:
        try:
            operation()
        except (ValueError, KeyError, TypeError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
