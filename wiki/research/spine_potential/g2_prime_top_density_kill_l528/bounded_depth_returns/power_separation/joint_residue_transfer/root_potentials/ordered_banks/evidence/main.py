# evidence: full
"""Exact evidence for full-bank height and ordinary-source coupling.

Reconstructs literal-power and near-power pair-loss witnesses; the complete
64-bit source census; fixed power, periodic and nonpower fixtures; least-core
tests through twelve blocks; full-bank valuations and contiguous merges; flat
cores and the endpoint-precision counterexample. These finite checks neither
certify the imported Subspace Theorem nor prove a uniform arbitrary-run bound.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import banks, structure
from util.common import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    records = {}

    def leg(name, run):
        try:
            records[name] = run()
            checker.check(name, bool(records[name]))
            return records[name]
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return None

    rows = leg('literal_power_pair_loss', banks.power_triplets)
    if rows:
        checker.check('power_parameter_pins', [r['a'] for r in rows[:4]]
                      == [4966,1126,8646,233926])
        checker.check('power_unbounded_loss_samples', rows[-1]['loss_to_best_pair'] == 96)
    leg('near_power_pair_loss', banks.triplets)
    rows = leg('complete_source_census', banks.census)
    if rows:
        checker.check('census_scope', rows['nodes'] == 720095
                      and rows['accepted_with_a_three_run'] == 135152)
        checker.check('census_witness', rows['worst']['source'] == 5450174385414185704
                      and rows['worst']['word'] == '3'*15+'2'
                      and rows['worst']['time'] == 63 and rows['worst']['loss'] == 66)
    leg('complete_fixed_futures', banks.fixtures)
    rows = leg('least_core_envelope_tests', banks.coupled_source_test)
    if rows:
        checker.check('least_core_scope', rows['word_terminal_pairs'] == 16382
                      and rows['least_cores_tested'] == 274926)
    rows = leg('short_run_seed_tests', banks.repairs)
    if rows:
        checker.check('short_run_scope', rows['sources'] == 5482
                      and rows['two_run_cuts'] == 6725 and rows['three_run_cuts'] == 6736)
    leg('signed_quinary_and_coefficient_controls', banks.controls)
    rows = leg('ordered_bank_structure', structure.structures)
    if rows:
        checker.check('structure_scope', rows['cases'] == 3570
                      and rows['contiguous_partitions'] == 19194
                      and rows['nonzero_subsums'] == 3150)
    rows = leg('flat_core_family', structure.flat)
    if rows:
        checker.check('flat_core_pins', [r['m'] for r in rows[:4]]
                      == [95,8927,516831,212329183] and rows[-1]['flat_cuts'] == 65)
    rows = leg('compatible_core_refinement', structure.monotone)
    if rows:
        checker.check('refinement_scope', rows == {
            'compatible_edges':4572,'flat_edges':403,'strict_jumps':4169})
    rows = leg('uniform_cost_first_test', structure.uniform)
    if rows:
        checker.check('uniform_cost_scope', rows['total'] == 138590
                      and rows['zero_constant_t_failures'] == [])
        checker.check('endpoint_precision_counterexample', rows['zero_constant_q_failures'] == [{
            'word':'332223333','terminal':2,'m':4,'source':206886632,
            'h0':638539,'q':36,'time':33,'k':2}])
    row = leg('literal_counterexample_replay', lambda: structure.bank(
        206886632, tuple(map(int,'332223333')), 2))
    if row:
        checker.check('counterexample_endpoint', row['z'] == 6802251548
                      and row['x'] == 17853885105709084641
                      and row['total'] == 17853884861392093184)
    leg('ordered_bank_required_fixtures', structure.fixtures)
    checker.check('all_internal_guards', checks.passed)
    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(records, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
