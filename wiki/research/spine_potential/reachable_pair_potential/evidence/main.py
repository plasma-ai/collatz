"""Exact finite evidence for first-hit and source-age potentials.

Run from the repository root. Allow several minutes for the full exact rational checks.
All claim-bearing comparisons use integers or rational enclosures. Decimal
summaries in the diagnostic modules are not proofs of asymptotic statements.
The --quick option runs the same checks: no certificate is reduced.
"""
from fractions import Fraction as F

from tools import Checker, evidence_parser
from util import age_potential, finite_checks, green_certificate
from util import finite_exit, record_checks, record_clocks, record_demand
from util import record_discount, record_forest
from util import refund_checks
from util.paid import checks as paid_checks
from util.paid import birth_prices, birth_expansion, birth_forcing
from util import horizon_count, return_boundary, fourier_boundary


def source_age_certificate():
    report = age_potential.source_age_edges()
    age_potential.require(report['all_edges_certified'], 'all-source Bellman bounds')
    age_potential.require(report['failure_count'] == 0, 'no failed edge enclosures')
    age_potential.require(report['first_hit_terms'] == 18556, 'first-hit coverage')
    age_potential.require(report['edges_with_all_source_enclosures'] == 800,
                          'complete endpoint coverage')
    age_potential.require(report['maximum_endpoint'] == 19682, 'maximum endpoint')
    age_potential.require(report['minimum_edge'] == [2, 1], 'least scaled margin edge')
    age_potential.require(F(report['minimum_scaled_lower']) > F(5663, 10000),
                          'positive rational least margin')
    row = next(row for row in report['selected_edges'] if row['edge'] == [4616, 2308])
    age_potential.require(F(row['scaled_lower_exact']) > F(99995, 100000),
                          'phase-zero boundary paid on the tested edge')
    age_potential.require(int(report['noncyclic_edge_envelope']) == 513 * 2**256,
                          'exact analytic envelope')


def green_sampling_certificate():
    report = green_certificate.certificate()
    green_certificate.require(F(report['J8_certified_upper']) ==
                              F(455320354935587, 200000000000),
                              'stated conditional-average rational enclosure')


def congruence_diagnostics():
    report = finite_checks.joint_test()
    finite_checks.require([row['joint_count_on_shell'] for row in report['CRT_census']]
                          == [14, 57, 185, 181, 721, 3232], 'six exact CRT counts')


def first_hit_checks():
    report = finite_checks.first_hit_potential()
    finite_checks.require(report['rational_edge_checks'] == 18556,
                          'complete first-hit transfer coverage')


def control_checks():
    report = age_potential.controls()
    ray = report['affine_ray_source_age_failure']
    age_potential.require(ray['edge'] == [31, 63], 'actual growing-ray failure edge')
    age_potential.require(F(ray['difference_exact']) ==
                          -F(64430247900989009402506354114711,
                             32485330115068261707987524957119977),
                          'exact growing-ray Bellman failure')


def record_clock_checks():
    report = record_clocks.certificate()
    height = report['height_certificate']
    record_clocks.require(height['sources'] == [3, 199999], 'exact height coverage')
    record_clocks.require(height['largest_odd_height'] == 5734125917,
                          'integer height maximum')
    record_clocks.require(height['first_source_at_peak'] == 159487,
                          'height maximum witness')
    record_clocks.require(height['cached_distinct_states'] == 317651,
                          'completed suffix cache coverage')


def finite_record_demand_checks():
    record_demand.exact_exit_fixtures()
    report = record_demand.boundary_envelope()
    record_demand.require(report['charged_source_edges'] == 2002,
                          'complete finite charged-family coverage')
    record_demand.require(report['odd_edges_with_small_source_charge'] == 363,
                          'complete finite record-edge coverage')
    record_demand.pure_donor_control()


def original_birth_checks():
    prices = birth_prices.prices()
    birth_expansion.expansion(prices)
    birth_forcing.forcing()


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('exact pair-energy and trace transport', finite_checks.core),
        ('profile-scope and inverse-clock counterexamples', finite_checks.corrections),
        ('six CRT diagnostics with complete conductors', congruence_diagnostics),
        ('first-hit clocks and finite-Green cutoff failures', first_hit_checks),
        ('27/82 all-depth Green sampling counterexample', green_sampling_certificate),
        ('complete-kernel common reciprocal-age counterexample', age_potential.common_age_witness),
        ('19/56 separate first-hit terms and age scales', age_potential.overlap_fixture),
        ('common-age theorem exact all-odd fixtures', age_potential.common_age_barrier_checks),
        ('800 complete-source edges and noncyclic analytic envelope', source_age_certificate),
        ('minus, five, and strictly growing affine controls', control_checks),
        ('odd and record clocks, aggregate payment, and exact height envelope', record_clock_checks),
        ('complete record-demand fixtures and analytic source tail', finite_record_demand_checks),
        ('finite record forest and exact source-marked boundary recurrence', record_forest.certificate),
        ('full-source constant-record-discount counterexamples', record_discount.certificate),
        ('scalar record boundary, threshold elimination, and guarded singleton', record_checks.certificate),
        ('finite first-exit traces and growing-ray control', finite_exit.certificate),
        ('constant refunds, full-source critical failure, and own-slack comparisons', refund_checks.exact_cap_checks),
        ('guarded donor families and uniform unaged comparison', refund_checks.guarded_comparison_checks),
        ('complete physical-interval refunds and original-source fixtures', refund_checks.interval_checks),
        ('positive affine templates and arbitrarily deep refund first tests', refund_checks.deep_template_checks),
        ('causal donor repayments and the earlier-record interval fixture', refund_checks.repayment_checks),
        ('height reduction, approximation mesh, and signed-map controls', refund_checks.height_and_control_checks),
        ('paid original-cohort cuts, exact prefix duals and antichains', paid_checks.fixed_cohorts),
        ('endogenous coupled donors and nonmonotone proportional discounts', paid_checks.coupled_fixtures),
        ('source-specific endpoint-band primal and dual witnesses', paid_checks.band_witnesses),
        ('repeated input slack and nonfree original-source repayment', paid_checks.repeated_repayment),
        ('complete escape optimum, physical columns and original-tail extension', paid_checks.complete_escape),
        ('signed original births, uniform tails, quarter descents and negative complementary coefficient', original_birth_checks),
        ('finite parity horizon and exact sign controls', horizon_count.certificate),
        ('complete last-exit fibers and exact return-column obstructions', return_boundary.certificate),
        ('correct Syracuse law and unrestricted Fourier block obstruction', fourier_boundary.certificate),
    ]
    for label, run in checks:
        try:
            run()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
