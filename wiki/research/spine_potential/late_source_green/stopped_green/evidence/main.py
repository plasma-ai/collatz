"""Replay exact source reductions, finite Green packets, and scoped failures.

From the repository root: uv run --no-sync python <this path>.
Checks all six rational finite packets, all original/reference prefixes and
boundary coordinates, the complete base below 512 with un-killed cycle tails,
guarded deletion/early-cone controls, the all-block K=9 occupation obstruction,
and the exact depth-12 sparse-policy failure at 63728127. Infinite conclusions
require the separate author proofs; no all-band supplier is certified here.

Python integer/rational arithmetic, sequential, single threaded; normally under
two minutes and below 3 GiB. Required inputs live in assets/. No numerical solver
or cached output is read. Only ignored output/ is written. --quick has the same
exact domain. All checks, including helper failures, remain active under -O.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    data = {}
    flags = ['-O'] if sys.flags.optimize else []
    helpers = ('base_green', 'binary_reduction', 'retarded_certificate',
               'stopped_certificate', 'occupation_obstruction', 'early_cone',
               'shortcut_price_obstruction', 'retarded_controls')
    for name in helpers:
        log_path = output / (name + '.log')
        try:
            with log_path.open('w') as log:
                subprocess.run([sys.executable, *flags,
                                str(HERE / 'util' / (name + '.py'))],
                               check=True, stdout=log, stderr=subprocess.STDOUT)
            checker.check(name + ': exact obligations', True)
            if name != 'base_green':
                data[name] = json.loads(log_path.read_text().splitlines()[-1])
        except Exception as exc:
            checker.check(name + ': exact obligations', False,
                          f'{exc}; fresh details in {log_path}')
    if len(data) != len(helpers) - 1:
        return checker.finish()

    binary = data['binary_reduction']
    checker.check('complete base and guarded finite deletion domain',
                  binary['integer_good_mergers_checked'] == 16384
                  and [r['K'] for r in binary['base']] == list(range(9))
                  and [r['max_hit_1'] for r in binary['base']]
                  == [0, 5, 11, 13, 70, 71, 75, 81, 91])
    ordinary = data['retarded_certificate']
    checker.check('both ordinary packets retain non-descended originals',
                  [(r['K'], r['H'], r['originals_at_or_above_birth_band'],
                    r['outside_cycle'], r['max_state']) for r in ordinary]
                  == [(9, 85, 1, 26, 1367), (12, 90, 16, 724, 75248)])
    stopped = data['stopped_certificate']
    checker.check('four full/residual packets and complete reference clocks',
                  [(r['source_kind'], r['K'], r['H'],
                    r['sources_at_or_above_birth_band'], r['sources_outside_cycle'],
                    r['max_state'], len(r['columns'])) for r in stopped]
                  == [('full', 9, 75, 11, 90, 17860, 17),
                      ('full', 12, 75, 108, 1326, 125252, 48),
                      ('bad', 9, 85, 1, 20, 1367, 12),
                      ('bad', 12, 75, 39, 384, 125252, 33)])
    occupation = data['occupation_obstruction']
    checker.check('occupation count exhausts every possible comparator visit',
                  (occupation['K'], occupation['Y'], occupation['support_size'],
                   occupation['max_comparator_hit_of_Y'],
                   occupation['max_comparator_cycle_time'])
                  == (9, 39365, 49149, 53, 214))
    early = data['early_cone']['rows']
    expected = [(K, H) for K in (0, 1, 2, 4, 8, 9, 12, 16, 20, 24, 28, 32)
                for H in sorted({1, max(1, K), K + 1})]
    checker.check('guarded early-clock domain and sharp fourth power',
                  [(r['K'], r['H']) for r in early] == expected
                  and all(r['capacity_fourth_power'] == '1/24' for r in early))
    sparse = data['shortcut_price_obstruction']
    checker.check('specified sparse-policy scope is preserved',
                  (sparse['E'], sparse['H'], sparse['R'], sparse['endpoint'],
                   sparse['candidate_integers'])
                  == (63728127, 275, 12, 8885169058, 17264))
    controls = data['retarded_controls']
    checker.check('retained originals stay fixed in every control',
                  [r['E'] for r in controls]
                  == [13, 20, 27, 31, 63728127, 81809, 319804831])
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
