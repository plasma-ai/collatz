# evidence: full
"""Exact evidence for canonical boundaries and weighted actual-cut lattices.

The full run checks the complete canonical coefficient cycles for 23,223,233;
their stable dyadic exits, literal greedy-past exclusions and all specified
ordinary fixtures; the C=940 periodic cover through n=10^18; exact weighted
lattice indices, reductions and primitive lifts; all-precision nonpower
product certificates with no coefficient cutoff; source-hypothesis algebra,
return determinants and finite formal-pd cones. Integer/Fraction arithmetic
is exact; gmpy2 supplies exact integers for the large lattice certificates.
The universal proofs and source premises are on the owning pages. This
does not prove a product saving for exact powers, arbitrary-switch boundary
exclusion, a published source theorem, or unrestricted H2 coverage.
"""

import contextlib
import io
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import lattice_checks as lc
from util import precision_checks as pc


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    records = {}

    def leg(name, run):
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                run()
            rows = [json.loads(line) for line in stream.getvalue().splitlines() if line]
            records[name] = rows
            checker.check(name, bool(rows), f'{len(rows)} fresh result records')
            return rows
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return []

    rows = leg('complete_canonical_periods', pc.canonical_periods)
    if rows:
        periods = rows[0]['canonical_periodic_progressions']
        checker.check('complete_cycle_lengths',
                      [(r['past'], r['coefficient_cycle'], r['progressions']) for r in periods]
                      == [('23', 44, 8), ('223', 83, 44), ('233', 47, 15)])
        checker.check('complete_status_counts', [r['counts'] for r in periods] == [
            {'outside_D': 2, 'uniform_exit': 5, 'unresolved': 1},
            {'outside_D': 11, 'uniform_exit': 26, 'unresolved': 7},
            {'outside_D': 3, 'uniform_exit': 12, 'unresolved': 0}])
        checker.check('only_unresolved_23',
                      [(c['n0'], c['C']) for c in periods[0]['candidates'] if c['status'] == 'unresolved']
                      == [(14, 68)])
        checker.check('seven_unresolved_223_before_greedy_test',
                      [(c['n0'], c['C']) for c in periods[1]['candidates'] if c['status'] == 'unresolved']
                      == [(40, 164), (45, 332), (47, 940), (60, 548), (149, 352), (151, 268), (158, 288)])
        expected = [
            (5,1644,7,72), (7,4088,8,84), (8,1712,9,268), (14,2872,8,148),
            (16,1256,8,68), (21,428,7,8), (22,3288,8,52), (25,3424,10,444),
            (33,2512,9,44), (37,2044,7,88), (38,856,8,180), (40,2436,7,96),
            (44,1436,7,120), (45,4452,7,64), (46,628,7,80)]
        checker.check('complete_233_table',
                      [(c['n0'], c['C'], c['s'], c['endpoint_residue']) for c in periods[2]['candidates']]
                      == expected)
        checker.check('all_233_uniform_future_bounds', all(
            c['status'] == 'outside_D' or c['accepted_time'] == (3 if c['C'] == 3424 else 0)
            for c in periods[2]['candidates']))
    rows = leg('literal_223_exclusions_and_survivor', pc.literal_223_eliminations)
    if rows:
        checker.check('new_literal_boundary_guard', rows[0]['new_223_fixture'] == {
            'n':213, 'C':940, 's':0, 'd':3, 'kappa':0, 'delta':0, 'e':3,
            'future_word':'3', 'future_time':4})
    leg('canonical_controls', pc.canonical_controls)
    rows = leg('canonical_replays_and_finite_cover', pc.canonical_finite_checks)
    if rows:
        checker.check('all_stable_progression_replays', rows[0]['stable_progression_replays'] == 6767)
        r = rows[-1]
        checker.check('finite_940_cover_complete', not r['failures'] and not r['unresolved'])
        checker.check('finite_940_maximum', r['longest'] == {
            'time':73, 'parameter':913035873735388421, 'word':'333323322232322332222'})
        checker.check('finite_940_leaf_count', r['leaves'] == 19212)

    leg('small_minor_and_continued_fraction_comparisons', lc.small_independent_checks)
    leg('original_power_lattices_and_source_hypotheses', lc.power_checks)
    leg('literal_periodic_lattices_and_source_hypotheses', lc.periodic_checks)
    leg('return_determinants', lc.triple_window_checks)
    leg('signed_and_quinary_controls', lc.controls)
    leg('formal_pd_cones', lc.pd_cone_checks)
    rows = leg('small_weighted_lattice_comparisons', pc.small_checks)
    if rows:
        checker.check('weighted_exhaustive_cases', rows[0]['exhaustive_weighted_checks'] == 665)
    rows = leg('primitive_lifts', pc.saturation_checks)
    if rows:
        checker.check('primitive_lift_scope', rows[0] == {'saturation_words':120, 'lifted_pairs':7569})
    leg('fixed_power_precision_chains', pc.fixtures)
    rows = leg('conditional_measure_and_rational_separation', pc.measure_checks)
    if rows:
        checker.check('measure_check_scope', rows[0]['conditional_mass_checks'] == 125823
                      and rows[0]['rational_separation_checks'] == 992)
    rows = leg('full_ordinary_nonpower_futures', lc.full_nonpower_checks)
    if rows:
        checker.check('full_precision_product_lower_bounds',
                      [r['full_horizon_product_certificate']['every_product_at_least_power_of_two']
                       for r in rows] == [4775, 163208])
        checker.check('full_precision_convergent_counts',
                      [r['full_horizon_product_certificate']['convergents_checked']
                       for r in rows] == [2728, 95110])
    for which, precision, saving, count in (
            ('weak',4789,302,83112), ('strong',163227,12242,2932274)):
        rows = leg('every_precision_' + which, lambda which=which: pc.nonpower(which))
        if rows:
            cert = rows[0]['certificate']
            checker.check('every_precision_' + which + '_scope',
                          cert['last_precision'] == precision and cert['saving_bits'] == saving
                          and cert['weighted_precision_checks'] == count)
    rows = leg('retained_near_power_nonpower', pc.constructed_nonpower)
    if rows:
        cert = rows[0]['all_precision_certificate']
        checker.check('near_power_full_precision_scope', cert['last_precision'] == 4032
                      and cert['saving_bits'] == 302 and cert['weighted_precision_checks'] == 58061)

    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
