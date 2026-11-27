"""Exact inverse-clock examples and actual-source join controls.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/main.py

Both modes check all ranges documented on evidence/_index.md: the full
27 prefix through time 59, every possible improving source for its side
vertices, 39 retained unequal joins, the 39-symbol witness, guarded heads,
periodic controls, and the finite 3000-step multiplier-five prefix.
Only integer/rational arithmetic, standard library, and tools are used.
Runtime is normally below one minute. Exhausted orbit guards fail.
Detailed outputs are disposable. No infinite orbit is certified.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser
from util.joins import run_checks as join_checks
from util.sides import run_checks as side_checks


def main():
    evidence_parser('Exact inverse-clock evidence; both modes are complete.').parse_args()
    check = Checker()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    reports = {}
    for name, run in [('joins', join_checks), ('sides', side_checks)]:
        try:
            reports[name] = run()
        except (RuntimeError, ValueError, KeyError, StopIteration) as error:
            check.check(f'{name}: every exact obligation', False, str(error))
            return check.finish()
        check.check(f'{name}: every exact obligation', True)
        (output / f'{name}.json').write_text(
            json.dumps(reports[name], indent=2) + '\n'
        )

    joins, sides = reports['joins'], reports['sides']
    check.check('first strict gain for 27 is the actual source 15 at time 59',
                joins['27']['first_strict_gain'] == (59, 23, 15, 1, 1))
    check.check('the 39-symbol gain has no positive one-run candidate in its height bound',
                not joins['39_symbols']['one_run_candidates']
                and joins['39_symbols']['Theta'] == 32)
    late = joins['late_high']
    check.check('39 unequal joins refute coverage by a single odd run',
                late['tested'] == 39
                and late['covered_by_strict_one_run_gain'] == 0)
    check.check('the repaired one-even head covers precisely 23 retained owners',
                late['repaired_one_even_heads'] == 23
                and max(late['owner_odd_run_counts']) == 7)
    check.check('the fresh entries from sources through 64 are exactly the retained groups',
                {t: [y for y, _ in values]
                 for t, values in joins['fresh_side_27']['first_entry_groups'].items()}
                == {4: [55], 10: [63], 59: [15, 30, 60]})
    check.check('the finite five-map prefix meets its one-run family only at times 0,1,2',
                [t for t, _ in joins['5map']['highway_hits']] == [0, 1, 2])
    check.check('all fifteen periodic physical-height cases were checked',
                len(joins['periodic']) == 15)
    check.check('all side maxima use the complete positive-source range through 9232',
                sides['27_all_side_maxima']['max_source_enumerated'] == 9232)
    check.check('the guarded early-head family has all 136 specified cases',
                sides['guarded_early_head_family']['exact_replays'] == 136)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
