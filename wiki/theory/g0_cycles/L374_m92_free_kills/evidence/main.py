#!/usr/bin/env python3
"""Evidence for L374 (the m = 92-stack free kills and spine ladders).

What this checks
----------------
1. Certified constants from scratch (integer atanh series, directed
   rounding, explicit tails; no floats on claim-bearing paths):
   Lambda = p' ln 2 - q' ln 3 > 0 and the whole threshold tower
   floor(1/(e^(m Lambda) - 1)) for m = 1..4 -- the hover thresholds
   T_2, T_3, T_4 (at m = j - 1) and the spine-cell Lemma-F floors
   (at m = j) in one sweep: 11235001691093021257301,
   5617500845546510628650, 3745000563697673752433,
   2808750422773255314324.
2. The kill algebra of K1-K6 as exact identities: root parity
   v2(3x+1) = 1 at x == 3 (mod 4); K1's step-1 drop below the
   minimum (with the uniqueness rider's box algebra); K3's exact
   merge y_1 = x_1; K5's step-1 state (y_1, e_1, N_1) = (3x-2, -1, -3);
   K6's branch-free step-2 state N_2 = -3 -- each verified
   parametrically and on random 300-bit instances.
3. The decisive window inequalities as exact integers: K6's
   9 X*_2(93) - 1 = 50557518750340862916308 <= 6 floor(T_2) =
   67410010146558127543806; K6's non-extension at m = 94; the K6
   m = 94 shrunk edge floor((6 T_2 + 1)/9) = 7490001127395347504867
   and its residual census 442,119,144,905,105,480,540; K5's
   3 X*_j(94) - 2 < 3 T_j at j = 2, 3, 4; K7's boundary edge
   floor((6 T_3 + 1)/9) = 3745000563697673752433 with the 47-in-3.4e22
   near-miss, the single residual point 3745000563697673752435, and
   its unconditional DIP kill at step 2; the j = 4 boundary honestly
   NOT covering (edge 2496667042465115834955 < X*_4(93)); the job
   window census 309,456,174,090,513.
4. The X*_j(m) pinch integers -- the [L183]-conditional inputs --
   gate-checked by reproducing the pinch formula at mp.dps 300 = 600
   for every consumed (j, m).  A gate, not a proof: their truth
   stands on L183.
5. The spine ladders re-run with the L369 kill discipline: spine-2
   full slice (T'_2, floor + 2^51] covering X*_2(93) with margin
   1,013,975,117,323,197 -- census 7,026, zero survivors; spine-4
   EMPTY certificate (zero pinch-consistent integers below
   X*_4(94)); spine-3 census 3,928,423 killed in full (--quick kills a
   spread sample, every 997th candidate).
6. The FIFO instrument's exact frame: duty-window and raw-box
   denominators re-derived (910,244,215,367,314,699,595 and
   1,724,323,616,395,236,705,045), the measured ledger's exact mass
   conservation against the independently derived root mass, and the
   two filed conventions 99.0208% (duty) / 99.4831% (raw) plus the
   LIFO root-cut fraction 0.472115... as exact rationals over the
   measured frontier integer (instrument legs: the frontier and
   ledger integers are measured FIFO outputs, labeled as such).
7. Controls: the genuine doubled trivial cycle at cell (2, 4)
   survives every legal depth (and false-fires just past it -- the
   depth bound is load-bearing); a depth-cap mutation on the spine-2
   slice surfaces survivors (the kill has teeth).

The full engine estates behind the claim (the pod-engine class legs,
the FIFO tree builds, the K8/K9/K10/NS drains) are measured machine
runs whose load-bearing integer content is re-certified above;
re-running them is an hours-scale compiled workload documented in the
claim page rather than repeated here.  Exit 0 iff all checks pass.

Runtime: ~80 s single-core by default, which kills the whole spine-3
census; --quick kills every 997th candidate, ~20 s (the two-precision
pinch gate dominates), reduced coverage. --full is accepted and runs
the default.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from spine_kernel import (  # noqa: E402
    PP, QP, SB, count_congruent, kill, kill_small_cell,
    lambda_bounds, odd_step, slice_candidates, t_tower, zrun_census,
)

# the certified tower floors: hover T_j at m = j - 1, cell floors at j
TOWER_FLOORS = {
    1: 11235001691093021257301,
    2: 5617500845546510628650,
    3: 3745000563697673752433,
    4: 2808750422773255314324,
}

# the pinch integers X*_j(m): [L183]-conditional inputs, consumed as
# named conditionals and gate-checked in leg 4 (never re-proved here)
XS = {
    (2, 92): 5617500845546510628651,
    (2, 93): 5617502083371206990701,
    (2, 94): 9258477707015769427028,
    (3, 93): 3745000563697673752438,
    (3, 94): 3745018765190677345614,
    (4, 93): 2808750422773255314326,
    (4, 94): 2808750422773266481959,
}

# measured FIFO instrument outputs (30k-node build on (1,+1)@m94):
# the class-kill / descent-reduction / frontier mass ledger integers
FIFO_LEDGER = {
    'class_kill': 1258589436343296077967,
    'descent': 456821259829009679219,
    'frontier': 8912920222930947859,
}

K6_INEQ_LHS = 50557518750340862916308
K6_INEQ_RHS = 67410010146558127543806
K6_EDGE_M94 = 7490001127395347504867
K6_RESIDUAL_M94 = 442119144905105480540
K7_EDGE = 3745000563697673752433
K7_POINT = 3745000563697673752435
K7_J4_EDGE = 2496667042465115834955
JOB_WINDOW_COUNT = 309456174090513
SPINE2_MARGIN = 1013975117323197
SPINE2_CENSUS = 7026
SPINE3_CENSUS = 3928423
DUTY_DENOM = 910244215367314699595
RAW_DENOM = 1724323616395236705045

parser = evidence_parser(
    'L374: exact-integer certificates for the six m = 92-stack free '
    'kills, the spine-2/3/4 ladder closures, and the FIFO instrument '
    'frame.')
parser.add_argument(
    '--full', action='store_true',
    help='the default full census kill (accepted for recorded commands)')
arguments = parser.parse_args()
checker = Checker()
rng_x = [4 * (1 << 300 | h) + 3
         for h in (0x1CE, 0x2FA11, 0x3D0C5, 0x5EED, 0x71077345)]

# -- 1. certified constants ------------------------------------------
lam_lo, lam_hi = lambda_bounds()
checker.check(
    'Lambda = p\' ln2 - q\' ln3 certified positive (the corner '
    'near-miss 2^p\' > 3^q\')', lam_lo > 0)
tower = {}
for m in (1, 2, 3, 4):
    tower[m] = t_tower(lam_lo, lam_hi, m)
    checker.check(
        f'floor(1/(e^({m} Lambda) - 1)) = {TOWER_FLOORS[m]} '
        '(sandwich endpoints agree)',
        tower[m][0] >> SB == tower[m][1] >> SB == TOWER_FLOORS[m])
cell2 = t_tower(lam_lo, lam_hi, 2, haircut=True)
cell3 = t_tower(lam_lo, lam_hi, 3, haircut=True)
cell4 = t_tower(lam_lo, lam_hi, 4, haircut=True)
checker.check(
    'the Lemma-F cell floors T\'_j (haircut sandwiches) share the '
    'tower floors at m = 2, 3, 4',
    all(c[0] >> SB == TOWER_FLOORS[m]
        for m, c in ((2, cell2), (3, cell3), (4, cell4))))

# -- 2. kill algebra as exact identities -----------------------------
checker.check(
    'root parity: v2(3x+1) = 1 for every x == 3 (mod 4) '
    '(3(4t+3)+1 = 2(6t+5))',
    all(odd_step(x)[1] == 1 for x in rng_x)
    and all(odd_step(4 * t + 3)[1] == 1 for t in range(2000)))


def orbit_pair(x, k, n_val, steps):
    """Exact parallel orbit (x_i, y_i, v_x, v_y) from root (k, N)."""
    y = (x << k) + n_val
    out = []
    for _ in range(steps):
        x1, vx = odd_step(x)
        y1, vy = odd_step(y)
        out.append((x1, y1, vx, vy))
        x, y = x1, y1
    return out


k1_ok = True
for x in rng_x:
    for k in (1, 3, 5, 7, 199):
        n_val = -((1 << k) + 1) // 3
        if 3 * n_val + 1 != -(1 << k):
            k1_ok = False
        y0 = (x << k) + n_val
        y1, vy = odd_step(y0)
        # 3 y0 + 1 = 2^k (3x - 1), v2(3x-1) >= 2 at x == 3 (mod 4)
        if 3 * y0 + 1 != (1 << k) * (3 * x - 1) or (3 * x - 1) % 4 != 0:
            k1_ok = False
        if not y1 < x:
            k1_ok = False
checker.check(
    'K1 (anti-merge ray N = -(2^k+1)/3, k odd): 3N+1 = -2^k exactly, '
    'v2(3x-1) >= 2 at the root, and y_1 < x_min at step 1 -- '
    'unconditional minimality violation (random 300-bit storms, '
    'k in {1, 3, 5, 7, 199})', k1_ok)
checker.check(
    'K1 uniqueness rider box: X*_2(94) < T_2 exactly (so |c| < 2^(k+2) '
    'and c = -2^(k+1) is the only integral branch: 3 never divides '
    '3*2^k - 1)',
    (XS[(2, 94)] << SB) < tower[1][0]
    and all((3 * (1 << k) - 1) % 3 != 0 for k in range(1, 200)))
k3_ok = True
for x in rng_x:
    for k in (2, 4, 6, 198):
        n_val = ((1 << k) - 1) // 3
        if 3 * n_val + 1 != 1 << k:
            k3_ok = False
        y0 = (x << k) + n_val
        y1, vy = odd_step(y0)
        x1, vx = odd_step(x)
        if y1 != x1 or vy != k + vx:  # exact merge: N_1 = 0
            k3_ok = False
checker.check(
    'K3 (merge ray N = +(2^k-1)/3, k even): 3N+1 = 2^k exactly and '
    'y_1 = x_1 (defect N_1 = 0, the descent leaf) on every instance',
    k3_ok)
k5_ok = True
for x in rng_x:
    y0 = 4 * x - 3
    y1, vy = odd_step(y0)
    x1, vx = odd_step(x)
    # v_y(0) = 2, y_1 = 3x - 2, N_1 = y_1 - 2 x_1 = -3 (e_1 = -1)
    if not (vy == 2 and y1 == 3 * x - 2 and y1 - 2 * x1 == -3):
        k5_ok = False
checker.check(
    'K5 root (2,-3): step-1 state exactly (v_y, y_1, N_1) = '
    '(2, 3x-2, -3) at every x == 3 (mod 4)', k5_ok)
k6_ok = True
for x in list(rng_x) + [4 * t + 3 for t in range(500)]:
    y0 = 4 * x - 1
    y1, vy1 = odd_step(y0)
    x1, vx1 = odd_step(x)
    y2, vy2 = odd_step(y1)
    # step 1: y_1 = 6x - 1; step 2: y_2 = (9x-1)/2, and the defect
    # N_2 = y_2 - (3 x_1 + 1) = -3 for EVERY x-branch v_x(1)
    if not (vy1 == 1 and y1 == 6 * x - 1 and vy2 == 2
            and y2 == (9 * x - 1) // 2 and y2 - (3 * x1 + 1) == -3):
        k6_ok = False
checker.check(
    'K6 root (2,-1): branch-free step-2 state y_2 = (9x-1)/2 with '
    'N_2 = -3 on every x-branch (2^v x_2 = 3 x_1 + 1 consumed as the '
    'one-line identity)', k6_ok)

# -- 3. decisive window inequalities (exact integers) ----------------
checker.check(
    f'K6 decisive inequality: 9 X*_2(93) - 1 = {K6_INEQ_LHS} <= '
    f'6 floor(T_2) = {K6_INEQ_RHS}',
    9 * XS[(2, 93)] - 1 == K6_INEQ_LHS
    and 6 * TOWER_FLOORS[1] == K6_INEQ_RHS
    and K6_INEQ_LHS <= K6_INEQ_RHS)
checker.check(
    'K6 non-extension at m = 94: 9 X*_2(94) - 1 exceeds 6 T_2 '
    '(against the upper bracket -- the kill honestly stops at m = 93)',
    ((9 * XS[(2, 94)] - 1) << SB) > 6 * tower[1][1])
edge_lo = (6 * tower[1][0] + (1 << SB)) // (9 << SB)
edge_hi = (6 * tower[1][1] + (1 << SB)) // (9 << SB)
checker.check(
    f'K6 m = 94 shrunk edge: floor((6 T_2 + 1)/9) = {K6_EDGE_M94} '
    '(bracket endpoints agree)',
    edge_lo == edge_hi == K6_EDGE_M94)
checker.check(
    'K6 m = 94 residual census: #((edge, X*_2(94)] cap 3 mod 4) = '
    f'{K6_RESIDUAL_M94}',
    count_congruent(K6_EDGE_M94, XS[(2, 94)], 4, 3) == K6_RESIDUAL_M94)
for j, mult in ((2, 1), (3, 2), (4, 3)):
    checker.check(
        f'K5 window inequality at j = {j}: 3 X*_{j}(94) - 2 < 3 T_{j} '
        '(against the lower bracket)',
        ((3 * XS[(j, 94)] - 2) << SB) < 3 * tower[mult][0])
k7_edge_lo = (6 * tower[2][0] + (1 << SB)) // (9 << SB)
k7_edge_hi = (6 * tower[2][1] + (1 << SB)) // (9 << SB)
checker.check(
    f'K7 boundary edge: floor((6 T_3 + 1)/9) = {K7_EDGE}, and the '
    'edge point is covered: 9 edge - 1 = 33705005073279063771896 <= '
    '6 floor(T_3) = 33705005073279063771900',
    k7_edge_lo == k7_edge_hi == K7_EDGE
    and 9 * K7_EDGE - 1 == 33705005073279063771896
    and 6 * TOWER_FLOORS[2] == 33705005073279063771900)
checker.check(
    'K7 near-miss anatomy: the boundary misses the m = 93 window by '
    '9 X*_3(93) + 5 - 6 floor(T_3) = 47',
    9 * XS[(3, 93)] + 5 - 6 * TOWER_FLOORS[2] == 47)
k7_residual = [x for x in range(K7_EDGE + 1, XS[(3, 93)] + 1)
               if x % 4 == 3]
checker.check(
    f'K7 residual: exactly one window point survives the boundary, '
    f'x = {K7_POINT}',
    k7_residual == [K7_POINT])
x0 = K7_POINT
x1, v1 = odd_step(x0)
x2, v2 = odd_step(x1)
checker.check(
    'K7 point kill (unconditional integer arithmetic): the x-orbit '
    f'of {K7_POINT} drops below its start at step 2 '
    '(x_1 = 5617500845546510628653, v-word (1),(3), '
    'x_2 = 2106562817079941485745 < x_0)',
    (x1, v1) == (5617500845546510628653, 1)
    and (x2, v2) == (2106562817079941485745, 3) and x2 < x0)
checker.check(
    'K7 at j = 4 honestly does NOT kill: the boundary edge '
    f'{K7_J4_EDGE} covers only part of the m = 93 window '
    '(X*_4(93) = 2808750422773255314326 lies above it)',
    (6 * tower[3][0] + (1 << SB)) // (9 << SB) == K7_J4_EDGE
    and (6 * tower[3][1] + (1 << SB)) // (9 << SB) == K7_J4_EDGE
    and K7_J4_EDGE < XS[(4, 93)])
checker.check(
    'job window: X*_2(92) = floor(T_2)//2 + 1 == 3 (mod 4), and '
    f'#([X*_2(92), X*_2(93)] cap 3 mod 4) = {JOB_WINDOW_COUNT} '
    '(the one enumeration job, which the ladder closes with no enumeration)',
    XS[(2, 92)] == TOWER_FLOORS[1] // 2 + 1 and XS[(2, 92)] % 4 == 3
    and count_congruent(XS[(2, 92)] - 1, XS[(2, 93)], 4, 3)
    == JOB_WINDOW_COUNT)

# -- 4. the X*_j(m) gate ([L183]-conditional inputs) ------------------
import decimal  # noqa: E402


def xstar_table(prec):
    """The pinch-formula X*(j, m) at working precision prec digits."""
    with decimal.localcontext() as ctx:
        ctx.prec = prec
        dec = decimal.Decimal
        ln2, ln3 = dec(2).ln(), dec(3).ln()
        delta = ln3 / ln2
        eps = dec(PP) - dec(QP) * delta

        def pow_delta(el):
            return (dec(el) * delta.ln()).exp()

        def wsum(K, m, m2):
            s = dec(0)
            for el in range(1, m2 + 1):
                v_el = (dec(el) / m) * K * (delta - 1) / (pow_delta(el) - 1)
                if v_el > 2 * 10 ** 6:  # term < 2^-2e6: zero at any prec
                    continue
                s += 1 / ((v_el * ln2).exp() - 1)
            return s

        def b1fac(m, m2):
            return dec(1) if m2 == m - 1 else dec(97 * (m - m2) + 73) / 162

        def premise_ok(m, m2, K, xbar):
            s_geo = (pow_delta(m2) - 1) / (delta - 1)
            return (s_geo * (dec(162) / 97 * xbar).ln() / ln2
                    <= dec(m2) / m * K)

        out = {}
        for (j, m) in XS:
            K, budget, best = j * QP, j * eps * ln2, None
            for m2 in range(m - 1, max(0, m - 6), -1):
                w = wsum(K, m, m2)
                if w >= budget:
                    continue
                cand = int((b1fac(m, m2) / (budget - w)).to_integral_value(
                    rounding=decimal.ROUND_CEILING))
                if not premise_ok(m, m2, K, cand):
                    continue
                if best is None or cand < best:
                    best = cand
            out[(j, m)] = best
        return out


gate300, gate600 = xstar_table(300), xstar_table(600)
checker.check(
    'X*_j(m) gate: the pinch formula reproduces every consumed pinch '
    'integer at mp.dps 300 = 600 (a value gate on the '
    '[L183]-conditional inputs, not a proof of them)',
    all(gate300[k] == gate600[k] == v for k, v in XS.items()))

# -- 5. the spine ladders --------------------------------------------
floor2, top2 = TOWER_FLOORS[2], TOWER_FLOORS[2] + (1 << 51)
checker.check(
    'spine-2 coverage: X*_2(93) <= floor(T\'_2) + 2^51 with margin '
    f'exactly {SPINE2_MARGIN}',
    top2 - XS[(2, 93)] == SPINE2_MARGIN and XS[(2, 93)] <= top2)
n2, first2 = zrun_census(cell2[0], floor2, top2)
checker.check(
    f'spine-2 census: {SPINE2_CENSUS} pinch-consistent candidates in '
    '(T\'_2, floor + 2^51]', n2 == SPINE2_CENSUS)
t2_lo220 = cell2[0] >> (SB - 220)
verdicts2 = [kill(x, t2_lo220) for x in
             slice_candidates(cell2[0], floor2, top2)]
checker.check(
    'spine-2 kill: zero survivors -- every candidate dies by an '
    'exact certificate (no spine-2 cycle minimum in the whole '
    'm <= 93 pinch window)',
    len(verdicts2) == SPINE2_CENSUS and all(v is not None
                                            for v in verdicts2))
checker.check(
    'spine-2 kill profile: all BUDGET, max depth 98 (matching the '
    'archived profile)',
    all(v[0] == 'BUDGET' for v in verdicts2)
    and max(v[1] for v in verdicts2) == 98)
floor4, top4 = TOWER_FLOORS[4], XS[(4, 94)]
n4, _ = zrun_census(cell4[0], floor4, top4)
checker.check(
    'spine-4 EMPTY certificate: zero pinch-consistent integers in '
    'the whole duty window (T\'_4, X*_4(94)] -- slice height '
    f'{top4 - floor4} forces zero-runs past the window top', n4 == 0)
floor3, top3 = TOWER_FLOORS[3], XS[(3, 94)]
n3, _ = zrun_census(cell3[0], floor3, top3)
checker.check(
    f'spine-3 census: {SPINE3_CENSUS} pinch-consistent candidates in '
    '(T\'_3, X*_3(94)]', n3 == SPINE3_CENSUS)
t3_lo220 = cell3[0] >> (SB - 220)
stride = 997 if arguments.quick else 1
sampled = survivors3 = 0
for i, x in enumerate(slice_candidates(cell3[0], floor3, top3)):
    if i % stride:
        continue
    sampled += 1
    if kill(x, t3_lo220) is None:
        survivors3 += 1
checker.check(
    ('spine-3 kill (every 997th candidate; reduced coverage): ' if arguments.quick
     else 'spine-3 kill (FULL census): ')
    + f'{sampled} candidates scanned, zero survivors',
    survivors3 == 0 and sampled == (1 + (SPINE3_CENSUS - 1) // 997 if arguments.quick
                                    else SPINE3_CENSUS))

# -- 6. the FIFO instrument frame ------------------------------------
duty = count_congruent(TOWER_FLOORS[1] // 2, XS[(2, 94)], 4, 3)
raw = count_congruent(1 << 71, XS[(2, 94)], 4, 3)
checker.check(
    'FIFO denominators re-derived exactly: duty window '
    f'(T_2/2, X*_2(94)] cap 3 mod 4 = {DUTY_DENOM}; raw box '
    f'(2^71, X*_2(94)] cap 3 mod 4 = {RAW_DENOM}',
    duty == DUTY_DENOM and raw == RAW_DENOM)
checker.check(
    'measured ledger conserves mass exactly: class_kill + descent + '
    'frontier = the independently derived raw root mass',
    sum(FIFO_LEDGER.values()) == raw)
frontier = FIFO_LEDGER['frontier']
duty_pct = 1 - Fraction(frontier, duty)
raw_pct = 1 - Fraction(frontier, raw)
root_cut = Fraction(raw - duty, raw)
checker.check(
    'the two filed conventions from ONE frontier integer: '
    '99.0208% duty-window and 99.4831% raw-box (denominator '
    'convention named, exact rationals)',
    (duty_pct * 10 ** 6).__floor__() == 990208
    and (raw_pct * 10 ** 6).__floor__() == 994831)
checker.check(
    'LIFO root-cut identity: the measured LIFO certified fraction '
    '0.4721152069643317 is exactly the sub-duty mass (raw - duty)/raw '
    '-- LIFO at equal work certifies nothing beyond the root cut',
    (root_cut * 10 ** 16 + Fraction(1, 2)).__floor__()
    == 4721152069643317)

# -- 7. controls ------------------------------------------------------
checker.check(
    'positive control: the doubled trivial cycle at cell (2, 4), '
    'minimum x = 1, floor 5/7, survives every legal depth (n <= 1) '
    'and false-fires one step past it -- the depth bound is '
    'load-bearing',
    kill_small_cell(1, 2, 5, 7, 1) is None
    and kill_small_cell(1, 2, 5, 7, 3) is not None)
mutated = [kill(x, t2_lo220, cap=1) for x in
           slice_candidates(cell2[0], floor2, top2)]
checker.check(
    'mutation control: capping the spine-2 kill at depth 1 surfaces '
    'survivors (the certificates are doing real work)',
    any(v is None for v in mutated))

sys.exit(checker.finish())
