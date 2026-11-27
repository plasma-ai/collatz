"""Exact finite obligations for head selectors and the Mahler repair.

All sources and finite ranges are explicit. These checks do not certify
numerical integration or the analytic all-r proof of the product model.
"""
from collections import defaultdict
from fractions import Fraction as F

from util.head_selectors import controls, inspect_source, staircase, step, valuation


def cube(check):
    for r in range(1, 9):
        graph = {(0,)+(0,)*r: 1}
        for j in range(r):
            nxt = dict(graph)
            for key, coefficient in graph.items():
                shifted = list(key)
                shifted[0] += 2**j
                shifted[j+1] += 1
                nxt[tuple(shifted)] = coefficient
            graph = nxt
        residual = defaultdict(int)
        for key, coefficient in graph.items():
            residual[key+(0,)] += coefficient
            residual[(key[0]+1,)+key[1:]+(1,)] -= coefficient
        check.check(f'binary graph r={r} all rows, dipoles and terminal time',
                    len(graph) == 2**r and
                    sorted(k[0] for k in graph) == list(range(2**r)) and
                    all(k[0] == sum(2**i*b for i, b in enumerate(k[1:]))
                        for k in graph) and
                    len(residual) == 2**(r+1) and
                    max(k[0] for k in residual) == 2**r and
                    sum(c*c for c in residual.values()) == 2**(r+1))
    # Complete geometric norms, checked through a finite section AND its
    # exact omitted tail; this detects a missing complementary norm.
    for rho in [F(0), F(1, 4), F(1, 3), F(1, 2), F(3, 4), F(9, 10)]:
        L = 13
        x = sum((rho**(2*k) for k in range(L)), F(0))
        x += rho**(2*L)/(1-rho*rho)
        y = 1+(1-rho)**2*sum((rho**(2*k) for k in range(L)), F(0))
        y += (1-rho)**2*rho**(2*L)/(1-rho*rho)
        check.check(f'factor inverse rho={rho} both norms and tails',
                    x == 1/(1-rho*rho) and y == 2/(1+rho) and
                    x*y >= F(27, 16))
    check.check('factor-class extremizer and equal-norm trial',
                (1-F(1, 3))*(1+F(1, 3))**2 == F(32, 27) and
                1/(1-F(1, 2)**2) == 2/(1+F(1, 2)) == F(4, 3))


def check_repairs(check):
    # Tuple: k, first one, heads strictly before one, smooth pairs,
    # positive-depth erasures, first descent below the original source.
    expected = [(20, 117, 56, 15, 28, 54), (40, 343, 152, 16, 75, 119),
                (60, 550, 241, 27, 129, 205), (100, 937, 409, 11, 216, 363),
                (150, 1293, 572, 12, 287, 563),
                (200, 1752, 773, 15, 394, 744)]
    for k, end, heads, smooth, erasures, descent in expected:
        row = inspect_source(k)
        check.check(f'source 2^{k}-1 exact selector and smooth-mark census',
                    row['first_one'] == end and row['heads_before_one'] == heads and
                    row['head_pairs'] == heads-1 and row['smooth_pairs'] == smooth and
                    row['three_adic_one_step_erasure_checks'] == erasures and
                    row['first_descent'] == descent and row['corrected_D'] == 0 and
                    bool(row['proposed_strict_future_failures']))
        if k == 200:
            first = next(r for r in row['three_adic_returns'] if r['head'] == 0)
            check.check('depth200 first deep return and full valuation histogram',
                        first['next_deep_pd'] == 223 and first['next_depth'] == 5 and
                        first['next_v3'] == 0 and row['next_deep_pd_count'] == 47 and
                        row['next_deep_pd_same_head'] == 4 and
                        row['later_deep_pd_v3_histogram'] == {0: 17, 1: 18, 2: 6, 3: 1, 4: 1})
    tape = staircase()
    check.check('formal staircase exact first100 blocks; no integer realizer',
                tape['checked_blocks'] == 100 and
                tape['every_head_is_strict_future_record'] and
                not tape['integer_realizer_claimed'])
    rows = controls()
    check.check('control state-period multipliers retain both boundary bands',
                [(r['source'], r['period'], r['energy']) for r in rows] ==
                [(1, 2, [6]*3), (5, 3, [8]*3), (17, 11, [24]*3), (13, 7, [16]*3)])
    xs = [7]
    for _ in range(5):
        xs.append(step(xs[-1]))
    check.check('literal fixed-center erasure witness',
                xs == [7, 11, 17, 26, 13, 20] and
                valuation(2*xs[4]+1, 3) == 3 and valuation(2*xs[5]+1, 3) == 0)
    cube(check)
