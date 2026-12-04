"""Exact evidence for L2374--L2377 and complete ordinary phase charges.

Rebuild all retained rational and ordinary sources, finite local paths,
the fixed return graph, and both H31 loops. Use Python exact integers and
Fractions plus a checked uint128 C replay. --samples additionally repeats
the deterministic identity and rational-return samples; no sample is a
universal exclusion. This is author evidence, not independent review.
"""

import json
from pathlib import Path
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    here = Path(__file__).resolve().parent
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--samples', action='store_true')
    args = parser.parse_args()
    sys.path.insert(0, str(here / 'util'))
    import return_balance as rb
    import pair_maximum as pm

    output = here / 'output'
    output.mkdir(parents=True, exist_ok=True)
    check = Checker()
    failures = json.loads((here/'assets/identity_failures.json').read_text())
    for name, row in failures.items():
        old = rb.denominators(row['alpha'], set(row['rev']))
        new = rb.denominators(row['beta'], set(row['new_rev']))
        check.check(f'actual conductor loss under {name}',
                    list(old) == row['old_den'] and list(new) == row['new_den']
                    and old != new)
    graph = rb.closed_graph_control()
    check.check('exact rational-source minimum comparisons',
                all(rb.Q(row['min_source']) > lower
                    for row, lower in zip(graph['samples'], (3, 19, 1))))
    check.check('fixed graph and three complete primitive rational sources',
                [(r['expanding_repeats'], r['other_returns'],
                  r['whole_length'], r['whole_total']) for r in graph['samples']]
                == [(182,2,1589,2519), (304,4,2653,4205), (425,6,3710,5881)])
    enlarged = rb.enlarged_seed_tests()
    check.check('enlarged-endpoint paths and all inverse phases',
                enlarged['events'] == 9 and not enlarged['cutoffs']
                and enlarged['no_high_before_closed_normal_orbit'] == 19)
    positive = rb.positive_leg_tests()
    check.check('positive-leg potential and the changed-forcing integer gap',
                positive['positive_legs'] == 1359
                and positive['forcing_control']['selected_after'] == 5)
    mean = rb.mean_charge_test()
    check.check('complete mixed mean seam and its physical dyadic factor',
                mean['terminal']['dyadic_excess'] == 70
                and mean['terminal']['correction_positive']
                and mean['total_mean_charge'] == 0 and not mean['actual_height'])
    gap = pm.power_gap()
    check.check('finite power comparisons and exact infinite-tail induction inputs',
                len(gap['finite_cases']) == 254 and gap['tail_start'] == 256)
    contracting, expanding, positive_high = [], [], []
    for H in (5,21,40,49):
        for word in ([H+1], [2,3,1,2,H+1], [1]*max(1,H//2)+[H+1]):
            for u in (-1,1):
                contracting.append(pm.local_terminal(H, list(word), u))
        n = 2
        while 3**n < (1 << (n+H)):
            n += 1
        for u in (-1,1):
            expanding.append(pm.local_terminal(H, [1]*(n-1)+[H+1], u))
        positive_high.append(pm.local_terminal(
            H, [2,3,1,2,H+1], -1, positive_endpoint=True))
    check.check('24 contracting and 12 escape controls retain ordinary grids and clocks',
                len(contracting) == 24 and len(expanding) == 8
                and len(positive_high) == 4
                and all(r['distinct_listed_phases'] for r in expanding+positive_high))
    h37 = pm.local_terminal(37, [2,3,1,2,38], -1, 616318177)
    check.check('H37 local actual denominator retains its source-domain limit',
                h37['actual_mean_den'] == 616318177 and not h37['closed_source'])
    resets = [pm.common_reset(H) for H in (5,11,17,23,29,35)]
    check.check('six actual-height common resets strictly decrease the pair maximum',
                all(row['loss'] >= 2 for row in resets))
    seam = pm.changed_forcing_seam()
    check.check('complete mixed source retains both conductors and exact maximum charges',
                sum(row['loss'] for row in seam['records']) == 0
                and seam['records'][-1]['loss'] < 0
                and len(seam['groups']) == 2)
    # Reuse the maintained named controls; these functions have no output side effects.
    exchange = rb.ROOT / (
        'wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/'
        'sum_fold_complement/full_return/valuation_order/full_conductor/'
        'source_transport/repeated_rows/joint_clocks/exchange_families/evidence/util')
    sys.path.insert(0, str(exchange))
    from one_defect import changed_map_controls, fixed_denominator_certificate
    controls = changed_map_controls()
    h49 = fixed_denominator_certificate(49, 4432676798593)
    check.check('native sign/multiplier controls and the complete H49 one-defect repair',
                controls['literal_cycles'] == 7 and controls['local_transition']
                and (h49['core_pairs'], h49['core_pairs_cut_by_size'], h49['cylinders'])
                == (507,490,1067) and not h49['events'])
    compiler = shutil.which('cc')
    if compiler is None:
        raise RuntimeError('H31 replay requires a C compiler supporting __int128')
    exe = output/'h31_delay'
    subprocess.run([compiler, '-O2', '-Wall', '-Wextra', str(here/'util/h31_delay.c'),
                    '-o', str(exe)], check=True)
    run = subprocess.run([str(exe)], text=True, capture_output=True, check=True)
    h31 = json.loads(run.stdout)
    check.check('H31 negative normal delay replay',
                (h31['length'], h31['total'], h31['high'], h31['max_alpha'], h31['peak'])
                == (23091222,46185374,1,32,6695416263997739))
    check.check('H31 original first return replay',
                (h31['base_length'], h31['base_total'], h31['base_peak'])
                == (11545611,23091106,4948022932601471))
    H, t, a, delay, da = 31, 11545611, 23091106, h31['length'], h31['total']
    whole_t, whole_a = 3*t+delay, 3*a+da
    check.check('delayed H31 control has actual difference guard and no sum guard',
                (whole_t,whole_a) == (57728055,115458692)
                and rb.gcd((1 << H)+1, pow(2,whole_a,(1 << H)+1)
                           -pow(3,whole_t,(1 << H)+1)) == 1
                and rb.gcd((1 << H)-1, pow(2,whole_a,(1 << H)-1)
                           +pow(3,whole_t,(1 << H)-1)) == (1 << H)-1
                and 3*whole_a > 5*whole_t)
    if args.samples:
        ids = rb.identity_tests()
        random = rb.random_returns()
        check.check('bounded identity sample remains only a sample', ids['sources'] == 5982
                    and ids['counts']['reverse']['tested'] == 5931
                    and ids['counts']['reflect_flags']['tested'] == 141
                    and ids['counts']['height_flag']['tested'] == 2534)
        check.check('bounded rational return sample has no actual-height source',
                    dict(random['counts'])['sources'] == 3500
                    and random['counts']['returns'] == 16076
                    and random['counts']['non_small'] == 73
                    and random['counts']['actual_height'] == 0)
    result = dict(graph=graph, enlarged=enlarged, positive=positive, mean=mean,
                  power_gap=gap, contracting=contracting, expanding=expanding,
                  positive_high=positive_high, H37_local=h37, common_resets=resets,
                  complete_control=seam, native_controls=controls, H49=h49, H31=h31)
    (output/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print('Finite local trajectories are not closed sources. The power-gap tail '
          'retains L328\'s source qualification. E_min and primitive-sum Gap A remain open.')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
