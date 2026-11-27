"""Checks for exact record refunds, interval donors, and causal repayments.

Every required witness is reconstructed. Finite checks do not prove the
coercivity assertion or substitute for the accompanying general arguments.
"""
from fractions import Fraction as F
import sys

from . import clipped_records, critical_record_cap, guarded_donor_refund
from . import slack_refund, record_feedback, shifted_refund
from . import full_interval_refund, deep_refund_templates, refund_loan_ledger
from . import approximation_test, completion_diagnostics
from .clipped_records import require


def exact_cap_checks():
    sys.set_int_max_str_digits(100000)
    report = clipped_records.certificate()
    require(report['marked_coefficients'] == 2293, 'complete marked cap coverage')
    require(F(report['valuation_majorant_failure']['p1_C1_excess']) == F(13109, 768),
            'exact one-valuation induction counterexample')
    require(guarded_donor_refund.completes_at_one(41) is not None,
            'critical deletion witness has a noncyclic successor')
    report = critical_record_cap.certificate()
    require(report['first_hit_sources'] == 3811, 'all completed source contributions to 82')
    require(F(report['tail_bound']) == F(1681, 16384), 'exact omitted-source enclosure')
    require(F(report['supplier_upper']) < F(993, 1000), 'full-source deletion failure')
    report = slack_refund.certificate()
    require(F(report['alpha']) == F(63270689, 765314352), 'own-slack comparison constant')
    report = record_feedback.certificate()
    require(F(report['alpha']) == F(501606803, 2315685267), 'charged-own-slack comparison')
    require(report['source_carry_checks'] == 2293, 'sourcewise carry product coverage')


def guarded_comparison_checks():
    sys.set_int_max_str_digits(100000)
    report = guarded_donor_refund.certificate()
    require(report['marked_coefficients'] == 2293, 'complete guarded source realization')
    require(report['reset_endpoints'] == [2, 5], 'finite guarded reset census')
    require(all(row['steps_to_one_of_predecessor'] is not None
                for row in report['unbounded_guarded_family']),
            'actual noncyclic predecessors in the displayed finite family')
    report = shifted_refund.rich_root_comparison()
    require(report['shallow_targets'] == 1821 and report['deep_targets'] == 910,
            'complete shallow and deep target coverage through 8192')
    require(F(report['c']) == F(118696940, 2186170047), 'uniform unaged comparison')
    require(F(report['d']) == F(1800404992, 2186170047), 'inductive birth remainder')


def interval_checks():
    sys.set_int_max_str_digits(100000)
    cubic = full_interval_refund.run(128, 0)
    require(cubic['inverse_states_visited'] == 780194, 'complete cubic-interval exploration')
    require(cubic['resets'] == [2, 5], 'cubic finite reset coverage')
    scaled = full_interval_refund.run(8192, 64)
    require(scaled['inverse_states_visited'] == 362512, 'complete scaled-interval exploration')
    require(len(scaled['resets']) == 50, 'scaled finite reset coverage')
    require(len(scaled['spine_27']) == 15, 'all source-27 record transitions')
    rows = {(r['source'], r['endpoint']): r for r in scaled['marked_fixtures']}
    require(F(rows[19, 11]['h']) == F(9, 16) and F(rows[56, 11]['h']) == F(3, 16),
            'overlapping rectangles retain both original clocks')
    require(rows[19, 11]['physical_maximum'] == 44 and
            rows[56, 11]['physical_maximum'] == 56, 'distinct physical intervals')
    require(F(rows[27, 4616]['h']) == 3*F(rows[82, 4616]['h']),
            'persistent phase-zero pair remains distinct')
    require((171, 395) in rows, 'carry-only singleton retains original source')


def deep_template_checks():
    rows = [deep_refund_templates.test_template(r) for r in range(1, 6)]
    require([r['template_sources'] for r in rows] == [2, 4, 8, 9, 33],
            'complete positive model source counts')
    require([F(r['mass']) for r in rows] ==
            [F(13, 4), F(613, 64), F(130357, 4096), F(235333, 4096),
             F(367101832645, 1073741824)], 'exact complete template masses')
    require([r['power_two_exponent_tested'] for r in rows] == [7, 21, 9, 27, 72981],
            'explicit noncyclic transplanted endpoints')
    shifted, reset = deep_refund_templates.shifted_first_tests()
    require(len(shifted) == 5, 'five complete shifted-donor tests')
    require(reset['endpoint_bits'] == 207739 and reset['source_count'] == 4,
            'large exact endpoint and complete source tree')
    require(F(reset['U']) == F(613, 64), 'reset comparison uses full mass')


def repayment_checks():
    sys.set_int_max_str_digits(100000)
    report = refund_loan_ledger.certificate()
    require(report['record_spine'][-1] == 4616, 'complete fixed-source spine endpoint')
    require(report['matched_original_sources'] == 142, 'all finite causal repayments')
    require(report['finite_unreturned_sources'] == 126, 'all finite outstanding sources')
    require(F(report['actual']) >= F(report['lower']) > 0, 'positive exact reflected lower bound')
    fixture = report['nonfree_donor_fixture']
    require(F(fixture['q']) ==
            F(9904631805343750107214141757, 28189422131324840312832000000),
            'nonfree donor keeps the discount at its actual previous record')


def height_and_control_checks():
    contributions = {}
    peak = 0
    for y in range(1, 64):
        x, h, best, seen = y, F(1), 0, set()
        while x not in seen:
            seen.add(x)
            if x > best:
                contributions[x] = contributions.get(x, F(0)) + h*h/F(2**y)
                best = x
                peak = max(peak, x)
            h *= F(3 if x & 1 else 1, 2)
            x = clipped_records.step(x)
    z = max((z for z in contributions if z >= 3), key=contributions.get)
    require(z == 8 and contributions[z] == F(2977, 4096) and peak == 4616,
            'all record contributions from original sources below 64')
    require(contributions[z]+F(1, 63) < F(4, 3), 'height-reduction source tail')
    approximation_test.certificate()
    completion_diagnostics.certificate()
    inverse = F(1)
    path = [10, 7, 5, 10]
    coefficients = []
    for target, source in zip(path, path[1:]):
        require(clipped_records.step(source, 3, -1) == target, 'minus inverse cycle guard')
        inverse *= F(2, 3 if source & 1 else 1)
        coefficients.append(inverse)
    require(coefficients == [F(2, 3), F(4, 9), F(8, 9)],
            'positive-template termination fails on the ordinary minus cycle')
    path = [8, 3, 1, 2, 4, 8]
    inverse, coefficients = F(1), []
    for target, source in zip(path, path[1:]):
        require(clipped_records.step(source, 5, 1) == target, 'five inverse cycle guard')
        inverse *= F(2, 5 if source & 1 else 1)
        coefficients.append(inverse)
    require(coefficients == [F(2, 5), F(4, 25), F(8, 25), F(16, 25), F(32, 25)],
            'five cycle retained with expanding inverse return')
    require(F(1, 4)+F(5**2, 4)/5 == F(3, 2), 'five squared diagonal')
    require(F(16, 3*3**2) == F(16, 27) and F(16, 3*5**2) == F(16, 75),
            'minus and five dyadic input boundaries')
    z, w = 1, F(1)
    for k in range(1, 20):
        z = 2*z+1
        w = 1+max(F(0), 4*F(z-1, z)**6*w-1)
        if k >= 1:
            require(w == 3**6*F(2**(8*(k-1)), z**6),
                    'affine-ray carry feedback still has surviving quadratic mass')
