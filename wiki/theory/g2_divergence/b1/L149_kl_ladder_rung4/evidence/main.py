#!/usr/bin/env python3
"""Evidence for L149 (ladder rung 4: the 41/64 predecessor floor).

What this checks
----------------
1. Term tables: the fifty-four class rows (eighteen (s, r27) pairs
   each) are RE-DERIVED from the map (powers of 2 mod 81, Lemma
   D4's window rule) and must equal the pinned tables of _proof.md;
   each row realizes each fertile r27 once; smax = 54, attained
   fertile.
2. Truncation classification: the exact branch rule at delta = 1/32
   (3^32 > 2^31 -> truncate s = 1; 3^32 < 2^63 -> keep s = 2, and
   2^{32s-1} only grows with s).
3. Weight soundness, hypothesis (a): this script constructs its OWN
   rational weights w(s) at denominator 2^48 and certifies each as
   a pure integer inequality: w(s)^64 2^{41s} <= 3^41 (s >= 2),
   w(1)^2048 2^41 <= 1. The s = 1 weight must be TIGHT (the closed
   form 1 - 41/2048 loses ~6.2e-3, more than every margin --
   feasibility at this rung needs tight sound weights, and this
   script proves its own are sound).
4. Certificate inequalities, hypothesis (b): with the pinned class
   vector, c_m <= sum cmin_{r27} w(s) for all FIFTY-FOUR classes,
   margins strictly positive (exact rationals; min at m = 79,
   max at m = 71).
5. Min-normalization: min c_m = c_79 = 1, c_max = c_71, and the
   eighteen lift-group minima match the pinned assignment (e.g.
   cmin_25 = c_79 = 1, cmin_17 = c_17).
6. The final constant: (c_4 c_max)^64 2^2460 <= 3^41 certifies
   c_4 <= Delta (3/64)^(41/64) (Step F), and c_4^64 2^246 <= 3^41
   gives Step B's c_4 <= (3/64)^(41/64).
7. Frontier controls (a too-high exponent must FAIL): with the same
   class vector and freshly derived sound weights, theta = 42/64 =
   21/32 fails hypothesis (b) in EVERY class, and theta =
   1029/1600 = 0.643125 (just above the J = 1 float frontier
   ~0.642455) already fails in at least one class.
8. 3n-1 mirror (sign-blindness control; the ladder's mandatory
   bit-identical mirror lives at L52): the mirror system (branch
   z == 2 mod 6, children (z+1)/3) has term tables EXACTLY the
   negation relabeling m -> 81 - m, r27 -> 27 - r27 of C's, and the
   relabeled class vector satisfies the mirror certificate with
   IDENTICAL margins -- bit-identical frontier.
9. Lemma D4 against the real map: for every fertile odd w <= W, the
   twenty-seven branch nodes 2^{k0+2i} w hit each z mod 81 in O81
   once, their children's mod-27 residues match the class table of
   w mod 81 term-by-term, and D4(iv) lift-image exactness holds
   (the three mod-243 lift classes of w send u to the three mod-81
   lifts of r27, one each -- checked on actual ray elements).
10. Step A worked instances (m = 1 -> u = 5 at s = 4; m = 2 -> u = 5
    at s = 3; m = 4 -> u = 5 at s = 2) and, for every root m <= M
    with 3 nmid m: a designated child u fertile, odd, non-cycle
    (forward-orbit check), u in Pred(m), 3u + 1 = 2^s m with s <= 6.
11. Recursion control (Lemma F at J = 1) at QUARTER-INTEGER heights
    (the real-y lesson: integer grids miss threshold crossings):
    box-closure counts G_w(y) = P*_w(2^y w) by exact backward BFS,
    boxes floored exactly via fourth roots; for every fertile odd
    non-cycle w <= W and quarter-grid y, G_w(y) >= sum over usable
    fertile terms (s_i <= y) of G_{u_i}(X_i) with the exact
    per-term box X_i = 2^{y-s_i}(z_i - 1). Deep spot checks in the
    default (full) run push y to 21 (boxes ~2^21 w), crossing
    activation thresholds for shifts s <= 21. COVERAGE (honest, as stated in
    _proof.md Remark 2): thresholds s > 21 of smax = 54 are NOT
    empirically exercised -- the full-sum case needs y > 54, boxes
    ~2^54 w, whose closure counts (~box^0.64) are beyond exact
    enumeration; the deep rows are covered by the window checks
    (item 9, every row on the real map) and by Lemma F's
    shift-uniformity. 0 violations required where tested.
12. The theorem end-to-end at real-x resolution: for each root m in
    a battery (odd, even, trivial-cycle members), enumerate
    Pred(m) cap [1, X] by forward sweep; P_m is a step function
    jumping at the sorted arrivals, so the pure-integer inequality
    (i den)^64 m^41 >= num^64 p_{i+1}^41 at consecutive arrivals
    (plus the tail at X) verifies P_m(x) >= c_4 (x/m)^(41/64) for
    ALL real x in [m, X].

Exact integer/rational arithmetic only (Fraction; floats appear only
as seeds for integer-verified weights and in printed margins).
Deterministic. Exit 0 iff all checks pass.

Runtime: --quick ~20 s; full ~40 s (arm64, single core).
The heavy pieces are the order-2048 integer root for w(1), the
frontier re-derivations at q = 1600, the recursion control's
backward BFS (deep boxes to 2^21 w), and the forward sweeps to
X = 2^18.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

import flint

from tools import Checker, c_step, evidence_parser

# ---------------------------------------------------------- pinned data

THETA_P, THETA_Q = 41, 64
DELTA_NUM, DELTA_DEN = 1, 32
SMAX = 54
C_4 = Fraction(236623599, 222935164968095780060)

CLASS_VECTOR = {
    1: Fraction(187708273, 57871101),
    2: Fraction(241459182, 57673273),
    4: Fraction(191043183, 86163191),
    5: Fraction(85108955, 39722124),
    7: Fraction(104060032, 72881035),
    8: Fraction(131081981, 46336585),
    10: Fraction(155110981, 46435744),
    11: Fraction(168070751, 48784502),
    13: Fraction(18402842, 4853721),
    14: Fraction(197311163, 88641050),
    16: Fraction(77644873, 59695984),
    17: Fraction(1433977, 352083),
    19: Fraction(216734199, 85545566),
    20: Fraction(50787637, 11475060),
    22: Fraction(285722923, 79415928),
    23: Fraction(155863196, 99608443),
    25: Fraction(102918643, 98732195),
    26: Fraction(222651067, 47881157),
    28: Fraction(302582161, 87192517),
    29: Fraction(139143068, 38342105),
    31: Fraction(204915598, 99433071),
    32: Fraction(187329605, 92382861),
    34: Fraction(22189625, 19190073),
    35: Fraction(190712909, 75474883),
    37: Fraction(238436873, 63349723),
    38: Fraction(218443559, 60008037),
    40: Fraction(102764568, 33939035),
    41: Fraction(44001345, 21149087),
    43: Fraction(5189233, 3775789),
    44: Fraction(248294950, 55354721),
    46: Fraction(182687075, 74888142),
    47: Fraction(70958119, 16384411),
    49: Fraction(298069045, 90738122),
    50: Fraction(141265221, 86926592),
    52: Fraction(69368965, 69113857),
    53: Fraction(258272257, 81882647),
    55: Fraction(67181995, 23904787),
    56: Fraction(36915589, 8330261),
    58: Fraction(189962705, 98406658),
    59: Fraction(32864580, 13612777),
    61: Fraction(91417250, 68501671),
    62: Fraction(191994578, 72320363),
    64: Fraction(194678609, 61582297),
    65: Fraction(53764767, 15876260),
    67: Fraction(162740425, 64452437),
    68: Fraction(128650291, 71365793),
    70: Fraction(117048870, 75584581),
    71: Fraction(403527065, 78874533),
    73: Fraction(133004157, 54723080),
    74: Fraction(429400025, 88520494),
    76: Fraction(298998402, 72193543),
    77: Fraction(147456484, 94583751),
    79: Fraction(1),
    80: Fraction(48874461, 13053863),
}
C_MAX = CLASS_VECTOR[71]

TABLES = {
    1: [
        (2, 1),
        (4, 5),
        (8, 4),
        (10, 17),
        (14, 7),
        (16, 2),
        (20, 10),
        (22, 14),
        (26, 13),
        (28, 26),
        (32, 16),
        (34, 11),
        (38, 19),
        (40, 23),
        (44, 22),
        (46, 8),
        (50, 25),
        (52, 20),
    ],
    2: [
        (1, 1),
        (3, 5),
        (7, 4),
        (9, 17),
        (13, 7),
        (15, 2),
        (19, 10),
        (21, 14),
        (25, 13),
        (27, 26),
        (31, 16),
        (33, 11),
        (37, 19),
        (39, 23),
        (43, 22),
        (45, 8),
        (49, 25),
        (51, 20),
    ],
    4: [
        (2, 5),
        (6, 4),
        (8, 17),
        (12, 7),
        (14, 2),
        (18, 10),
        (20, 14),
        (24, 13),
        (26, 26),
        (30, 16),
        (32, 11),
        (36, 19),
        (38, 23),
        (42, 22),
        (44, 8),
        (48, 25),
        (50, 20),
        (54, 1),
    ],
    5: [
        (3, 13),
        (5, 26),
        (9, 16),
        (11, 11),
        (15, 19),
        (17, 23),
        (21, 22),
        (23, 8),
        (27, 25),
        (29, 20),
        (33, 1),
        (35, 5),
        (39, 4),
        (41, 17),
        (45, 7),
        (47, 2),
        (51, 10),
        (53, 14),
    ],
    7: [
        (4, 10),
        (6, 14),
        (10, 13),
        (12, 26),
        (16, 16),
        (18, 11),
        (22, 19),
        (24, 23),
        (28, 22),
        (30, 8),
        (34, 25),
        (36, 20),
        (40, 1),
        (42, 5),
        (46, 4),
        (48, 17),
        (52, 7),
        (54, 2),
    ],
    8: [
        (1, 5),
        (5, 4),
        (7, 17),
        (11, 7),
        (13, 2),
        (17, 10),
        (19, 14),
        (23, 13),
        (25, 26),
        (29, 16),
        (31, 11),
        (35, 19),
        (37, 23),
        (41, 22),
        (43, 8),
        (47, 25),
        (49, 20),
        (53, 1),
    ],
    10: [
        (2, 13),
        (4, 26),
        (8, 16),
        (10, 11),
        (14, 19),
        (16, 23),
        (20, 22),
        (22, 8),
        (26, 25),
        (28, 20),
        (32, 1),
        (34, 5),
        (38, 4),
        (40, 17),
        (44, 7),
        (46, 2),
        (50, 10),
        (52, 14),
    ],
    11: [
        (1, 7),
        (3, 2),
        (7, 10),
        (9, 14),
        (13, 13),
        (15, 26),
        (19, 16),
        (21, 11),
        (25, 19),
        (27, 23),
        (31, 22),
        (33, 8),
        (37, 25),
        (39, 20),
        (43, 1),
        (45, 5),
        (49, 4),
        (51, 17),
    ],
    13: [
        (2, 17),
        (6, 7),
        (8, 2),
        (12, 10),
        (14, 14),
        (18, 13),
        (20, 26),
        (24, 16),
        (26, 11),
        (30, 19),
        (32, 23),
        (36, 22),
        (38, 8),
        (42, 25),
        (44, 20),
        (48, 1),
        (50, 5),
        (54, 4),
    ],
    14: [
        (3, 10),
        (5, 14),
        (9, 13),
        (11, 26),
        (15, 16),
        (17, 11),
        (21, 19),
        (23, 23),
        (27, 22),
        (29, 8),
        (33, 25),
        (35, 20),
        (39, 1),
        (41, 5),
        (45, 4),
        (47, 17),
        (51, 7),
        (53, 2),
    ],
    16: [
        (4, 4),
        (6, 17),
        (10, 7),
        (12, 2),
        (16, 10),
        (18, 14),
        (22, 13),
        (24, 26),
        (28, 16),
        (30, 11),
        (34, 19),
        (36, 23),
        (40, 22),
        (42, 8),
        (46, 25),
        (48, 20),
        (52, 1),
        (54, 5),
    ],
    17: [
        (1, 11),
        (5, 19),
        (7, 23),
        (11, 22),
        (13, 8),
        (17, 25),
        (19, 20),
        (23, 1),
        (25, 5),
        (29, 4),
        (31, 17),
        (35, 7),
        (37, 2),
        (41, 10),
        (43, 14),
        (47, 13),
        (49, 26),
        (53, 16),
    ],
    19: [
        (2, 25),
        (4, 20),
        (8, 1),
        (10, 5),
        (14, 4),
        (16, 17),
        (20, 7),
        (22, 2),
        (26, 10),
        (28, 14),
        (32, 13),
        (34, 26),
        (38, 16),
        (40, 11),
        (44, 19),
        (46, 23),
        (50, 22),
        (52, 8),
    ],
    20: [
        (1, 13),
        (3, 26),
        (7, 16),
        (9, 11),
        (13, 19),
        (15, 23),
        (19, 22),
        (21, 8),
        (25, 25),
        (27, 20),
        (31, 1),
        (33, 5),
        (37, 4),
        (39, 17),
        (43, 7),
        (45, 2),
        (49, 10),
        (51, 14),
    ],
    22: [
        (2, 2),
        (6, 10),
        (8, 14),
        (12, 13),
        (14, 26),
        (18, 16),
        (20, 11),
        (24, 19),
        (26, 23),
        (30, 22),
        (32, 8),
        (36, 25),
        (38, 20),
        (42, 1),
        (44, 5),
        (48, 4),
        (50, 17),
        (54, 7),
    ],
    23: [
        (3, 7),
        (5, 2),
        (9, 10),
        (11, 14),
        (15, 13),
        (17, 26),
        (21, 16),
        (23, 11),
        (27, 19),
        (29, 23),
        (33, 22),
        (35, 8),
        (39, 25),
        (41, 20),
        (45, 1),
        (47, 5),
        (51, 4),
        (53, 17),
    ],
    25: [
        (4, 25),
        (6, 20),
        (10, 1),
        (12, 5),
        (16, 4),
        (18, 17),
        (22, 7),
        (24, 2),
        (28, 10),
        (30, 14),
        (34, 13),
        (36, 26),
        (40, 16),
        (42, 11),
        (46, 19),
        (48, 23),
        (52, 22),
        (54, 8),
    ],
    26: [
        (1, 17),
        (5, 7),
        (7, 2),
        (11, 10),
        (13, 14),
        (17, 13),
        (19, 26),
        (23, 16),
        (25, 11),
        (29, 19),
        (31, 23),
        (35, 22),
        (37, 8),
        (41, 25),
        (43, 20),
        (47, 1),
        (49, 5),
        (53, 4),
    ],
    28: [
        (2, 10),
        (4, 14),
        (8, 13),
        (10, 26),
        (14, 16),
        (16, 11),
        (20, 19),
        (22, 23),
        (26, 22),
        (28, 8),
        (32, 25),
        (34, 20),
        (38, 1),
        (40, 5),
        (44, 4),
        (46, 17),
        (50, 7),
        (52, 2),
    ],
    29: [
        (1, 19),
        (3, 23),
        (7, 22),
        (9, 8),
        (13, 25),
        (15, 20),
        (19, 1),
        (21, 5),
        (25, 4),
        (27, 17),
        (31, 7),
        (33, 2),
        (37, 10),
        (39, 14),
        (43, 13),
        (45, 26),
        (49, 16),
        (51, 11),
    ],
    31: [
        (2, 14),
        (6, 13),
        (8, 26),
        (12, 16),
        (14, 11),
        (18, 19),
        (20, 23),
        (24, 22),
        (26, 8),
        (30, 25),
        (32, 20),
        (36, 1),
        (38, 5),
        (42, 4),
        (44, 17),
        (48, 7),
        (50, 2),
        (54, 10),
    ],
    32: [
        (3, 4),
        (5, 17),
        (9, 7),
        (11, 2),
        (15, 10),
        (17, 14),
        (21, 13),
        (23, 26),
        (27, 16),
        (29, 11),
        (33, 19),
        (35, 23),
        (39, 22),
        (41, 8),
        (45, 25),
        (47, 20),
        (51, 1),
        (53, 5),
    ],
    34: [
        (4, 19),
        (6, 23),
        (10, 22),
        (12, 8),
        (16, 25),
        (18, 20),
        (22, 1),
        (24, 5),
        (28, 4),
        (30, 17),
        (34, 7),
        (36, 2),
        (40, 10),
        (42, 14),
        (46, 13),
        (48, 26),
        (52, 16),
        (54, 11),
    ],
    35: [
        (1, 23),
        (5, 22),
        (7, 8),
        (11, 25),
        (13, 20),
        (17, 1),
        (19, 5),
        (23, 4),
        (25, 17),
        (29, 7),
        (31, 2),
        (35, 10),
        (37, 14),
        (41, 13),
        (43, 26),
        (47, 16),
        (49, 11),
        (53, 19),
    ],
    37: [
        (2, 22),
        (4, 8),
        (8, 25),
        (10, 20),
        (14, 1),
        (16, 5),
        (20, 4),
        (22, 17),
        (26, 7),
        (28, 2),
        (32, 10),
        (34, 14),
        (38, 13),
        (40, 26),
        (44, 16),
        (46, 11),
        (50, 19),
        (52, 23),
    ],
    38: [
        (1, 25),
        (3, 20),
        (7, 1),
        (9, 5),
        (13, 4),
        (15, 17),
        (19, 7),
        (21, 2),
        (25, 10),
        (27, 14),
        (31, 13),
        (33, 26),
        (37, 16),
        (39, 11),
        (43, 19),
        (45, 23),
        (49, 22),
        (51, 8),
    ],
    40: [
        (2, 26),
        (6, 16),
        (8, 11),
        (12, 19),
        (14, 23),
        (18, 22),
        (20, 8),
        (24, 25),
        (26, 20),
        (30, 1),
        (32, 5),
        (36, 4),
        (38, 17),
        (42, 7),
        (44, 2),
        (48, 10),
        (50, 14),
        (54, 13),
    ],
    41: [
        (3, 1),
        (5, 5),
        (9, 4),
        (11, 17),
        (15, 7),
        (17, 2),
        (21, 10),
        (23, 14),
        (27, 13),
        (29, 26),
        (33, 16),
        (35, 11),
        (39, 19),
        (41, 23),
        (45, 22),
        (47, 8),
        (51, 25),
        (53, 20),
    ],
    43: [
        (4, 13),
        (6, 26),
        (10, 16),
        (12, 11),
        (16, 19),
        (18, 23),
        (22, 22),
        (24, 8),
        (28, 25),
        (30, 20),
        (34, 1),
        (36, 5),
        (40, 4),
        (42, 17),
        (46, 7),
        (48, 2),
        (52, 10),
        (54, 14),
    ],
    44: [
        (1, 2),
        (5, 10),
        (7, 14),
        (11, 13),
        (13, 26),
        (17, 16),
        (19, 11),
        (23, 19),
        (25, 23),
        (29, 22),
        (31, 8),
        (35, 25),
        (37, 20),
        (41, 1),
        (43, 5),
        (47, 4),
        (49, 17),
        (53, 7),
    ],
    46: [
        (2, 7),
        (4, 2),
        (8, 10),
        (10, 14),
        (14, 13),
        (16, 26),
        (20, 16),
        (22, 11),
        (26, 19),
        (28, 23),
        (32, 22),
        (34, 8),
        (38, 25),
        (40, 20),
        (44, 1),
        (46, 5),
        (50, 4),
        (52, 17),
    ],
    47: [
        (1, 4),
        (3, 17),
        (7, 7),
        (9, 2),
        (13, 10),
        (15, 14),
        (19, 13),
        (21, 26),
        (25, 16),
        (27, 11),
        (31, 19),
        (33, 23),
        (37, 22),
        (39, 8),
        (43, 25),
        (45, 20),
        (49, 1),
        (51, 5),
    ],
    49: [
        (2, 11),
        (6, 19),
        (8, 23),
        (12, 22),
        (14, 8),
        (18, 25),
        (20, 20),
        (24, 1),
        (26, 5),
        (30, 4),
        (32, 17),
        (36, 7),
        (38, 2),
        (42, 10),
        (44, 14),
        (48, 13),
        (50, 26),
        (54, 16),
    ],
    50: [
        (3, 25),
        (5, 20),
        (9, 1),
        (11, 5),
        (15, 4),
        (17, 17),
        (21, 7),
        (23, 2),
        (27, 10),
        (29, 14),
        (33, 13),
        (35, 26),
        (39, 16),
        (41, 11),
        (45, 19),
        (47, 23),
        (51, 22),
        (53, 8),
    ],
    52: [
        (4, 7),
        (6, 2),
        (10, 10),
        (12, 14),
        (16, 13),
        (18, 26),
        (22, 16),
        (24, 11),
        (28, 19),
        (30, 23),
        (34, 22),
        (36, 8),
        (40, 25),
        (42, 20),
        (46, 1),
        (48, 5),
        (52, 4),
        (54, 17),
    ],
    53: [
        (1, 8),
        (5, 25),
        (7, 20),
        (11, 1),
        (13, 5),
        (17, 4),
        (19, 17),
        (23, 7),
        (25, 2),
        (29, 10),
        (31, 14),
        (35, 13),
        (37, 26),
        (41, 16),
        (43, 11),
        (47, 19),
        (49, 23),
        (53, 22),
    ],
    55: [
        (2, 19),
        (4, 23),
        (8, 22),
        (10, 8),
        (14, 25),
        (16, 20),
        (20, 1),
        (22, 5),
        (26, 4),
        (28, 17),
        (32, 7),
        (34, 2),
        (38, 10),
        (40, 14),
        (44, 13),
        (46, 26),
        (50, 16),
        (52, 11),
    ],
    56: [
        (1, 10),
        (3, 14),
        (7, 13),
        (9, 26),
        (13, 16),
        (15, 11),
        (19, 19),
        (21, 23),
        (25, 22),
        (27, 8),
        (31, 25),
        (33, 20),
        (37, 1),
        (39, 5),
        (43, 4),
        (45, 17),
        (49, 7),
        (51, 2),
    ],
    58: [
        (2, 23),
        (6, 22),
        (8, 8),
        (12, 25),
        (14, 20),
        (18, 1),
        (20, 5),
        (24, 4),
        (26, 17),
        (30, 7),
        (32, 2),
        (36, 10),
        (38, 14),
        (42, 13),
        (44, 26),
        (48, 16),
        (50, 11),
        (54, 19),
    ],
    59: [
        (3, 22),
        (5, 8),
        (9, 25),
        (11, 20),
        (15, 1),
        (17, 5),
        (21, 4),
        (23, 17),
        (27, 7),
        (29, 2),
        (33, 10),
        (35, 14),
        (39, 13),
        (41, 26),
        (45, 16),
        (47, 11),
        (51, 19),
        (53, 23),
    ],
    61: [
        (4, 1),
        (6, 5),
        (10, 4),
        (12, 17),
        (16, 7),
        (18, 2),
        (22, 10),
        (24, 14),
        (28, 13),
        (30, 26),
        (34, 16),
        (36, 11),
        (40, 19),
        (42, 23),
        (46, 22),
        (48, 8),
        (52, 25),
        (54, 20),
    ],
    62: [
        (1, 14),
        (5, 13),
        (7, 26),
        (11, 16),
        (13, 11),
        (17, 19),
        (19, 23),
        (23, 22),
        (25, 8),
        (29, 25),
        (31, 20),
        (35, 1),
        (37, 5),
        (41, 4),
        (43, 17),
        (47, 7),
        (49, 2),
        (53, 10),
    ],
    64: [
        (2, 4),
        (4, 17),
        (8, 7),
        (10, 2),
        (14, 10),
        (16, 14),
        (20, 13),
        (22, 26),
        (26, 16),
        (28, 11),
        (32, 19),
        (34, 23),
        (38, 22),
        (40, 8),
        (44, 25),
        (46, 20),
        (50, 1),
        (52, 5),
    ],
    65: [
        (1, 16),
        (3, 11),
        (7, 19),
        (9, 23),
        (13, 22),
        (15, 8),
        (19, 25),
        (21, 20),
        (25, 1),
        (27, 5),
        (31, 4),
        (33, 17),
        (37, 7),
        (39, 2),
        (43, 10),
        (45, 14),
        (49, 13),
        (51, 26),
    ],
    67: [
        (2, 8),
        (6, 25),
        (8, 20),
        (12, 1),
        (14, 5),
        (18, 4),
        (20, 17),
        (24, 7),
        (26, 2),
        (30, 10),
        (32, 14),
        (36, 13),
        (38, 26),
        (42, 16),
        (44, 11),
        (48, 19),
        (50, 23),
        (54, 22),
    ],
    68: [
        (3, 19),
        (5, 23),
        (9, 22),
        (11, 8),
        (15, 25),
        (17, 20),
        (21, 1),
        (23, 5),
        (27, 4),
        (29, 17),
        (33, 7),
        (35, 2),
        (39, 10),
        (41, 14),
        (45, 13),
        (47, 26),
        (51, 16),
        (53, 11),
    ],
    70: [
        (4, 22),
        (6, 8),
        (10, 25),
        (12, 20),
        (16, 1),
        (18, 5),
        (22, 4),
        (24, 17),
        (28, 7),
        (30, 2),
        (34, 10),
        (36, 14),
        (40, 13),
        (42, 26),
        (46, 16),
        (48, 11),
        (52, 19),
        (54, 23),
    ],
    71: [
        (1, 20),
        (5, 1),
        (7, 5),
        (11, 4),
        (13, 17),
        (17, 7),
        (19, 2),
        (23, 10),
        (25, 14),
        (29, 13),
        (31, 26),
        (35, 16),
        (37, 11),
        (41, 19),
        (43, 23),
        (47, 22),
        (49, 8),
        (53, 25),
    ],
    73: [
        (2, 16),
        (4, 11),
        (8, 19),
        (10, 23),
        (14, 22),
        (16, 8),
        (20, 25),
        (22, 20),
        (26, 1),
        (28, 5),
        (32, 4),
        (34, 17),
        (38, 7),
        (40, 2),
        (44, 10),
        (46, 14),
        (50, 13),
        (52, 26),
    ],
    74: [
        (1, 22),
        (3, 8),
        (7, 25),
        (9, 20),
        (13, 1),
        (15, 5),
        (19, 4),
        (21, 17),
        (25, 7),
        (27, 2),
        (31, 10),
        (33, 14),
        (37, 13),
        (39, 26),
        (43, 16),
        (45, 11),
        (49, 19),
        (51, 23),
    ],
    76: [
        (2, 20),
        (6, 1),
        (8, 5),
        (12, 4),
        (14, 17),
        (18, 7),
        (20, 2),
        (24, 10),
        (26, 14),
        (30, 13),
        (32, 26),
        (36, 16),
        (38, 11),
        (42, 19),
        (44, 23),
        (48, 22),
        (50, 8),
        (54, 25),
    ],
    77: [
        (3, 16),
        (5, 11),
        (9, 19),
        (11, 23),
        (15, 22),
        (17, 8),
        (21, 25),
        (23, 20),
        (27, 1),
        (29, 5),
        (33, 4),
        (35, 17),
        (39, 7),
        (41, 2),
        (45, 10),
        (47, 14),
        (51, 13),
        (53, 26),
    ],
    79: [
        (4, 16),
        (6, 11),
        (10, 19),
        (12, 23),
        (16, 22),
        (18, 8),
        (22, 25),
        (24, 20),
        (28, 1),
        (30, 5),
        (34, 4),
        (36, 17),
        (40, 7),
        (42, 2),
        (46, 10),
        (48, 14),
        (52, 13),
        (54, 26),
    ],
    80: [
        (1, 26),
        (5, 16),
        (7, 11),
        (11, 19),
        (13, 23),
        (17, 22),
        (19, 8),
        (23, 25),
        (25, 20),
        (29, 1),
        (31, 5),
        (35, 4),
        (37, 17),
        (41, 7),
        (43, 2),
        (47, 10),
        (49, 14),
        (53, 13),
    ],
}

F81 = tuple(sorted(CLASS_VECTOR))
FR27 = (1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26)
O81 = tuple(r for r in range(1, 81) if r % 3 == 1)

# ------------------------------------------------------------- the maps


def preimages(z: int, b: int = 1) -> list[int]:
    """Return C-preimages of z for (n/2 even, 3n+b odd).

    Always includes 2z, plus the odd child (z - b)/3 when it exists.
    """
    out = [2 * z]
    child, rem = divmod(z - b, 3)
    if rem == 0 and child > 0 and child % 2 == 1:
        out.append(child)
    return out


def k0_of(w: int, b: int = 1) -> int:
    """Return smallest k with 2^k w a branch node, for odd fertile w.

    b=1: k0 = 2 if w == 1 (mod 3) else 1; b=-1: swapped.
    """
    if b == 1:
        return 2 if w % 3 == 1 else 1
    return 1 if w % 3 == 1 else 2


def is_noncycle(w: int, cap: int = 10**4) -> bool:
    """Return whether odd w is off every C-cycle.

    Forward orbit: revisiting w means cycle; reaching the trivial cycle
    {1, 2, 4} without revisiting w means non-cycle (deterministic orbits).
    """
    if w in (1, 2, 4):
        return False
    v = c_step(w)
    for _ in range(cap):
        if v == w:
            return False
        if v == 1:
            return True
        v = c_step(v)
    raise RuntimeError(f'orbit of {w} undecided within cap')


def reaches(n: int, m: int, cache: dict[int, bool], cap: int = 10**4) -> bool:
    """Return whether the C-orbit of n hits m (memoized on orbit values).

    Exhaustion counts as False (undercount: a-fortiori valid for
    lower-bound checks).
    """
    path = []
    v = n
    for _ in range(cap):
        if v == m:
            hit = True
            break
        if v in cache:
            hit = cache[v]
            break
        path.append(v)
        if v == 1 and m not in (1, 2, 4):
            hit = False
            break
        v = c_step(v)
    else:
        hit = False
    for u in path:
        cache[u] = hit
    return hit


def box_count(w: int, box: int) -> int:
    """Return P*_w(box) = #{n : the whole C-path n -> w stays <= box}.

    Computed by exact backward BFS (preimages, pruned at the box).
    """
    if box < w:
        return 0
    seen = {w}
    stack = [w]
    while stack:
        v = stack.pop()
        for p in preimages(v):
            if p <= box and p not in seen:
                seen.add(p)
                stack.append(p)
    return len(seen)


# ----------------------------------------------- class-system derivation


def derive_tables(b: int = 1) -> dict[int, list[tuple[int, int]]]:
    """Re-derive the (s, r27) term tables of Lemma G4 from the map.

    z_i = 2^{s_i} w, s_i = k0 + 2i, i = 0..26 (J = 1: twenty-seven
    branch nodes); r27 is the child's EXACT mod-27 residue via Lemma
    D4(i). b=1: r27 = ((z mod 81) - 1)/3; b=-1 (children (z+1)/3):
    r27 = ((z mod 81) + 1)/3 mod 27. Keep fertile terms (3 nmid r27).
    """
    out = {}
    for m in F81:
        terms = []
        for i in range(27):
            s = k0_of(m, b) + 2 * i
            z = (pow(2, s, 81) * m) % 81
            r27 = (z - 1) // 3 if b == 1 else ((z + 1) // 3) % 27
            if r27 % 3 != 0:
                terms.append((s, r27))
        out[m] = terms
    return out


def inth_root(n: int, k: int) -> int:
    """Return floor(n^(1/k)) for integers n >= 0, k >= 1 (Newton)."""
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def truncated(s: int) -> bool:
    """Return exact branch rule at delta = 1/32.

    Truncate shift s iff alpha - s >= -delta, i.e. 3^32 >= 2^{32s - 1}
    (the rule depends on delta only, not on theta).
    """
    return 2 ** (DELTA_DEN * s - DELTA_NUM) <= 3**DELTA_DEN


def derive_weight(s: int, p: int, q: int, prec: int = 48) -> Fraction:
    """Return a certified rational lower bound w(s) <= lambda^{-t(s)} at lambda = 2^{p/q}.

    Denominator 2^prec. Untruncated: w^q <= 3^p 2^{q*prec - p*s} by Newton
    integer root. Truncated (only s = 1 here): w^{q*32} <= 2^{q*32*prec - p};
    at root order q*32 > 4096 the root is float-seeded and then verified and
    adjusted by the exact integer inequality.
    """
    if truncated(s):
        big_q = q * DELTA_DEN
        bound = 2 ** (big_q * prec - p * DELTA_NUM)
        if big_q > 4096:
            a = int(2.0 ** (prec - p * DELTA_NUM / big_q))
            while (a + 1) ** big_q <= bound:
                a += 1
        else:
            a = inth_root(bound, big_q)
        while a**big_q > bound:
            a -= 1
    else:
        a = inth_root(3**p * 2 ** (q * prec - p * s), q)
        while a**q * 2 ** (p * s) > 3**p * 2 ** (q * prec):
            a -= 1
    return Fraction(a, 2**prec)


def weight_sound(s: int, w: Fraction, p: int, q: int) -> bool:
    """Verify hypothesis (a) as a pure integer inequality."""
    if truncated(s):
        big_q = q * DELTA_DEN
        return w.numerator**big_q * 2 ** (p * DELTA_NUM) <= w.denominator**big_q
    return w.numerator**q * 2 ** (p * s) <= 3**p * w.denominator**q


def cert_margins(
    vector: dict[int, Fraction],
    tables: dict[int, list[tuple[int, int]]],
    weights: dict[int, Fraction],
) -> dict[int, Fraction]:
    """Return rhs_m - c_m for hypothesis (b) as exact Fractions.

    Uses the lift-group minimum cmin_{r27} = min over the three mod-81 lifts of r27.
    """
    cmin = {g: min(vector[g], vector[g + 27], vector[g + 54]) for g in FR27}
    return {
        m: sum(cmin[g] * weights[s] for s, g in terms) - vector[m]
        for m, terms in tables.items()
    }


# --------------------------------------------------------------- checks


def check_tables(checker: Checker) -> None:
    """Verify the re-derived 54-row term tables and truncation rules."""
    derived = derive_tables()
    checker.check(
        'term tables re-derived from the map == pinned (54 rows)', derived == TABLES
    )
    checker.check(
        'each row: eighteen terms, each fertile r27 once',
        all(sorted(g for _, g in t) == sorted(FR27) for t in TABLES.values()),
    )
    smax = max(s for terms in TABLES.values() for s, _ in terms)
    checker.check(
        'smax = 54, attained fertile ((54,1) in class m=4)',
        smax == SMAX and (54, 1) in TABLES[4],
    )
    checker.check('truncation rule: 3^32 > 2^31 (truncate s = 1)', 3**32 > 2**31)
    checker.check('truncation rule: 3^32 < 2^63 (keep s = 2)', 3**32 < 2**63)


def check_certificate(checker: Checker) -> dict[int, Fraction]:
    """Verify all 54 certificate inequalities and Step B / Step F bounds."""
    shifts = sorted({s for terms in TABLES.values() for s, _ in terms})
    weights = {s: derive_weight(s, THETA_P, THETA_Q) for s in shifts}
    checker.check(
        'weights: own derivation, all sound (integer form; s = 1 at root order 2048)',
        all(weight_sound(s, w, THETA_P, THETA_Q) for s, w in weights.items()),
    )
    checker.check(
        's = 1 weight is TIGHT (beats the closed form 1 - 41/2048 by > 5e-3)',
        weights[1] - (1 - Fraction(41, 2048)) > Fraction(5, 1000),
    )
    checker.check(
        'class vector min-normalized: min c_m = c_79 = 1, c_max = c_71',
        min(CLASS_VECTOR.values()) == CLASS_VECTOR[79] == 1
        and max(CLASS_VECTOR.values()) == CLASS_VECTOR[71],
    )
    cmin = {
        g: min(CLASS_VECTOR[g], CLASS_VECTOR[g + 27], CLASS_VECTOR[g + 54])
        for g in FR27
    }
    pinned_argmin = {
        1: 55,
        2: 29,
        4: 58,
        5: 32,
        7: 34,
        8: 35,
        10: 64,
        11: 65,
        13: 67,
        14: 68,
        16: 16,
        17: 17,
        19: 73,
        20: 47,
        22: 49,
        23: 77,
        25: 79,
        26: 53,
    }
    checker.check(
        'lift-group minima match the pinned assignment '
        '(cmin_25 = c_79 = 1, cmin_17 = c_17, ...)',
        all(cmin[g] == CLASS_VECTOR[a] for g, a in pinned_argmin.items()),
    )
    margins = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        'certificate inequalities: all FIFTY-FOUR margins > 0',
        all(v > 0 for v in margins.values()),
        f'min m=79: {float(margins[79]):.2e}, max m=71: {float(margins[71]):.2e}',
    )
    checker.check(
        'margin extremes at m = 79 (min) and m = 71 (max)',
        min(margins.values()) == margins[79] and max(margins.values()) == margins[71],
    )
    lhs = (C_4 * C_MAX) ** 64 * 2**2460
    checker.check(
        'Step F: (c_4 c_max)^64 2^2460 <= 3^41 (certifies c_4 <= Delta (3/64)^(41/64))',
        lhs <= 3**41,
        f'relative slack {float(1 - lhs / 3**41):.1e}',
    )
    checker.check(
        'Step B: c_4^64 2^246 <= 3^41 (c_4 <= (3/64)^(41/64))',
        C_4**64 * 2**246 <= 3**41,
    )
    return weights


def check_frontier(checker: Checker) -> None:
    """Verify higher exponents fail hypothesis (b) with this class vector.

    Weights are re-derived soundly at each higher exponent.
    """
    shifts = sorted({s for t in TABLES.values() for s, _ in t})
    for p, q, want_all, label in (
        (21, 32, True, '42/64 = 0.65625'),
        (1029, 1600, False, '1029/1600 = 0.643125'),
    ):
        weights = {s: derive_weight(s, p, q) for s in shifts}
        if not all(weight_sound(s, w, p, q) for s, w in weights.items()):
            raise RuntimeError(f'frontier weights failed soundness at {p}/{q}')
        margins = cert_margins(CLASS_VECTOR, TABLES, weights)
        failing = [m for m, v in margins.items() if v < 0]
        ok = (len(failing) == len(F81)) if want_all else bool(failing)
        checker.check(
            f'frontier: theta = {label} FAILS '
            f'{"every class" if want_all else "feasibility"}',
            ok,
            f'{len(failing)}/54 classes fail',
        )


def check_mirror(checker: Checker, weights: dict[int, Fraction]) -> None:
    """Check 3n-1 mirror negation relabeling and identical margins."""
    mirror = derive_tables(b=-1)
    iso = all(mirror[81 - m] == [(s, (27 - g) % 27) for s, g in TABLES[m]] for m in F81)
    checker.check(
        '3n-1 mirror: term tables = negation relabeling '
        '(m -> 81-m, r27 -> 27-r27) of C tables',
        iso,
    )
    relabeled = {81 - m: CLASS_VECTOR[m] for m in F81}
    mm = cert_margins(relabeled, mirror, weights)
    cm = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        '3n-1 mirror: relabeled vector satisfies the mirror '
        'certificate with IDENTICAL margins',
        sorted(mm.values()) == sorted(cm.values()) and all(v > 0 for v in mm.values()),
    )


def check_window(checker: Checker, w_top: int) -> None:
    """Verify Lemma D4 against the real map (not just residue algebra)."""
    ok_o = ok_terms = ok_lift = True
    for w in range(1, w_top + 1, 2):
        if w % 3 == 0:
            continue
        k0 = k0_of(w)
        zs = [2 ** (k0 + 2 * i) * w for i in range(27)]
        if sorted(z % 81 for z in zs) != list(O81):
            ok_o = False
        terms = []
        for z in zs:
            if z % 6 != 4:  # branch node on the real ray
                raise RuntimeError(f'branch node failed z % 6 == 4: w={w}, z={z}')
            u = (z - 1) // 3
            if u % 3 != 0:
                s = (z // w).bit_length() - 1
                terms.append((s, u % 27))
        if terms != TABLES[w % 81]:
            ok_terms = False
        # D4(iv) on actual ray elements: the three mod-243 lift
        # classes of w send each term's child to the three mod-81
        # lifts of r27
        for s, g in TABLES[w % 81]:
            got = {(2**s * (w + 81 * j) - 1) // 3 % 81 for j in range(3)}
            if got != {g, g + 27, g + 54}:
                ok_lift = False
    checker.check(
        f'D4(iii) on the real map: twenty-seven branch '
        f'nodes hit O81 once each, fertile odd w <= {w_top}',
        ok_o,
    )
    checker.check(
        f'D4(i) on the real map: children match the class '
        f'table of w mod 81 term-by-term, w <= {w_top}',
        ok_terms,
    )
    checker.check(f'D4(iv) lift-image exactness on ray elements, w <= {w_top}', ok_lift)


def designated_child(m: int) -> tuple[int, int] | None:
    """Return Step A first fertile non-cycle child (u, s) of R(m)'s first triple."""
    k0 = {4: 0, 2: 1, 1: 2, 5: 1}[m % 6]
    for i in range(3):
        s = k0 + 2 * i
        u, rem = divmod(2**s * m - 1, 3)
        if rem == 0 and u % 3 != 0 and is_noncycle(u):
            return u, s
    return None


def check_step_a(checker: Checker, m_top: int) -> None:
    """Verify Step A designated fertile non-cycle child up to m_top."""
    checker.check(
        'Step A worked instances: m=1,2,4 -> u=5 at s=4,3,2',
        designated_child(1) == (5, 4)
        and designated_child(2) == (5, 3)
        and designated_child(4) == (5, 2),
    )
    ok = True
    for m in range(1, m_top + 1):
        if m % 3 == 0:
            continue
        got = designated_child(m)
        if got is None:
            ok = False
            break
        u, s = got
        if not (s <= 6 and 3 * u + 1 == 2**s * m and 3 * u < 64 * m):
            ok = False
            break
        v, hops = u, 0  # membership: forward orbit of u must hit m
        while v != m and hops < 200:
            v, hops = c_step(v), hops + 1
        if v != m:
            ok = False
            break
    checker.check(
        f'Step A: designated fertile non-cycle child exists '
        f'with s <= 6, u < (64/3)m, u in Pred(m), all fertile '
        f'm <= {m_top}',
        ok,
    )


def floor_quarter_pow2(mult: int, q4: int) -> int:
    """Return floor(mult * 2^{q4/4}) = floor((mult^4 2^q4)^(1/4)) exactly."""
    return inth_root(mult**4 * 2**q4, 4)


def check_recursion(
    checker: Checker, w_top: int, q4_top: int, deep: list[tuple[int, int]]
) -> None:
    """Verify Lemma F at J = 1 on box-closure counts at quarter-integer heights.

    Boxes are floored exactly via fourth roots; usable terms have s_i <= y.
    0 violations required. Coverage: activation thresholds are crossed for
    shifts s <= floor(max y) only -- s <= 21 at the deep spots of the default
    (full) run; deeper shifts are structurally covered by the window checks
    and Lemma F's shift-uniformity (_proof.md Remark 2).
    """
    grid = []
    for w in range(5, w_top + 1, 2):
        if w % 3 == 0 or not is_noncycle(w):
            continue
        grid += [(w, q4) for q4 in range(4 * k0_of(w), q4_top + 1)]
    grid += deep
    pairs = violations = fractional = 0
    for w, q4 in grid:
        pairs += 1
        fractional += q4 % 4 != 0
        lhs = box_count(w, floor_quarter_pow2(w, q4))
        rhs = 0
        for i in range(27):
            s = k0_of(w) + 2 * i
            if 4 * s > q4:
                break
            z = 2**s * w
            u = (z - 1) // 3
            if u % 3 != 0:
                rhs += box_count(u, floor_quarter_pow2(z - 1, q4 - 4 * s))
        if lhs < rhs:
            violations += 1
    checker.check(
        f'Lemma F recursion control at quarter-integer y: 0 '
        f'violations on {pairs} (w, y) pairs ({fractional} '
        f'fractional; fertile odd non-cycle w <= {w_top}, '
        f'y <= {Fraction(q4_top, 4)}, deep spots '
        f'{sorted({w for w, _ in deep})})',
        violations == 0,
        f'{violations} violations',
    )


def check_theorem(checker: Checker, roots: list[int], x_max: int) -> None:
    """Verify P_m(x) >= c_4 (x/m)^(41/64) for all real x in [m, x_max] via arrivals.

    On [p_i, p_{i+1}) the count is i and the floor is increasing, so the
    pure-integer check (i den)^64 m^41 >= num^64 p_{i+1}^41 at every
    consecutive pair (plus the tail at x_max) covers every real x.
    """
    num, den = C_4.numerator, C_4.denominator
    num_q, den_q = num**64, den**64
    for m in roots:
        cache = {}
        arrivals = [n for n in range(1, x_max + 1) if reaches(n, m, cache)]
        m_p = m**41
        ok = m in arrivals  # P_m(m) >= 1
        for i in range(1, len(arrivals)):
            if arrivals[i] <= m:
                continue  # below the claim's range x >= m
            if i**64 * den_q * m_p < num_q * arrivals[i] ** 41:
                ok = False
                break
        if len(arrivals) ** 64 * den_q * m_p < num_q * x_max**41:
            ok = False
        checker.check(
            f'theorem: floor holds for all real x in '
            f'[{m}, {x_max}], root m = {m} '
            f'(P = {len(arrivals)})',
            ok,
        )


def check_untruncated(checker: Checker) -> None:
    """Certify the untruncated k = 4 Perron value gamma_4 within 5e-4 of 0.6891080.

    Float power iteration proposes positive candidate eigenvectors for the
    untruncated system (t(1) = 1 - alpha kept advanced), and 256-bit
    flint.arb Collatz-Wielandt bounds certify strictly that the spectral
    radius exceeds 1 at theta_lo = 688608/10^6 and falls below 1 at
    theta_hi = 689608/10^6, enclosing gamma_4 within 5e-4 of 0.6891080.
    """
    alpha_f = math.log2(3.0)

    def propose_vec(theta_f: float, iters: int = 400) -> dict[int, int]:
        lam = 2.0**theta_f
        v = dict.fromkeys(F81, 1.0)
        for _ in range(iters):
            vm = {g: min(v[g], v[g + 27], v[g + 54]) for g in FR27}
            nv = {
                m: sum(vm[g] * lam ** (alpha_f - s) for s, g in TABLES[m]) for m in F81
            }
            mx = max(nv.values())
            v = {m: nv[m] / mx for m in F81}
        scale = 10**12
        return {m: max(1, round(v[m] * scale)) for m in F81}

    flint.ctx.prec = 256
    alpha_a = flint.arb(3).log() / flint.arb(2).log()
    ln2 = flint.arb(2).log()

    def certify_side(theta_q: Fraction, want_gt_one: bool) -> bool:
        theta_a = flint.arb(theta_q.numerator) / flint.arb(theta_q.denominator)
        v_int = propose_vec(float(theta_q))
        v_a = {m: flint.arb(v_int[m]) for m in F81}
        vm_int = {g: min(v_int[g], v_int[g + 27], v_int[g + 54]) for g in FR27}
        vm_a = {g: flint.arb(vm_int[g]) for g in FR27}
        # Weight 2^{theta * (alpha - s)} = exp(theta * (alpha - s) * ln 2)
        w_cache: dict[int, flint.arb] = {}
        for m in F81:
            acc = flint.arb(0)
            for s, g in TABLES[m]:
                if s not in w_cache:
                    w_cache[s] = (theta_a * (alpha_a - s) * ln2).exp()
                acc += vm_a[g] * w_cache[s]
            if want_gt_one:
                if not bool(acc > v_a[m]):
                    return False
            else:
                if not bool(acc < v_a[m]):
                    return False
        return True

    theta_lo = Fraction(688608, 10**6)  # 0.6891080 - 5e-4
    theta_hi = Fraction(689608, 10**6)  # 0.6891080 + 5e-4
    lo_ok = certify_side(theta_lo, want_gt_one=True)
    hi_ok = certify_side(theta_hi, want_gt_one=False)
    checker.check(
        'untruncated k = 4 Perron value gamma_4 certified in '
        '(0.688608, 0.689608) (within 5e-4 of K-L 0.6891080)',
        lo_ok and hi_ok,
        f'lo_ok={lo_ok}, hi_ok={hi_ok}',
    )


def main() -> int:
    """Run all L149 verification checks."""
    arguments = evidence_parser(
        'Verify L149: the 41/64 predecessor-pressure floor (ladder '
        'rung 4) and its exact-rational Perron certificate.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    window_top = 100 if quick else 1000
    step_a_top = 60 if quick else 400
    # quarter-grid recursion: quick w <= 13, y <= 41/4; full w <= 25,
    # y <= 51/4 plus deep spots to y = 21 (boxes 2^21 w -- the s <= 21
    # activation ceiling; s > 21 is not empirically reachable, see
    # docstring item 11)
    rec_w_top, rec_q4_top = (13, 41) if quick else (25, 51)
    deep = [] if quick else [(w, q4) for w in (5, 7, 13) for q4 in (73, 80, 84)]
    theorem_roots = [5, 7] if quick else [1, 4, 5, 7, 8, 11, 25]
    x_max = 2**13 if quick else 2**18

    check_tables(checker)
    weights = check_certificate(checker)
    check_frontier(checker)
    check_mirror(checker, weights)
    check_window(checker, window_top)
    check_step_a(checker, step_a_top)
    check_recursion(checker, rec_w_top, rec_q4_top, deep)
    check_theorem(checker, theorem_roots, x_max)
    if not quick:
        check_untruncated(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
