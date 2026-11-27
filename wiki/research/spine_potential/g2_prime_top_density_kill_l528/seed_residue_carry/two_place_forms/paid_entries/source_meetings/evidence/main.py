"""Replay full-price first meetings, normalized sources and arc dictionaries.

Run from the repository root with uv run --no-sync python followed by this path.
The full check is sequential, normally under one minute and under 1 GiB. It
uses exact integers and Fractions, reconstructs every finite witness, and
requires no cached output. It establishes only the finite domains described
in the evidence index; the infinite reductions have separate written proofs.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    values = {}
    jobs = [
        ('arc_checks', 'arc_checks', []),
        ('side_branches', 'side_branches', []),
        ('normalization_transport', 'normalization_transport', [str(output/'side_branches.json')]),
        ('final_scale', 'final_scale', []),
        ('priced_candidates', 'priced_candidates', []),
        ('priced_candidates_signed', 'priced_candidates', ['--signed-prices']),
        ('ensemble_small', 'source_ensemble', []),
        ('ensemble_wide', 'source_ensemble', ['--wide-bank', '--radius', '64', '--carry', '256', '--scale', '32']),
        ('ensemble_normalized', 'source_ensemble', ['--normalized-bank', '64', '--radius', '64', '--carry', '256', '--scale', '32']),
    ]
    for name, module, arguments in jobs:
        if name == 'normalization_transport' and 'side_branches' not in values:
            checker.check('fresh side-branch input required', False)
            continue
        command = [sys.executable]
        if sys.flags.optimize:
            command.append('-O')
        command.extend([str(here/'util'/(module+'.py')), *arguments])
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        checker.check(name+' exact checks', result.returncode == 0, result.stderr[-2000:])
        if result.returncode:
            continue
        try:
            value = json.loads(result.stdout)
            values[name] = value
            (output/(name+'.json')).write_text(result.stdout)
        except (ValueError, TypeError) as error:
            checker.check(name+' produced exact data', False, str(error))
    try:
        arc = values['arc_checks']
        checker.check('four literal language dictionaries',
                      [r['checked_blocks'] for r in arc['language_dictionaries']] == [384]*4)
        checker.check('state-dependent nearest-integer cosets', arc['GE_M_cosets'] == {'0':17,'1':79})
        checker.check('full-class density first test', arc['N3_direct_construction']['classes'] == 144
                      and arc['N3_direct_construction']['witnesses'] == 288)
        checker.check('same-word nonunit obstruction', arc['same_word_splice_guards'] == 1013)
        checker.check('finite carry is a row bound', arc['one_row_transducer']['carry_states'] == 243
                      and arc['one_row_transducer']['checked_inputs'] == 4095)
        side = values['side_branches']
        checker.check('three unchanged complete originals',
                      [(r['first_one_odd'],r['first_one_shortcut']) for r in side['complete_original_histories']]
                      == [(291,536),(668,1205),(837,1548)])
        inherited = side['inherited_witnesses']
        checker.check('all eighteen inherited witnesses are forward states', len(inherited) == 18
                      and all(r['kind'] == 'original_forward_state' and F(r['ratio']) < 1 for r in inherited))
        checker.check('finite families replayed', len(side['mixed_family']) == 65
                      and len(side['source_sibling_packets']) == 71
                      and len(side['second_sibling_family']['cases']) == 33)
        maxima = side['complete_finite_maxima']
        checker.check('complete finite maximum domain', maxima['endpoint_limit'] == 20000
                      and maxima['ordinary_odd_sources'] == 10000 and maxima['literal_states'] == 15876
                      and maxima['resolved_before_leaving_domain'] == 8543
                      and maxima['left_domain_before_resolution'] == 1456)
        second = side['single_sibling_failure']
        checker.check('first-sibling domination counterexample', second['M_original'] == '1'
                      and second['M_first_sibling'] == '1' and F(second['M_next']) == F(3**34,2**53)
                      and second['second_sibling_witness']['m'] == 1819
                      and second['second_sibling_witness']['branch'] == 2)
        rows = side['complete_normalized_sources']
        checker.check('complete paid odd sources for first six steps of 1567',
                      [r['m'] for r in rows[0]['all_paid']] == [703,937,1055,1249,1407])
        checker.check('complete normalized source and exponent lists',
                      [[(r['m'],r['h'],r['d']) for r in row['normalized']] for row in rows]
                      == [[(1055,42,66),(1249,45,71),(1407,43,68)],
                          [(1819,33,52),(1915,38,60),(2047,31,49),(2155,36,57)]])
        unit = next(r for r in maxima['positive_branch_examples'] if r['n'] == 1567)
        checker.check('unit source first strict increase and complete word counts',
                      unit['first_strict_odd_clock'] == unit['original_odd'] == 6
                      and unit['original_halvings'] == 8 and unit['competitor_odd'] == 49
                      and unit['competitor_halvings'] == 75 and unit['target'] == 4465
                      and unit['m'] == 703 and unit['sibling'] == 23813)
        checker.check('native sibling controls', [r['checks'] for r in side['native_controls']] == [3166,3167,3033])
        norm = values['normalization_transport']
        checker.check('whole-price normalizations', len(norm['normalizations']) == 149
                      and norm['unit_normalization']['normalized_m'] == 1055)
        checker.check('signed and native-five normalization',
                      norm['signed_zero_potential_control']['normalized_ratio'] == '9/8'
                      and norm['native_five_control']['normalized_ratio'] == '5/2')
        checker.check('identical-prefix domains', len(norm['noninitial_GE_difference']) == 72
                      and all(not r['lift_integral'] for r in norm['inherited_prefix_transport'])
                      and norm['bit_length_checks'] == 8191
                      and [(r['original'],r['competitor']) for r in norm['unit_packet_identical_lifts']]
                      == [(2089,937),(2785,1249),(3713,1665)])
        final = values['final_scale']
        checker.check('complete final-scale enumeration', final['final_scale_cap'] == 10
                      and [r['candidate_count'] for r in final['cases']] == [2555]*3
                      and [r['exact_final_scale_entries'] for r in final['cases']] == [157,165,157]
                      and [r['old_intermediate_scale_entries'] for r in final['cases']] == [143,145,145])
        checker.check('omitted-entry earlier-prefix tests',
                      [sum(z['complete_prefix_nodes'] for z in r['previously_missed_entries']) for r in final['cases']]
                      == [44,44,61] and all(not r['paid'] for r in final['cases']))
        for name, prices, trials in [('ensemble_small',5,325),('ensemble_wide',512,66048),('ensemble_normalized',76,9804)]:
            ens = values[name]
            retained = [r for r in ens['cases'] if r['case'] in ('K12','K24','K36')]
            checker.check(name+' exact bank and three unchanged histories', ens['price_count'] == prices
                          and len(retained) == 3 and all(r['trials'] == trials for r in retained))
            checker.check(name+' scoped rejection', all(not r['paid'] and not r['survivors']
                          and r['tallies']['alignment_outside_original_horizon'] == 0 for r in retained))
        for name in ('priced_candidates','priced_candidates_signed'):
            data = values[name]
            checker.check(name+' interval test retains whole prices', data['forcing_cap'] == 16
                          and data['competitor_horizon'] == 1024
                          and all(not r['paid'] for r in data['cases'] if r['K'] in (12,24,36)))
    except (KeyError, IndexError, TypeError, ValueError, StopIteration) as error:
        checker.check('all required domains are present', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
