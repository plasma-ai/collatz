"""Replay native clock and fully paid source-form profile fixtures.

Check 26 retained coefficient vectors for five unit-gap depth profiles and
two square-depth window widths. Each profile has one fixed positive source
before its orders vary. Check all coefficient conditions, complete native
forward trajectories, both residuals, full denominators, primitive content,
the ternary nonroot guard and exact integer gain bounds. Also check the
alternating-gap convexity counterexample, its complete grouping repair and
the signed, quinary-chart, seed21819 and source-zero controls.

Run from the repository root with uv run --no-sync python <this file>.
Dependencies: Python standard library and tools.Checker. Expected runtime:
under one minute. These finite witnesses prove no cofinal covering estimate,
no minimal head claim, and no acquisition theorem on actual H1 orbits.
"""

import importlib.util
import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt, lcm
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
EXACT = HERE.parents[1] / 'evidence/util/exact.py'
SPEC = importlib.util.spec_from_file_location('complete_native_profiles', EXACT)
e = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e)


def growth(i, kind):
    if kind == 'sqrt':
        return isqrt(i)
    if kind == 'three_quarters':
        return isqrt(isqrt(i**3))
    if kind == 'log':
        return (i + 1).bit_length() - 1
    if kind == 'linear':
        return i
    if kind == 'nonlinear':
        return i + isqrt(i)
    if kind == 'square':
        return i * i
    raise ValueError(kind)


def fixed_source(kind, count):
    depths = [16 + growth(i, kind) for i in range(count + 1)]
    rows = [(depths[i], 1, depths[i + 1] + 1) for i in range(count)]
    rho, anchors = e.source(rows, depths)
    return rho, rows, anchors


def profile_case(record, fixed):
    rho, rows, anchors = fixed
    m, n = record['m'], record['n']
    length = m + n + 1
    kind = record['kind']
    c = [0]
    for i in range(1, length + n + 4):
        c.append(c[-1] + growth(i, kind) - 1)
    e.need(all(x <= y for x, y in zip(c, c[1:])), 'nondecreasing native profile')
    b = c[m + 1] - c[m]
    h = [sum(c[m + n - 2 * t] - c[m + n - 2 * t - 1] for t in range(j))
         for j in range(n + 1)]
    precision = c[m] + (n + 1) * b + 18 * length
    e.need(precision == record['E'], 'profile-specific precision')
    a = list(map(int, record['coefficients']))
    e.need(len(a) == n + 1 and a[0] == record['head'] > 0, 'complete positive-head vector')
    scales = [F(2 ** (b * j), 3 ** h[j]) for j in range(n + 1)]
    z = F(2**18, 3**17)
    weights = [scales[j] * z**j for j in range(n + 1)]
    f = [F(2, 3)**x for x in c]
    for k in range(m + 1, length):
        coefficient = sum((a[j] * scales[j] * f[k - j] for j in range(n + 1)), F())
        e.need(not coefficient or e.vf(coefficient) + 18 * k >= precision,
               'every nonautomatic coefficient obligation')
    e.need(min(b * j + c[length - j] + 18 * length for j in range(n + 1)) >= precision,
           'all later coefficients automatic by nondecreasing profile')

    qcols = [3**16 * x for x in weights]
    pcols = [weights[j] * sum((f[i] * z**i for i in range(m - j + 1)), F())
             for j in range(n + 1)]
    denominator = reduce(lcm, (x.denominator for x in qcols + pcols), 1)
    e.need(denominator == 3 ** e.vq(denominator, 3), 'entire denominator is paid')
    acols = [int(denominator * x) for x in qcols]
    bcols = [int(denominator * x) for x in pcols]
    e.need(all(denominator * x == y for x, y in zip(qcols + pcols, acols + bcols)),
           'both coefficient columns cleared exactly')
    G = min(e.vq(x, 3) for x in acols)
    Ar = sum(x * y for x, y in zip(a, acols))
    Br = sum(x * y for x, y in zip(a, bcols))
    e.need(G == record['G'] > 0 and Br % 3**G == 3 ** (G - 1), 'specified ternary phase')
    common = gcd(Ar, Br)
    A, B = Ar // common, Br // common
    e.need([str(A), str(B), str(common)] == [record['A'], record['B'], record['content']],
           'entire primitive content, with no omitted prime')
    e.need(gcd(A, B) == 1 and A % 3 == 0 and B % 3 != 0, 'primitive integer nonroot guard')
    refund = e.v2(common)
    hprice = e.vq(denominator, 3) + 16 - G + 1
    e.need(hprice == record['hprice'] == h[n] + 17 * n + 1, 'full original ternary price')
    W = sum((abs(x) * y for x, y in zip(a, weights)), F())
    e.need(W <= 2 ** record['weight_bound_bits'], 'retained vector has its stated weighted price')
    height = max(abs(A), abs(B))
    e.need(height <= F(3**hprice, 2**refund) * W, 'full coefficient height after primitive division')
    e.need(height <= F(2) ** (precision - refund - record['gain_lower']),
           'stated integer precision-height gain lower bound')

    Ptotal, carry, clock = e.compose(3, rows[:length])
    e.need(precision <= clock, 'precision does not exceed complete endpoint clock')
    e.need(3**16 * F(carry, 3**Ptotal) == sum((f[i] * z**i for i in range(length)), F()),
           'complete native source series')
    Q = F(Ar, denominator * 3**16)
    P = F(Br, denominator)
    endpoint = F(denominator, common) * Q * F(3**16, 3**Ptotal) * 2**clock * anchors[length][2]
    residual = F(denominator, common) * (Q * 3**16 * F(carry, 3**Ptotal) - P)
    value = A * rho + B
    e.need(value == endpoint - residual and value != 0, 'one unchanged positive original source')
    e.need((not endpoint or e.vf(endpoint) >= precision - refund) and
           (not residual or e.vf(residual) >= precision - refund), 'both full original residuals')
    e.need(e.v2(value) >= precision - refund and rho.bit_length() == record['source_bits'],
           'primitive precision at the declared fixed source')


def alternating_gaps():
    record = json.loads((HERE / 'assets/alternating_gaps.json').read_text())
    depths = [16 + i for i in range(43)]
    gaps = [3 if i % 2 == 0 else 1 for i in range(42)]
    rows = [(depths[i], 2 ** gaps[i] - 1, depths[i + 1] + gaps[i]) for i in range(42)]
    rho, anchors = e.source(rows, depths)
    e.need(str(rho) == record['source'] and rho.bit_length() == 1660, 'unchanged alternating-gap source')
    e.need(record['depths'] == depths and record['gaps'] == gaps and
           record['rows'] == [list(row) for row in rows], 'all retained complete row data')
    for i in range(42):
        e.need(3 * depths[i + 1] - 2 * gaps[i] >= depths[i], 'positive increasing-depth clearance')
        e.need(3 * (depths[i + 1] - depths[i]) < 2 * (depths[i] + gaps[i]),
               'strictly decreasing anchor scores')
    e.need([rows[0][2], rows[1][2]] == record['first_clocks'] == [20, 19],
           'bounded-gap clock convexity counterexample')
    grouped = [e.compose(3, rows[4 * i:4 * i + 4]) for i in range(10)]
    for i, (D, A, k) in enumerate(grouped):
        e.need((D, k) == (70 + 16 * i, 82 + 16 * i), 'grouped clocks')
        e.need(A > 0 and A % 2 and A < 3**D, 'complete positive odd grouped carry')
        e.need(3**D * anchors[4 * i][2] + A == 2**k * anchors[4 * i + 4][2],
               'same source and original grouped endpoints')
    e.need(record['four_row_epochs'] == [list(row) for row in grouped], 'retained grouped carries')
    e.need(e.compose(3, grouped) == e.compose(3, rows[:40]), 'all original columns retained')


def seed_profile():
    anchors, rows = e.actual(3, 1, 21819, row_limit=2)
    Ptotal, carry, clock = e.compose(3, rows)
    e.need(rows == [(2, 1, 3), (2, 63, 11)] and anchors[0][2] == 5455, 'complete seed and source')
    correct = F(63 * 2 ** (3 - 1), 3 ** (4 - 2 - 1))
    e.need(correct == 84 and 63 * F(2, 3)**2 == 28, 'binary profile does not determine ternary profile')
    e.need(1 + correct * F(2, 3) == 9 * F(carry, 3**Ptotal) == 57, 'both source profiles retained')
    e.need(3**Ptotal * anchors[0][2] + carry == 2**clock * anchors[-1][2], 'complete endpoint')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    records = json.loads((HERE / 'assets/profile_vectors.json').read_text())
    expected = [(kind, r, 3 * r, 2 * r, 62)
                for kind in ('sqrt', 'three_quarters', 'log', 'linear', 'nonlinear')
                for r in (2, 4, 8, 12)]
    expected += [('square', r, width * r, 2 * r, 58) for width in (3, 5) for r in (2, 4, 8)]
    e.need([(x['kind'], x['r'], x['m'], x['n'], x['source_rows']) for x in records] == expected,
           'full declared finite domain')
    source_keys = {(kind, count) for kind, _, _, _, count in expected}
    sources = {(kind, count): fixed_source(kind, count) for kind, count in sorted(source_keys)}
    checker = Checker()

    def check(name, function):
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)

    for record in records:
        check(f'complete profile {record["kind"]} r={record["r"]} m={record["m"]}',
              lambda rec=record: profile_case(rec, sources[rec['kind'], rec['source_rows']]))
    check('native alternating-gap counterexample and grouping repair', alternating_gaps)
    check('seed21819 separate binary and ternary profiles', seed_profile)
    check('negative-toll, quinary-chart and source-zero controls', e.control_charts)
    checker.check('square-profile leading signs', 3**62 > 2**81 and 3**158 < 2**275)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
