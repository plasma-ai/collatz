"""First test of actual coherent RM on a dense selected clock.

All offsets of each sector are integrated exactly. This is calibration of
the proposed growing moment, not an all-support theorem or a certificate
supplier. Reuses the retained exact event sweep and integration procedures.
"""
from fractions import Fraction as F
import math
from . import intervals, moments
from .checks import need

def run():
    M, support = 8, list(range(9))
    rows = []
    for a, b, frequencies in intervals.sector_frequencies(M, support):
        good, period = intervals.runs(frequencies, 6)
        tests = []
        for p, U in ((8,9), (16,17)):
            mu, values = moments.moments(good, period, F(U,2**M), (p,))
            direct = intervals.sliding(good, period, F(U,2**M), variance=False)
            need(mu <= F(64,729), 'coherent mean')
            # RM is tested, not assumed. A failure remains a reported result.
            passed = values[p] <= F(1,16)**p
            tests.append(dict(p=p,U=U,mean=str(mu),moment=str(values[p]),
                RM=passed,maximum=direct['maximum_window_mean'],
                minimum=direct['minimum_window_mean'],
                root_diagnostic=float(values[p])**(1/p)))
        rows.append(dict(sector=[str(a),str(b)],frequencies=frequencies,
                         good_runs=len(good),tests=tests))
    # Direct maxima require no centered-moment hypothesis.
    worst = max(F(row['tests'][0]['maximum']) for row in rows)
    H = 243
    direct_phase = worst+F(len(rows)*9,H)
    need(worst == F(41699,1594323), 'dense direct maximum')
    need(direct_phase == F(573140,1594323) < F(2,5), 'all-sector phase bound')
    # An exact reset of every higher row in the first dense sector is long.
    high_gcd = math.gcd(*rows[0]['frequencies'][1:])
    need(high_gcd == 3, 'dense higher-row reset gcd')
    reset_u = F(2**M,high_gcd)
    need(reset_u > 9, 'exact conditional reset exceeds the test width')
    # A generic indicator separates the *sufficient conditions*, not the
    # actual-clock arithmetic: max h <= 1/3 does not imply the RM hypothesis.
    w, p = F(9,256), 8
    mu = w/3
    moment_lower = 2*w/3*(F(1,3)-mu)**p
    need(mu <= F(64,729), 'generic peak mean')
    need(moment_lower > F(1,16)**p, 'direct maximum can hold while RM fails')
    need(all(t["RM"] for row in rows for t in row["tests"]), "dense exact moments")
    need(max(F(row["tests"][1]["maximum"]) for row in rows) == F(73295,3011499),
         "dense width-seventeen maximum")
    result = dict(M=M,support=support,rows=rows,no_uniform_RM_claim=True)
    result['direct_maximum'] = dict(maximum=str(worst),U=9,H=H,
        phase_upper=str(direct_phase),higher_row_gcd=high_gcd,exact_reset_u=str(reset_u),
        generic_indicator_only=dict(interval_length=str(w/3),width=str(w),p=p,
           moving_maximum='1/3',mean=str(mu),moment_lower=str(moment_lower)))
    return result
