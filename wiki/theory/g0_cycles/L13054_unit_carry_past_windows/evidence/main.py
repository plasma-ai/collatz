"""Check unit-carry ordinary past windows and the finite height filter.

From the repository root run:
  uv run --no-sync python -O <this evidence directory>/main.py

Only the Python standard library and repository tools are required. The
full and --quick modes both recompute all paired after-one past pairs
through length14, all declared finite inverse graphs, twenty explicit
common-history and thirty-four mixed-history windows, and eight native
controls. Arithmetic is integral or rational. Every numerical graph guard
fails the run; no edge is discarded to obtain a finite certificate. Output
is disposable. This does not prove the all-height source-past exclusion,
paired return order, or absence of nontrivial positive cycles.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from unit_pasts import (common_window, control_cycles, grammar_check,
                        height_census, inverse_graph, mixed_window)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        grammar = grammar_check()
        census = height_census(14)
        finite = [inverse_graph(h) for h in range(1, 126, 4)]
        comparisons = [inverse_graph(h) for h in (237, 773, 777, 993)]
        common = [common_window(n, j) for n in range(1, 5) for j in (1, 2, 3, 6, 12)]
        mixed = [mixed_window(w) for row in census['rows'][:8] for w in row['first']]
        controls = control_cycles()
    except ValueError as error:
        checker.check('exact arithmetic and domain obligations', False, str(error))
        return checker.finish()
    checker.check('whole-word grammar agrees through length ten', grammar == 2046)
    checker.check('all stated past-word pairs recomputed',
                  census['checked_pairs'] == 41000
                  and [row['words'] for row in census['rows']]
                  == [1, 2, 2, 3, 5, 7, 10, 15, 22, 32, 47, 69, 101, 148])
    last = census['rows'][-1]
    checker.check('depth fourteen covers every class with the stated minimum',
                  (last['pairs'], last['classes'], last['minimum_height'])
                  == (21904, 17345, 777))
    checker.check('least-height witness has its full two past words',
                  last['first'][0][:3]
                  == (777, tuple(map(int, '11222212211222')),
                      tuple(map(int, '12211222222222'))))
    checker.check('finite graphs exhausted without a boundary or directed cycle',
                  len(finite) == 32 and all(not r['boundaries'] and r['acyclic'] for r in finite))
    checker.check('four small heights complete the below-777 source filter',
                  [r['height'] for r in finite[:4]] == [1, 5, 9, 13]
                  and all(not r['boundaries'] and r['acyclic'] for r in finite[:4]))
    checker.check('direct inverse paths calibrate the height minima',
                  [r['longest_past'] for r in comparisons] == [12, 5, 14, 16]
                  and all(not r['boundaries'] and r['acyclic'] for r in comparisons))
    checker.check('twenty whole common-history windows replay literally',
                  len(common) == 20 and all(r['final_carry_sign'] == -1 for r in common))
    checker.check('named ordinary witness fixes the height and coordinate convention',
                  (common[0]['height'], common[0]['x'], common[0]['old_x']) == (17, 353, 417))
    checker.check('thirty-four mixed histories have actual pasts and futures', len(mixed) == 34)
    checker.check('all eight native signed and multiplier controls close', len(controls) == 8)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    data = {'grammar_cases': grammar, 'census': census, 'finite_graphs': finite,
            'direct_comparisons': comparisons, 'common_windows': common,
            'mixed_windows': mixed, 'controls': controls,
            'uniform_height_exclusion': False, 'whole_cycle_exclusion': False}
    (output / 'checks.json').write_text(json.dumps(data, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
