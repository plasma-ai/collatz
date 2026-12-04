"""Exact retained continuation, binary-block and real-window checks.

These groups retain their full finite coverage even with --quick. None proves
the open uniform source clocks, GE_bin, positive-real exclusion or Collatz.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json

import binary_macros
import boundary_checks
import falling_continuation
import period_checks
import period_crosscheck
import window_checks
from source_clock_checks import need


def capture(function):
    out = StringIO()
    with redirect_stdout(out):
        function()
    return json.loads(out.getvalue())


def falling(spec, quick):
    data = capture(falling_continuation.main)
    need(len(data['fixtures']) == 30 and data['scan_count'] == 4095, 'falling source coverage')
    need((data['scan_hits_one'],data['scan_rise_paid'],data['max_tail']) == (128,3967,9),
         'stopped path endpoints')
    need(data['renewal_certificate_failures'] == 3918, 'sufficient renewal failures')
    return '30 fixed sources and all 4095 odd sources 3<=p<8192; renewal and four repeated controls'


def binary(spec, quick):
    data = capture(binary_macros.main)
    need(data['count'] == data['distinct_sources'] == 256, 'eight-block native coverage')
    need(len(data['families']) == 12 and data['retained_fixture']['macros'] == 18,
         'binary family and fixture coverage')
    need(data['joint_affine_failure']['drop'] == '265088/59049', 'affine reserve witness')
    return '256 length-eight words, 12 repeated-word samples, retained 18-block fixture; affine failure'


def windows(spec, quick):
    data = capture(window_checks.main)
    need(data['local_rule_checks'] == 426, 'local-rule coverage')
    need(data['projection_correlation'] == {'words':4179,
         'checks_by_k':[55955,51777,47601], 'new_real_window_exclusions':0},
         'correlated projections are not independent exclusions')
    need([row['empty_at'] for row in data['bounded']] == [13,21,4,7,5,8],
         'anchored finite bands')
    return 'S1/S2/S3; six exact band exhaustions; arbitrary finite survivors; 4179 word projections'


def boundary(spec, quick):
    data = capture(boundary_checks.main)
    need(data['feasible_triples'] == 14400, 'complete lateral-rule enumeration')
    need([row['sizes'] for row in data['boundary']] ==
         [[40,66,72,72],[11,8,48,72,72],[5,16,72,72]], 'alphabet closure failure')
    for row,length,count in zip(data['correlated'],(11,13),(507339,208885)):
        final = row['rows'][-1]
        need(row['censored'] and (final['length'],final['count']) == (length,count),
             'complete finite triangle level before cap')
    return 'all 72^3 spatial triples; correlated triangles through lengths 11 and 13, censored beyond'


def period(spec, quick):
    rows = [period_checks.finite_period(k) for k in (2,3)]
    for data,count in zip(rows,(81775,6766)):
        final = data['rows'][-1]
        need(not data['censored'] and final['time'] == 16 and final['interval_count'] == count,
             'full arithmetic-period coverage')
        need(final['exact_left_alphabet'] == list(range(72)), 'exact full alphabet')
    s2 = rows[0]['rows']
    need(all(F(s2[t]['min_positive_source']) == F(106048576,153) for t in range(10,14)),
         'least-source plateau')
    need(F(s2[16]['min_positive_source']) == F(4026634689,17), 'S2 least source at time 16')
    need(F(rows[1]['rows'][16]['min_positive_source']) ==
         F(16408841860673216582493667328,283512088894331673), 'S3 least source at time 16')
    return 'complete source periods for S2 and S3 through time 16; minima and positive digit witnesses'


def crosscheck(spec, quick):
    data = capture(period_crosscheck.main)
    need(data['independent_cases'] == 10 and data['fails_time'] == 14,
         'source-coordinate crosscheck and plateau exit')
    return 'ten direct pullback comparisons through time 4; exact plateau witness and first failure'
