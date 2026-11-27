"""Exact evidence for L2360--L2365 and the source-conditioned exchange repair.

Run with uv run --no-sync python -O <this path>. Integer and Fraction
arithmetic is exact. Required source fixtures and countercontrols resolve
relative to this file and the retained parent evidence. The default checks
the complete declared arithmetic domain and all source reconstructions;
--quick omits only the arithmetic order scan and exploratory pair search.
Normally under a minute. No orbit census, cached success, Lean, network or
forcing-one countercycle is used. The infinite claims use the written proofs.
"""

from contextlib import redirect_stdout
import io
from pathlib import Path
import sys

from tools import Checker, evidence_parser


def compute(module):
    """Suppress verbose diagnostics while retaining each fresh result."""
    with redirect_stdout(io.StringIO()):
        return module.main()


def main():
    args = evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    import first_tests
    import denominator_cut
    import one_defect
    import even_regrouping
    import odd_pairs
    import exchange_parity
    import common_exit
    import pair_selection

    checker = Checker()
    first = compute(first_tests)
    counts = first['cylinders']['counts']
    checker.check('exact difference-prefix congruence precedes ordinary sum cancellation',
                  counts['sources'] == 400 and counts['one_edge_residues'] == 6394
                  and counts['normal_seed_paths'] == 1050
                  and counts['eligible_high_terminal_paths'] == 66
                  and counts['full_sum_nonintegral'] == 400)
    checker.check('unbounded scalar-cone bases, sign convention and exact H42 prefix',
                  first['cones']['references_checked'] == 2048
                  and first['signs']['convention_cases'] == 272
                  and first['signs']['H42']['prefix_total'] == 180)
    one = compute(one_defect)
    checker.check('one-exceptional-letter formulas and complete source paths',
                  one['reference_cases'] == 6144
                  and one['source_checks']['complete_source_path_checks'] == 271
                  and one['source_checks']['doubled_terminal_paths'] == 20)
    fixed = one['targeted_certificate']
    checker.check('complete H49 decision over every exceptional letter, position and tail',
                  fixed['core_pairs'] == 507 and fixed['core_pairs_cut_by_size'] == 490
                  and fixed['cylinders'] == 1067 and fixed['max_m'] == 107
                  and not fixed['events'])
    arithmetic = one['arithmetic_obstruction']
    checker.check('joint clock and nontrivial sum-clock counterexample retains its scope',
                  arithmetic['H'] == 49 and arithmetic['d'] == 4432676798593
                  and arithmetic['sum_divisor'] == 43 and arithmetic['joint_order'] == 98)
    even = compute(even_regrouping)
    checker.check('equal regrouped blocks retain full source, denominator and root',
                  even['sources'] == 36 and even['nonprimitive_grouped_blocks'] == 32
                  and even['exchanges'] == 36 and even['normal_exchanges'] == 20)
    odd = compute(odd_pairs)
    checker.check('complete odd-source first tests preserve common groups',
                  odd['tests'] == 549 and odd['no_exchange_sources'] == 0
                  and odd['no_normal_exchange_sources'] == 44)
    parity = compute(exchange_parity)
    checker.check('every actual pair has the exact negative product and complete exchanges',
                  parity['tests'] == 802 and parity['pairs'] == 4821
                  and parity['groups'] == 42022)
    checker.check('first common-exit dichotomy and explicit outside-scope high crossings',
                  parity['dichotomies'] == dict(eligible_common_exit=4470,
                      doubled_terminal=12936, high_crossing_outside_scope=3382))
    checker.check('sign-only terminal-tail selection has complete countercontrols',
                  parity['fully_quiet_no_seed_tail'] == 14
                  and parity['no_high_crossing_common_only'] == 104)
    common = compute(common_exit)
    checker.check('target-height changed-forcing countercontrols retain all phases and rank',
                  len(common['rows']) == 3
                  and [r['source']['H'] for r in common['rows']] == [5,21,37]
                  and common['rows'][1]['source']['rank'] == 504
                  and all(r['diagnostics']['seed_generated_terminal_tails'] == 0
                          and r['diagnostics']['high_order_crossings'] == 0
                          and r['diagnostics']['non_sign_flipping_reversals'] == 0
                          and not r['diagnostics']['actual_mean_denominator_divides_height']
                          for r in common['rows']))
    checker.check('actual-height SD resets and all changed-map controls',
                  len(common['certified_sd_resets']) == 6
                  and common['actual_height_reset']['output'] == 1
                  and common['controls']['literal_cycles'] == 7
                  and common['controls']['changed_reference_cases'] == 192
                  and common['controls']['local_transition'])
    if args.quick:
        print('QUICK: omitted the arithmetic order scan and exploratory pair search only.')
    else:
        cuts = compute(denominator_cut)
        checker.check('retained arithmetic domain; no seed or orbit census',
                      cuts['retained_domain'] == 33332
                      and [r['d'] for r in cuts['near_boundary']] ==
                          [31,127,341,511,2047,5461,8191,21845,32767]
                      and all(not r['Q'] for r in cuts['near_boundary']))
        search = compute(pair_selection)
        checker.check('declared exploratory pair inputs find no exchange counterexample',
                      search['counts']['tested'] == 20136
                      and search['counts']['complete_counterexamples'] == 0)
    print('Exact source identities, targeted cylinders and countercontrols replayed. '
          'The written arguments supply uniformity; arbitrary prefixes and E_min remain open.')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
