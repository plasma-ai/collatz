"""Exact evidence for paired window lifts and their finite graph supplier.

Both modes check all graphs at depths 1 through 6, the full-conductor lift
identity for every word through seven blocks at depths 1,2,3, rotation
identities through eight blocks, 2000 two-arc cases, the confined-choice
family, and the retained 193361-block cyclic window control. They also
recompute the all-phase N28 calibration, actual-input N12 minima, eight
native controls and the mass-46 small-input sample. Integer and rational
arithmetic certify every asserted property; no sampled entropy is used.
Dependencies: Python standard library, tools.Checker, and the parent
calibration helper. Run: uv run --no-sync python -O followed by this path.
Expected runtime: tens of seconds, below one GiB resident. This checks
finite evidence, not uniform graph nilpotence or the whole paired branch.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
sys.path.insert(0, str(BASE.parent.parent / 'evidence' / 'util'))
from calibration import cylinder_minima
from finite_windows import check_windows
from lift_graphs import check_graphs
from native_controls import check_native_controls
from pure_expansion import check_pure_expansion
from rotation_count import check_rotation_count
from small_inputs import check_small_inputs


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    results = {}
    try:
        results['graphs'] = check_graphs()
        results['rotation_count'] = check_rotation_count()
        results['windows'] = check_windows(BASE / 'assets' / 'window_word.txt')
        results['controls'] = check_native_controls()
        results['expansion'] = check_pure_expansion()
        results['calibration'] = cylinder_minima()
        results['small_inputs'] = check_small_inputs()
    except (ValueError, ArithmeticError, OSError) as error:
        checker.check('exact arithmetic and retained input reconstruction', False, str(error))
        return checker.finish()
    graphs = results['graphs']
    rows = graphs['graph_tests']
    checker.check('same conductor and reduced denominator in all declared lift cases',
                  graphs['full_conductor_checks'] == 9837)
    checker.check('full graphs through depth six have only the base loop',
                  len(rows) == 6 and all(row['cycle_survivors'] == [0] for row in rows))
    checker.check('the finite nilpotence test retains its exact path lengths',
                  [row['longest_acyclic_path'] for row in rows] == [0, 2, 2, 4, 5, 6]
                  and [row['positive_edges'] for row in rows] == [0, 9, 59, 549, 4605, 40821])
    checker.check('range relaxation and naive projection have explicit counterexamples',
                  graphs['relaxed_cycle']['actual_forcing'] == [-5, 15, -32]
                  and graphs['projection_failure']['lower_defect'] == 51
                  and results['expansion']['lift'] == [52, 66])
    rc = results['rotation_count']
    checker.check('multi-arc and exact rotation identities pass their stated domains',
                  rc['two_arc_cases'] == 2000 and rc['exhaustive_rotation_words'] == 9840)
    checker.check('confined binary choices pass all 512 initial cases and the larger samples',
                  len(rc['confined_family']) == 6 and rc['confined_family'][0]['words_tested'] == 512)
    windows = results['windows']
    checker.check('cyclic window witness replays all ordinary past and future blocks',
                  windows['B'] == 193361 and windows['native_block_checks'] == 8507884
                  and windows['sub_B_power_15'])
    checker.check('separate native windows fail the actual gluing equations',
                  windows['nonzero_edge_defects'] == 193310
                  and windows['overlap_quotient_min'] == -2806
                  and windows['overlap_quotient_max'] == 3451)
    last = results['calibration']['census'][-1]
    checker.check('N28, direct N12, and all eight native controls are recomputed',
                  last['words'] == 98289 and last['minimum'] == 7030501611
                  and len(results['controls']) == 8)
    checker.check('small-lift sample has its exact declared counts',
                  results['small_inputs']['totals'] == [0, 6, 36])
    output = BASE / 'output'
    output.mkdir(exist_ok=True)
    for name, value in results.items():
        (output / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
