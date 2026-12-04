"""Finite checks for the conditional native shell envelope and its limits."""
from __future__ import annotations

from fractions import Fraction as F
import math

from .band_audit import cfs
from .band_language import log_ratio_bounds
from .core import require as req
from .end_phases import phase_join
from .joint_majorant import controls, induction_tests, joint_energy

SMALL_CELLS = [(5, 8), (17, 27), (29, 46), (41, 65), (94, 149),
               (147, 233), (200, 317), (253, 401), (306, 485),
               (971, 1539), (1636, 2593), (2301, 3647), (2966, 4701)]
LARGE_CELLS = [(15601, 24727), (79335, 125743), (190537, 301994)]


def source_checks():
    rows = controls()
    by_name = {row['name']: row for row in rows}
    req(by_name['wide_word']['returned']['all_cyclic_gcds'] == 1,
        'complete wide witness gcd')
    req(by_name['prime_word']['returned']['all_cyclic_gcds'] == 929,
        'complete prime witness gcd')
    induction_tests()


def certified_cells():
    for r, A in [(12, 19), (53, 84), (665, 1054), (31867, 50508)]:
        req(2**A < 3**r, 'lower approximant has negative conductor')
    lo, hi, _ = log_ratio_bounds(256)
    left, right = cfs(lo, 1 << 256), cfs(hi, 1 << 256)
    req(left[:16] == right[:16], 'common certified continued-fraction prefix')
    p0, q0, p1, q1 = 0, 1, 1, 0
    rows = []
    for i, a in enumerate(left[:16]):
        p0, p1 = p1, a*p1+p0
        q0, q1 = q1, a*q1+q0
        rows.append((i, q1, p1, p1*(1 << 256) > q1*hi))
    req(rows[9] == (9, 15601, 24727, True) and
        rows[10] == (10, 31867, 50508, False) and
        rows[11] == (11, 79335, 125743, True),
        'consecutive upper convergents for the counterexample')


def algebra_checks():
    branches = 0
    for h in range(3, 102, 2):
        for x in range(h, 3*h+2, 2):
            v = 3*x+1
            a = (v & -v).bit_length()-1
            y = v >> a
            if not h <= y <= 3*h+1:
                continue
            req(a in (1, 2, 3) and y % 3 != 0, 'backward alphabet')
            req((a % 2 == 1) == (y % 3 == 2), 'backward parity')
            if y % 3 == 2:
                req((a == 3 and 8*y <= 9*h+4) or
                    (a == 1 and 2*y >= 3*h+1), 'disjoint backward zones')
            else:
                req(a == 2 and 4*y <= 9*h+4, 'even backward zone')
            branches += 1
    req(branches == 1275, 'declared local branch domain')
    count = 0
    for r in range(3, 51):
        for A in range(r+1, (7*r-1)//4+1):
            if math.gcd(r, A) > 1 or 2**A <= 3**r:
                continue
            t = A-r
            for M, n in [(2, 1), (5, 3), (9, 6), (15, 9), (20, 13)]:
                N = ((M+1)*r+A-1)//A
                for q in range(r):
                    for s0 in range(1+int(0 < q < t)):
                        e2 = sum(0 < (q+i*A) % r < t and
                                 (q+i*A)//r+s0-1 < M for i in range(1, N))
                        e3 = sum(0 < (q-j*A) % r < t for j in range(1, n+1))
                        req(7*e2 < 3*M+14, 'forward cardinality exponent')
                        req(4*e3 <= 3*n+4, 'backward cardinality exponent')
                        count += 1
    req(count == 35700, 'declared native class domain')
    count = 0
    for W in range(1, 75):
        for Q in [W+1, 2*W, 2*W+1, 7*W+3, 100*W+19]:
            thresholds = [W]
            while thresholds[-1] < Q:
                thresholds.append(min(Q, 2*thresholds[-1]))
            v = F(2*(W+1))
            for i in range(1, len(thresholds)):
                v += F(2*W*W*(thresholds[i]-thresholds[i-1]),
                       W*W+thresholds[i-1]*thresholds[i-1])
            req(v <= 6*W+2, 'linear shell-weight budget')
            count += 1
    req(count == 370, 'declared shell-weight domain')
    req(8**14*2**6*3**7 < 24**14, 'product-size constant')
    req(18624*32 < 2**20, 'conditional count constant')


def tall_alphabet():
    r, A = 190537, 301994
    for K in (1, 2, 3):
        for N in (16, 32, 64):
            v = {0: 1}
            for i in range(N):
                b = (i+1)*A//r-i*A//r
                nxt = {}
                for s, count in v.items():
                    for t in range(-K, K+1):
                        if b+s-t >= 1:
                            nxt[t] = nxt.get(t, 0)+count
                v = nxt
            E = N*A//r
            req(v.get(0, 0)**7 > 4**7*2**(3*E),
                'naive larger-alphabet cardinality extension fails')
            if N == 16 and K in (1, 2):
                req(E == 25 and v[0] == {1: 100629, 2: 626445}[K],
                    'retained exact path-count counterinstances')


def common_height():
    z = phase_join(94, 149)
    req((z['low'], z['high'], z['points'], z['sum_intersections']) ==
        (1631, 7258, [6011], 4), 'one integer in four common classes')
    req({(v['rank'], v['s0']) for v in z['nonempty_classes']} ==
        {(64, 0), (65, 0), (69, 0), (70, 0)}, 'all surviving class tags')
    x = 6011
    phases = [x]
    for _ in range(8):
        v = 3*x+1
        a = (v & -v).bit_length()-1
        x = v >> a
        phases.append(x)
    req(phases == [6011, 9017, 6763, 10145, 7609, 5707, 8561, 6421, 301],
        'one actual ordinary unit orbit')
    req(phases[1] > z['high'], 'first successor is outside the source window')
    low = max(z['low'], max(-(-(v-1)//3) for v in phases[:-1]))
    high = min((z['high']-1)//3, min(phases[:-1]))
    req((low, high) == (3382, 2419), 'incompatible common band minimum')


def shell_checks(quick=False):
    cells = SMALL_CELLS + ([] if quick else LARGE_CELLS)
    bounds = {}
    worst = F(0)
    worst_cell = None
    for r, A in cells:
        req(2**A > 3**r, 'positive original conductor')
        row = joint_energy(r, A)
        upper = F(int(row['upper_num']), int(row['upper_den']))
        bounds[r] = upper
        req(upper < r, 'declared finite cell certificate')
        req(row['points'] == ([6011] if r == 94 else []), 'exact native join')
        Q = (1 << row['M'])*3**row['n']
        for profile in row['profile']:
            P = 1 << (profile['E2']+profile['E3'])
            for count, threshold in zip(profile['counts'], row['thresholds']):
                ratio = F(count*Q, Q+P*(int(threshold)+1))
                req(ratio <= 8, 'finite H8 first test, not a uniform theorem')
                if ratio > worst:
                    worst, worst_cell = ratio, r
        print('  exact shell certificate:', r, A, float(upper), flush=True)
    req(bounds[29] > bounds[17] and bounds[94] > bounds[41],
        'upper-semiconvergent monotonicity is false')
    if not quick:
        req(F(37719, 10**6) < bounds[15601] < F(37720, 10**6) <
            F(50383, 10**6) < bounds[79335] < F(50384, 10**6),
            'upper-convergent counterexample in exact rational brackets')
        req(worst_cell == 15601 and
            F(3012448, 10**6) < worst < F(3012449, 10**6),
            'exact bracket for the largest finite discrepancy ratio')
    print('  largest tested H8 ratio:', float(worst), flush=True)


def tests(quick=False):
    return [
        ('complete native controls and induced-cube identity', source_checks),
        ('conductor signs and certified upper-convergent pair', certified_cells),
        ('dual zones, cardinality exponents and shell weights', algebra_checks),
        ('larger-level-alphabet counterinstances', tall_alphabet),
        ('one original integer and common-height rejection', common_height),
        ('finite shell certificates and H8 first tests', lambda: shell_checks(quick)),
    ]
