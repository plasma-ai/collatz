"""Author evidence for source-dependent carry lifts and their exact scopes.

From the repository root run this file with uv run --no-sync python -O.
The complete default verifies L12272's native lift interface, L12273's
coordinated identity and finite checks of its all-depth tail proof, and
L12274's prescribed-depth counting examples. It also reruns the scoped
recoding, source-guard, price, insertion-language and control regressions
in the two owning research pages. Infinite statements use their written
proofs. No all-source supplier, pillar or Collatz conclusion is checked.
Required inputs are the sibling late_boundary/assets/fixed_source.json and
late_donors/assets/{long_words,power_words}.json. All other data are generated.
No huge power 2^N or 3^A is materialized. Standard library and tools.Checker
are sufficient. Reports go only to ignored output/. There is no quick mode
or cached PASS input. Each guard remains active under python -O.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import hensel, interacting, intercalation, press_checks, seed_checks

HERE = Path(__file__).resolve().parent
FIXED_SOURCE = HERE.parent/'late_boundary/assets/fixed_source.json'


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    data = json.loads(FIXED_SOURCE.read_text())
    if not checker.check('fixed_original', data['j'] ==
        1459496671757834122103436258709470307111638647474261862182822545006511862668855
        and (data['N0'], data['P'], data['D'], data['C0']) ==
        (181549864782, 188286357654, 3**23, 452462283127),
        'the literal ordinary original in the written statement'):
        return checker.finish()
    output = HERE/'output'
    output.mkdir(exist_ok=True)

    def run(name, function, predicate):
        try:
            result = function()
            passed = predicate(result)
            (output/(name+'.json')).write_text(json.dumps(result, indent=2)+'\n')
        except Exception as error:
            checker.check(name, False, str(error))
            return False
        return checker.check(name, passed, 'coverage or named witness mismatch')

    legs = [
        ('two_block_lift', hensel.run_checks,
         lambda r: [x['b'] for x in r['fixed_source_lifts']]
         == [20, 2, 218, 17228, 2103626, 16764815648]
         and all(x['price'].startswith('fails') for x in r['fixed_source_lifts'])
         and any(x['b'] == 22 and x['Q'] == 35377801762842368204092
                 for x in r['literal_lifts'])),
        ('word_recode_and_bounded_panels', interacting.run_checks,
         lambda r: r['disjoint_and_overlap']['exact_disjoint_tests'] == 10394
         and all(len(x['congruent_words']) == 1 for x in r['grouped_critical'])
         and r['two_blocks_fixed']['native_canonical_endpoints'] == 3312
         and r['two_blocks_fixed']['max_observed_odds'] == 12
         and not r['two_blocks_fixed']['hits']
         and r['two_blocks_calibration']['native_canonical_endpoints'] == 761
         and not r['two_blocks_calibration']['hits']
         and r['retained_payer']['E_blocks'] == 11
         and r['retained_payer']['partial_O']
         and r['early_guard']['guard_j'] == [25, 27]
         and not r['early_guard']['fixed_source']['pays_guard']),
        ('seed_carries_and_guard_rigidity', seed_checks.run_checks,
         lambda r: [x['difference_v2'] for x in r['pairs']] == [4, 5]
         and [x['source_odds'] for x in r['pairs']] == [32, 87]
         and [x['suffix_carry_unit'] for x in r['pairs']] == [-9, 0]
         and all(x['pays'] for x in r['rebase_price_rows'][:20])
         and not r['rebase_price_rows'][20]['pays']
         and not r['source_first_256_has_EE'] and len(r['controls']) == 4),
        ('bounded_insertion_language', intercalation.run_checks,
         lambda r: r['calibration']['hit']['O'] == 27
         and r['calibration']['hit']['E'] == 13
         and r['calibration']['states_created'] == 521
         and r['fixed_small']['complete']
         and r['fixed_small']['hit'] is None
         and r['fixed_small']['states_created'] == 5037),
    ]
    for leg in legs:
        if not run(*leg):
            return checker.finish()
    # The transfer module keeps its input dependency explicit.
    if not run('coordinated_transfer_tails_and_counting',
               lambda: press_checks.run_checks(FIXED_SOURCE),
               lambda r: r['single_transfer']['redistributions'] == 338
               and r['coordinated_transfer']['coefficient_checks'] == 44
               and r['three_E_classification']['three_E_positions'] == [[0, 0, 3]]
               and [x['O'] for x in r['fixed_credit_counting']['witnesses']] == [553, 788, 1148]
               and r['post_transfer']['ordinary_nonexceptional_checks'] == 440
               and len(r['control_cycles']) == 4):
        return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
