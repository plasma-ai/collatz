---
name: theory/g2_divergence/b1/L149_kl_ladder_rung4/_proof
desc: |
  Proof of L149 (ladder rung 4, theta_4 = 41/64): the mod-81 window
  (Lemma D4, proved here), the ray-block recursion (Lemma F,
  consumed verbatim from L52), the truncated 54-class system with
  min over mod-81 lifts (Lemma G4), linear growth by monotone
  y-induction on the base interval [0, 54] (Lemma H4), the
  exact-rational Perron certificate at lambda = 2^(41/64), and the
  six-step assembly. Every load-bearing inequality is an integer
  comparison.
tags: []
sources: []
created: 2026-07-23T21:50:00Z
updated: 2026-10-31T21:00:00Z
---

# theory/g2_divergence/b1/L149_kl_ladder_rung4/_proof

[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|..]]

***

**Theorem (L149).** For every m in Z+ with 3 not dividing m and
every real x >= m, on the charter map C (C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n):

    P_m(x) >= c_4 (x/m)^(41/64),

where P_m(x) = #{n <= x : C^k(n) = m for some k >= 0} and

    c_4 = 236623599 / 222935164968095780060
        = 1.0614...e-12   (a certified rational lower bound on
                           2^(-615/16) 3^(41/64) / c_max,
                           c_max = 403527065/78874533; Step F).

Constants: theta_4 = 41/64 = 0.640625, c_4 as above, K = 1
(threshold x >= m). All absolute; no residual m-dependence beyond
the x/m scaling. No exceptional roots; cycle members (actual or
hypothetical) and even roots included. Sterile roots (3 | m) are
genuinely excluded: there P_m(x) = floor(log2(x/m)) + 1 exactly
(Lemma B(ii) of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|L40's proof]],
the ray-only count), so no power lower bound can hold.

Map discipline: everything below is native to C. No shortcut-map
(T) or Syracuse statement is used anywhere in the proof.

## 0. Conventions and counting objects

Fertile odd w: w odd with 3 not dividing w. Branch node: an integer
z == 4 (mod 6). alpha := log2 3 (irrational; used only as an
exponent of 2, never floated). All cutoffs x and renormalized
heights y are REAL numbers.

**Box-closure counts** (as in
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
Section 0, restated for self-containment). For w in Z+ and real
X >= w,

    P*_w(X) := #{n in Z+ : there exist n = a_0, a_1, ..., a_r = w
                with a_{j+1} = C(a_j) and a_j <= X for all j},

and P*_w(X) := 0 for X < w. Then P_m(x) >= P*_m(x) for all real x
(the box condition only restricts), P*_w is nondecreasing in X, and
the renormalization

    G_w(y) := P*_w(2^y w)   for real y >= 0

is nondecreasing with G_w(y) >= 1 (the trivial path n = w).

**Ray geometry** (Lemmas A and B(i) of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|L40's proof]]).
For fertile odd w, the branch nodes on the ray R(w) = {2^k w :
k >= 0} sit at exponents k0, k0 + 2, k0 + 4, ..., where
k0 = k0(w) = 2 if w == 1 (mod 3) and k0 = 1 if w == 2 (mod 3).
Write

    s_i := k0 + 2i,   z_i := 2^{s_i} w,   u_i := (z_i - 1)/3
    (i = 0, 1, 2, ...).

Each u_i is the unique odd C-preimage of z_i (Lemma A); u_i is odd;
3 u_i + 1 = z_i exactly.

**Cycles.** "w is non-cycle" means w lies on no C-cycle
({1, 2, 4} is the known one; nothing is assumed about others).

## 1. Lemma D4 (the mod-81 window) and Lemma F (cited)

**Lemma D4.** *Let z == 4 (mod 6) be a branch node. Then:*

*(i) z mod 81 lies in O81 := {r : 1 <= r < 81, r == 1 (mod 3)} (the
twenty-seven residues == 1 (mod 3)), and the child's mod-27 residue
is determined exactly:*

    u = (z - 1)/3  ==>  u mod 27 = ((z mod 81) - 1)/3.

*(ii) Multiplication by 4 acts on O81 as a single 27-cycle:
ord_81(4) = 27, and O81 is the orbit of any of its members.*

*(iii) For fertile odd w, any 27 consecutive branch nodes z_i,
z_{i+1} = 4 z_i, ..., z_{i+26} realize each residue of O81 mod 81
exactly once; their odd children realize each mod-27 residue in
{0, 1, ..., 26} exactly once; exactly eighteen children are fertile
(u mod 3 != 0, equivalently z !== 1 (mod 9)), realizing each fertile
mod-27 residue r27 in FR27 := {1, 2, 4, 5, 7, 8, 10, 11, 13, 14,
16, 17, 19, 20, 22, 23, 25, 26} exactly once.*

*(iv) The child's mod-81 class is NOT determined by z mod 81: it
needs z mod 243. For any branch node z and its child u with
r27 = u mod 27, the three mod-243 lifts of z mod 81 send u into the
three mod-81 lifts {r27, r27 + 27, r27 + 54} of r27, exactly one
each.*

Proof. (i) z == 4 (mod 6) gives z == 1 (mod 3), so z mod 81 is in
O81. Write z = 81t + r with r in O81; then u = (z - 1)/3 =
27t + (r - 1)/3 with (r - 1)/3 an integer in {0, ..., 26}, so
u mod 27 = (r - 1)/3.

(ii) The 27 powers 4^1, 4^2, ..., 4^27 mod 81 are

    4, 16, 64, 13, 52, 46, 22, 7, 28, 31, 43, 10, 40, 79, 73, 49,
    34, 55, 58, 70, 37, 67, 25, 19, 76, 61, 1

-- twenty-seven distinct values (a hand check needs only the
doubling chain mod 81; the evidence re-derives it on every run), so
ord_81(4) = 27. The orbit of 1 has 27 elements and is contained in
O81 (each 4^i == 1 (mod 3)); #O81 = 27, so the orbit IS O81, and
the orbit of any member likewise (multiplication by a unit is a
bijection of the orbit).

(iii) z_{i+1} = 4 z_i (consecutive branch exponents differ by 2, by
the ray geometry above), so 27 consecutive branch nodes are
z_i * {4^0, ..., 4^26}, hitting O81 once each by (ii). The
children's mod-27 residues are ((r - 1)/3 : r in O81) =
{0, 1, ..., 26}, once each by (i). u mod 3 = (u mod 27) mod 3
vanishes iff (z mod 81) == 1 (mod 9), which holds for exactly nine
members of O81 (the residues 1, 10, 19, 28, 37, 46, 55, 64, 73);
the fertile eighteen are the rest, and their mod-27 residues are
exactly FR27, once each.

(iv) Write z = 243t + r243. Then u = 81t + (r243 - 1)/3, so
u mod 81 = ((r243 - 1)/3) mod 81 is determined by z mod 243 and
ranges, as r243 ranges over the three mod-243 lifts
r81 + {0, 81, 162} of r81 := z mod 81, over
(r81 - 1)/3 + {0, 27, 54} -- the three mod-81 lifts of
r27 = ((r81 - 1)/3) mod 27, one each. QED

**Lemma F (cited verbatim from
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
Section 1).** *Let w be fertile odd and NON-CYCLE, let y >= 0 be
real, and let I be any finite set of branch-node indices with
s_i <= y for every i in I. Then*

    G_w(y) >= sum_{i in I, u_i fertile} G_{u_i}(y - s_i + alpha),

*with every child argument y - s_i + alpha >= alpha > 0.* Its proof
(injection of each child's box-closure into w's box, pairwise
disjointness via forced descent for non-cycle w, children of
non-cycle w non-cycle) is depth-agnostic -- it never references the
modulus 9 -- and shift-uniform -- it never cases on the shift s --
and is consumed here unchanged.

## 2. Lemma G4 (the truncated 54-class system)

Fix J = 1 ray block: indices i = 0, ..., 26, twenty-seven branch
nodes, eighteen fertile terms per class (Lemma D4(iii)). Let
F81 := {m : 1 <= m < 81, m !== 0 (mod 3)} (the 54 fertile classes
mod 81) and define, for m in F81,

    H^m(y) := inf{G_w(y) : w fertile odd non-cycle,
                  w == m (mod 81)}   for real y >= 0,

with inf over the empty set := +infinity. Each H^m is nondecreasing
with values in [1, +infinity].

**Term tables.** For w == m (mod 81) the pairs (s_i, r27_i) with
r27_i := u_i mod 27 depend only on m: z_i mod 81 = 2^{s_i} m mod 81
and Lemma D4(i) gives r27_i = ((z_i mod 81) - 1)/3. The powers of 2
mod 81 for s = 1..54 are

    2, 4, 8, 16, 32, 64, 47, 13, 26, 52, 23, 46, 11, 22, 44, 7,
    14, 28, 56, 31, 62, 43, 5, 10, 20, 40, 80, 79, 77, 73, 65, 49,
    17, 34, 68, 55, 29, 58, 35, 70, 59, 37, 74, 67, 53, 25, 50, 19,
    38, 76, 71, 61, 41, 1

-- ord_81(2) = 54, so one k0-parity sweep of s = k0 + 2i,
i = 0..26, is exactly one mult-by-4 orbit. Dropping the sterile
terms (r27 == 0 (mod 3)) leaves, for each class, eighteen pairs
(s, r27):

    m= 1 (k0=2): (2,1), (4,5), (8,4), (10,17), (14,7), (16,2), (20,10),
              (22,14), (26,13), (28,26), (32,16), (34,11), (38,19),
              (40,23), (44,22), (46,8), (50,25), (52,20)
    m= 2 (k0=1): (1,1), (3,5), (7,4), (9,17), (13,7), (15,2), (19,10),
              (21,14), (25,13), (27,26), (31,16), (33,11), (37,19),
              (39,23), (43,22), (45,8), (49,25), (51,20)
    m= 4 (k0=2): (2,5), (6,4), (8,17), (12,7), (14,2), (18,10),
              (20,14), (24,13), (26,26), (30,16), (32,11), (36,19),
              (38,23), (42,22), (44,8), (48,25), (50,20), (54,1)
    m= 5 (k0=1): (3,13), (5,26), (9,16), (11,11), (15,19), (17,23),
              (21,22), (23,8), (27,25), (29,20), (33,1), (35,5),
              (39,4), (41,17), (45,7), (47,2), (51,10), (53,14)
    m= 7 (k0=2): (4,10), (6,14), (10,13), (12,26), (16,16), (18,11),
              (22,19), (24,23), (28,22), (30,8), (34,25), (36,20),
              (40,1), (42,5), (46,4), (48,17), (52,7), (54,2)
    m= 8 (k0=1): (1,5), (5,4), (7,17), (11,7), (13,2), (17,10),
              (19,14), (23,13), (25,26), (29,16), (31,11), (35,19),
              (37,23), (41,22), (43,8), (47,25), (49,20), (53,1)
    m=10 (k0=2): (2,13), (4,26), (8,16), (10,11), (14,19), (16,23),
              (20,22), (22,8), (26,25), (28,20), (32,1), (34,5),
              (38,4), (40,17), (44,7), (46,2), (50,10), (52,14)
    m=11 (k0=1): (1,7), (3,2), (7,10), (9,14), (13,13), (15,26),
              (19,16), (21,11), (25,19), (27,23), (31,22), (33,8),
              (37,25), (39,20), (43,1), (45,5), (49,4), (51,17)
    m=13 (k0=2): (2,17), (6,7), (8,2), (12,10), (14,14), (18,13),
              (20,26), (24,16), (26,11), (30,19), (32,23), (36,22),
              (38,8), (42,25), (44,20), (48,1), (50,5), (54,4)
    m=14 (k0=1): (3,10), (5,14), (9,13), (11,26), (15,16), (17,11),
              (21,19), (23,23), (27,22), (29,8), (33,25), (35,20),
              (39,1), (41,5), (45,4), (47,17), (51,7), (53,2)
    m=16 (k0=2): (4,4), (6,17), (10,7), (12,2), (16,10), (18,14),
              (22,13), (24,26), (28,16), (30,11), (34,19), (36,23),
              (40,22), (42,8), (46,25), (48,20), (52,1), (54,5)
    m=17 (k0=1): (1,11), (5,19), (7,23), (11,22), (13,8), (17,25),
              (19,20), (23,1), (25,5), (29,4), (31,17), (35,7), (37,2),
              (41,10), (43,14), (47,13), (49,26), (53,16)
    m=19 (k0=2): (2,25), (4,20), (8,1), (10,5), (14,4), (16,17),
              (20,7), (22,2), (26,10), (28,14), (32,13), (34,26),
              (38,16), (40,11), (44,19), (46,23), (50,22), (52,8)
    m=20 (k0=1): (1,13), (3,26), (7,16), (9,11), (13,19), (15,23),
              (19,22), (21,8), (25,25), (27,20), (31,1), (33,5),
              (37,4), (39,17), (43,7), (45,2), (49,10), (51,14)
    m=22 (k0=2): (2,2), (6,10), (8,14), (12,13), (14,26), (18,16),
              (20,11), (24,19), (26,23), (30,22), (32,8), (36,25),
              (38,20), (42,1), (44,5), (48,4), (50,17), (54,7)
    m=23 (k0=1): (3,7), (5,2), (9,10), (11,14), (15,13), (17,26),
              (21,16), (23,11), (27,19), (29,23), (33,22), (35,8),
              (39,25), (41,20), (45,1), (47,5), (51,4), (53,17)
    m=25 (k0=2): (4,25), (6,20), (10,1), (12,5), (16,4), (18,17),
              (22,7), (24,2), (28,10), (30,14), (34,13), (36,26),
              (40,16), (42,11), (46,19), (48,23), (52,22), (54,8)
    m=26 (k0=1): (1,17), (5,7), (7,2), (11,10), (13,14), (17,13),
              (19,26), (23,16), (25,11), (29,19), (31,23), (35,22),
              (37,8), (41,25), (43,20), (47,1), (49,5), (53,4)
    m=28 (k0=2): (2,10), (4,14), (8,13), (10,26), (14,16), (16,11),
              (20,19), (22,23), (26,22), (28,8), (32,25), (34,20),
              (38,1), (40,5), (44,4), (46,17), (50,7), (52,2)
    m=29 (k0=1): (1,19), (3,23), (7,22), (9,8), (13,25), (15,20),
              (19,1), (21,5), (25,4), (27,17), (31,7), (33,2), (37,10),
              (39,14), (43,13), (45,26), (49,16), (51,11)
    m=31 (k0=2): (2,14), (6,13), (8,26), (12,16), (14,11), (18,19),
              (20,23), (24,22), (26,8), (30,25), (32,20), (36,1),
              (38,5), (42,4), (44,17), (48,7), (50,2), (54,10)
    m=32 (k0=1): (3,4), (5,17), (9,7), (11,2), (15,10), (17,14),
              (21,13), (23,26), (27,16), (29,11), (33,19), (35,23),
              (39,22), (41,8), (45,25), (47,20), (51,1), (53,5)
    m=34 (k0=2): (4,19), (6,23), (10,22), (12,8), (16,25), (18,20),
              (22,1), (24,5), (28,4), (30,17), (34,7), (36,2), (40,10),
              (42,14), (46,13), (48,26), (52,16), (54,11)
    m=35 (k0=1): (1,23), (5,22), (7,8), (11,25), (13,20), (17,1),
              (19,5), (23,4), (25,17), (29,7), (31,2), (35,10),
              (37,14), (41,13), (43,26), (47,16), (49,11), (53,19)
    m=37 (k0=2): (2,22), (4,8), (8,25), (10,20), (14,1), (16,5),
              (20,4), (22,17), (26,7), (28,2), (32,10), (34,14),
              (38,13), (40,26), (44,16), (46,11), (50,19), (52,23)
    m=38 (k0=1): (1,25), (3,20), (7,1), (9,5), (13,4), (15,17), (19,7),
              (21,2), (25,10), (27,14), (31,13), (33,26), (37,16),
              (39,11), (43,19), (45,23), (49,22), (51,8)
    m=40 (k0=2): (2,26), (6,16), (8,11), (12,19), (14,23), (18,22),
              (20,8), (24,25), (26,20), (30,1), (32,5), (36,4),
              (38,17), (42,7), (44,2), (48,10), (50,14), (54,13)
    m=41 (k0=1): (3,1), (5,5), (9,4), (11,17), (15,7), (17,2), (21,10),
              (23,14), (27,13), (29,26), (33,16), (35,11), (39,19),
              (41,23), (45,22), (47,8), (51,25), (53,20)
    m=43 (k0=2): (4,13), (6,26), (10,16), (12,11), (16,19), (18,23),
              (22,22), (24,8), (28,25), (30,20), (34,1), (36,5),
              (40,4), (42,17), (46,7), (48,2), (52,10), (54,14)
    m=44 (k0=1): (1,2), (5,10), (7,14), (11,13), (13,26), (17,16),
              (19,11), (23,19), (25,23), (29,22), (31,8), (35,25),
              (37,20), (41,1), (43,5), (47,4), (49,17), (53,7)
    m=46 (k0=2): (2,7), (4,2), (8,10), (10,14), (14,13), (16,26),
              (20,16), (22,11), (26,19), (28,23), (32,22), (34,8),
              (38,25), (40,20), (44,1), (46,5), (50,4), (52,17)
    m=47 (k0=1): (1,4), (3,17), (7,7), (9,2), (13,10), (15,14),
              (19,13), (21,26), (25,16), (27,11), (31,19), (33,23),
              (37,22), (39,8), (43,25), (45,20), (49,1), (51,5)
    m=49 (k0=2): (2,11), (6,19), (8,23), (12,22), (14,8), (18,25),
              (20,20), (24,1), (26,5), (30,4), (32,17), (36,7), (38,2),
              (42,10), (44,14), (48,13), (50,26), (54,16)
    m=50 (k0=1): (3,25), (5,20), (9,1), (11,5), (15,4), (17,17),
              (21,7), (23,2), (27,10), (29,14), (33,13), (35,26),
              (39,16), (41,11), (45,19), (47,23), (51,22), (53,8)
    m=52 (k0=2): (4,7), (6,2), (10,10), (12,14), (16,13), (18,26),
              (22,16), (24,11), (28,19), (30,23), (34,22), (36,8),
              (40,25), (42,20), (46,1), (48,5), (52,4), (54,17)
    m=53 (k0=1): (1,8), (5,25), (7,20), (11,1), (13,5), (17,4),
              (19,17), (23,7), (25,2), (29,10), (31,14), (35,13),
              (37,26), (41,16), (43,11), (47,19), (49,23), (53,22)
    m=55 (k0=2): (2,19), (4,23), (8,22), (10,8), (14,25), (16,20),
              (20,1), (22,5), (26,4), (28,17), (32,7), (34,2), (38,10),
              (40,14), (44,13), (46,26), (50,16), (52,11)
    m=56 (k0=1): (1,10), (3,14), (7,13), (9,26), (13,16), (15,11),
              (19,19), (21,23), (25,22), (27,8), (31,25), (33,20),
              (37,1), (39,5), (43,4), (45,17), (49,7), (51,2)
    m=58 (k0=2): (2,23), (6,22), (8,8), (12,25), (14,20), (18,1),
              (20,5), (24,4), (26,17), (30,7), (32,2), (36,10),
              (38,14), (42,13), (44,26), (48,16), (50,11), (54,19)
    m=59 (k0=1): (3,22), (5,8), (9,25), (11,20), (15,1), (17,5),
              (21,4), (23,17), (27,7), (29,2), (33,10), (35,14),
              (39,13), (41,26), (45,16), (47,11), (51,19), (53,23)
    m=61 (k0=2): (4,1), (6,5), (10,4), (12,17), (16,7), (18,2),
              (22,10), (24,14), (28,13), (30,26), (34,16), (36,11),
              (40,19), (42,23), (46,22), (48,8), (52,25), (54,20)
    m=62 (k0=1): (1,14), (5,13), (7,26), (11,16), (13,11), (17,19),
              (19,23), (23,22), (25,8), (29,25), (31,20), (35,1),
              (37,5), (41,4), (43,17), (47,7), (49,2), (53,10)
    m=64 (k0=2): (2,4), (4,17), (8,7), (10,2), (14,10), (16,14),
              (20,13), (22,26), (26,16), (28,11), (32,19), (34,23),
              (38,22), (40,8), (44,25), (46,20), (50,1), (52,5)
    m=65 (k0=1): (1,16), (3,11), (7,19), (9,23), (13,22), (15,8),
              (19,25), (21,20), (25,1), (27,5), (31,4), (33,17),
              (37,7), (39,2), (43,10), (45,14), (49,13), (51,26)
    m=67 (k0=2): (2,8), (6,25), (8,20), (12,1), (14,5), (18,4),
              (20,17), (24,7), (26,2), (30,10), (32,14), (36,13),
              (38,26), (42,16), (44,11), (48,19), (50,23), (54,22)
    m=68 (k0=1): (3,19), (5,23), (9,22), (11,8), (15,25), (17,20),
              (21,1), (23,5), (27,4), (29,17), (33,7), (35,2), (39,10),
              (41,14), (45,13), (47,26), (51,16), (53,11)
    m=70 (k0=2): (4,22), (6,8), (10,25), (12,20), (16,1), (18,5),
              (22,4), (24,17), (28,7), (30,2), (34,10), (36,14),
              (40,13), (42,26), (46,16), (48,11), (52,19), (54,23)
    m=71 (k0=1): (1,20), (5,1), (7,5), (11,4), (13,17), (17,7), (19,2),
              (23,10), (25,14), (29,13), (31,26), (35,16), (37,11),
              (41,19), (43,23), (47,22), (49,8), (53,25)
    m=73 (k0=2): (2,16), (4,11), (8,19), (10,23), (14,22), (16,8),
              (20,25), (22,20), (26,1), (28,5), (32,4), (34,17),
              (38,7), (40,2), (44,10), (46,14), (50,13), (52,26)
    m=74 (k0=1): (1,22), (3,8), (7,25), (9,20), (13,1), (15,5), (19,4),
              (21,17), (25,7), (27,2), (31,10), (33,14), (37,13),
              (39,26), (43,16), (45,11), (49,19), (51,23)
    m=76 (k0=2): (2,20), (6,1), (8,5), (12,4), (14,17), (18,7), (20,2),
              (24,10), (26,14), (30,13), (32,26), (36,16), (38,11),
              (42,19), (44,23), (48,22), (50,8), (54,25)
    m=77 (k0=1): (3,16), (5,11), (9,19), (11,23), (15,22), (17,8),
              (21,25), (23,20), (27,1), (29,5), (33,4), (35,17),
              (39,7), (41,2), (45,10), (47,14), (51,13), (53,26)
    m=79 (k0=2): (4,16), (6,11), (10,19), (12,23), (16,22), (18,8),
              (22,25), (24,20), (28,1), (30,5), (34,4), (36,17),
              (40,7), (42,2), (46,10), (48,14), (52,13), (54,26)
    m=80 (k0=1): (1,26), (5,16), (7,11), (11,19), (13,23), (17,22),
              (19,8), (23,25), (25,20), (29,1), (31,5), (35,4),
              (37,17), (41,7), (43,2), (47,10), (49,14), (53,13)

(One-line derivation per row: z mod 81 = 2^s m mod 81 from the
power list above; r27 = ((z mod 81) - 1)/3; keep r27 !== 0 (mod 3).
Every row realizes each r27 in FR27 exactly once -- Lemma D4(iii).
The maximal shift over all classes is smax := 54 = k0 + 2*26 with
k0 = 2, attained fertile, e.g. the term (54, 1) in class m = 4. The
evidence re-derives these tables from the residue rules and against
real ray elements on every run.)

*Lemma G4. For every m in F81 and every real y > smax = 54:*

    H^m(y) >= sum over the eighteen terms (s, r27) of class m of
              M^{r27}(y - t(s)),

*where M^{r27}(t) := min{H^{m'}(t) : m' in F81, m' == r27 (mod 27)}
(min over the three mod-81 lifts of the child's exact mod-27
residue), and the retardations are*

    t(s) := s - alpha        if s >= 2   (then t(s) >= 2 - alpha),
    t(s) := delta := 1/32    if s = 1    (truncated advanced term).

*Every argument satisfies 0 < y - t(s) <= y - delta.*

Proof. Fix w fertile odd non-cycle with w == m (mod 81), and apply
Lemma F with I = {0, ..., 26} (valid: every s_i <= smax = 54 < y).
For each fertile term,

    G_{u_i}(y - s_i + alpha) >= H^{u_i mod 81}(y - s_i + alpha)
                             >= M^{r27_i}(y - s_i + alpha):

the first inequality because u_i is a MEMBER of the defining family
of H^{u_i mod 81} (u_i is fertile odd -- r27_i !== 0 (mod 3) -- and
non-cycle because children of non-cycle roots are non-cycle, part
of Lemma F's package); the second because u_i mod 81 is one of the
three mod-81 lifts of r27_i = u_i mod 27 (Lemma D4(iv)), all of
which lie in F81 (a lift m' of r27 in FR27 satisfies
m' == r27 !== 0 (mod 3)), and M^{r27} is the min over exactly that
three-member family.

Truncation. For s >= 2 the argument y - s + alpha = y - (s - alpha)
is already retarded by s - alpha >= 2 - alpha > 1/32 = delta; keep
it (t(s) = s - alpha). For s = 1 the argument y - 1 + alpha is
ADVANCED (alpha - 1 > 0); since each M^{r27} is nondecreasing (min
of nondecreasing functions) and y - 1 + alpha > y - delta, we may
lower it: M^{r27}(y - 1 + alpha) >= M^{r27}(y - delta). The exact
classification "s = 1 is the only advanced-or-nearly-advanced
shift" is the pair of integer checks (with delta = 1/32; the exact
branch rule is alpha - s < -delta <=> 3^32 < 2^{32 s - 1}):

    s = 1:  alpha - 1 > -delta  <=>  3^32 > 2^{32*1 - 1} = 2^31
            (1853020188851841 > 2147483648: TRUE  -> truncate),
    s = 2:  alpha - 2 < -delta  <=>  3^32 < 2^{32*2 - 1} = 2^63
            (1853020188851841 < 9223372036854775808: TRUE -> keep),

and for s >= 2 the right side 2^{32 s - 1} only grows.

The RHS of Lemma F's inequality, bounded per-term as above, depends
on w only through m; taking the infimum over all such w on the LHS
gives the claim. If the class of m is empty the LHS is +infinity
and the inequality is trivial. The argument bounds: y - t(s) >=
y - (smax - alpha) > 54 - 54 + alpha = alpha > 0, and
y - t(s) <= y - delta since every t(s) >= delta. QED

Remark (what k = 4 buys over k = 3). At k = 3
([[theory/g2_divergence/b1/L148_kl_ladder_rung3/_proof|L148's proof]]
Lemma G3 -- comparison only, not a dependency) the table knew the
child's mod-9 residue exactly and charged min over the three mod-27
lifts -- six terms in six distinct min-groups. Here the child's
mod-27 residue is EXACT (Lemma D4(i)) and the min runs over the
three mod-81 lifts of that exact residue -- eighteen terms in
eighteen DISTINCT min-groups, one per fertile mod-27 class. The
min-over-lifts loss moves one more 3-adic level up; that is the
mechanism of the theta lift (0.5820 -> 0.6406). The residual loss
(the child's mod-81 class unknown) is the k = 5 rung's opening --
see the dormant door rung_five_and_the_fence on the claim index.

## 3. Lemma H4 (linear growth from a feasible certificate)

*Suppose a real lambda > 1 (here lambda = 2^{41/64}, irrational --
all comparisons against it below are certified via integer powers),
a rational delta > 0, positive rationals {c_m}_{m in F81} with
c_max := max_m c_m, and positive rationals w(s) satisfy:*

*(a) (weight soundness) w(s) <= lambda^{-t(s)} for every shift s
appearing in the term tables;*

*(b) (certificate inequalities) for every m in F81:*

    c_m <= sum over the eighteen terms (s, r27) of class m of
           cmin_{r27} * w(s),
    where cmin_{r27} := min{c_{m'} : m' in F81, m' == r27 (mod 27)};

*(c) (retardation floor) t(s) >= delta for every s in the tables
(true here: t(s) = delta or t(s) = s - alpha >= 2 - alpha > delta,
the latter certified by 3^32 < 2^63 above -- i.e.
alpha < 2 - delta = 63/32).*

*Then, with Delta := lambda^{-smax} / c_max, smax = 54:*

    H^m(y) >= Delta c_m lambda^y    for every m in F81 and
                                    every real y >= 0.

Proof (monotone y-induction, the same shape as
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
Lemma H; self-contained). Let S(Y) be the statement
"H^m(y) >= Delta c_m lambda^y for all m in F81 and all real y in
[0, Y]".

Base: S(smax). For y in [0, smax]: H^m(y) >= 1, while
Delta c_m lambda^y = (c_m / c_max) lambda^{y - smax} <= 1 (both
factors <= 1 since c_m <= c_max, y <= smax, lambda > 1). THE BASE
INTERVAL IS [0, smax] = [0, 54], NOT SHORTER: the induction step
consumes all eighteen certificate terms of a class, and Lemma G4's
hypothesis for that is y > smax = 54 (the deepest branch node,
shift 54, must fit in the box 2^y w -- Lemma F's s_i <= y). This
system's smax is recomputed from ITS OWN tables and
machine-asserted; the remark after Lemma H in
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
explains why a shorter base breaks the step, and the emphasis matters
most here -- this is the deepest base interval in the ladder, and
Delta = lambda^{-54}/c_max is where the constant collapses to ~1e-12.

Step: S(Y) implies S(Y + delta), for any Y >= smax. Take m in F81
and y in (Y, Y + delta]. Then y > smax, so Lemma G4 applies:

    H^m(y) >= sum_{(s, r27)} M^{r27}(y - t(s)).

Every argument y - t(s) lies in [0, Y]: upper, y - t(s) <=
y - delta <= Y by (c); lower, y - t(s) >= y - (smax - alpha) >
alpha > 0. So S(Y) bounds each lift class:

    M^{r27}(y - t(s)) =  min_{m' == r27 (27)} H^{m'}(y - t(s))
                      >= min_{m' == r27 (27)} Delta c_{m'}
                         lambda^{y - t(s)}
                      =  Delta cmin_{r27} lambda^{y - t(s)}
                      >= Delta cmin_{r27} w(s) lambda^y,

the last step by (a): lambda^{-t(s)} >= w(s) and lambda^y > 0.
Summing the eighteen terms and applying (b):

    H^m(y) >= Delta lambda^y sum cmin_{r27} w(s)
           >= Delta c_m lambda^y.

Every real y >= 0 lies in [0, smax + N delta] for some integer
N >= 0; induction on N proves S(Y) for all Y. (Values +infinity
satisfy every inequality; no nonemptiness of any class is used.)
QED

## 4. The certificate (exact data)

The concrete inputs (found by float search -- power iteration on
the 54-class system plus bisection on theta -- and verified in
exact integer/rational arithmetic; floats occur only inside the
search heuristics, never in any verified inequality):

    theta_4 = 41/64,   lambda = 2^{41/64},   delta = 1/32,
    J = 1,   smax = 54.

Class vector (min-normalized; exact rationals, PINNED -- these 54
values are inputs of the theorem and re-verified by the evidence on
every run):

    c_1  = 187708273/57871101   (~3.243558)
    c_2  = 241459182/57673273   (~4.186674)
    c_4  = 191043183/86163191   (~2.217225)
    c_5  = 85108955/39722124   (~2.142608)
    c_7  = 104060032/72881035   (~1.427807)
    c_8  = 131081981/46336585   (~2.828909)
    c_10 = 155110981/46435744   (~3.340336)
    c_11 = 168070751/48784502   (~3.445167)
    c_13 = 18402842/4853721   (~3.791492)
    c_14 = 197311163/88641050   (~2.225957)
    c_16 = 77644873/59695984   (~1.300672)
    c_17 = 1433977/352083   (~4.072838)
    c_19 = 216734199/85545566   (~2.533553)
    c_20 = 50787637/11475060   (~4.425915)
    c_22 = 285722923/79415928   (~3.597804)
    c_23 = 155863196/99608443   (~1.564759)
    c_25 = 102918643/98732195   (~1.042402)
    c_26 = 222651067/47881157   (~4.650077)
    c_28 = 302582161/87192517   (~3.470277)
    c_29 = 139143068/38342105   (~3.628989)
    c_31 = 204915598/99433071   (~2.060839)
    c_32 = 187329605/92382861   (~2.027753)
    c_34 = 22189625/19190073   (~1.156307)
    c_35 = 190712909/75474883   (~2.526839)
    c_37 = 238436873/63349723   (~3.763819)
    c_38 = 218443559/60008037   (~3.640238)
    c_40 = 102764568/33939035   (~3.027917)
    c_41 = 44001345/21149087   (~2.080532)
    c_43 = 5189233/3775789   (~1.374344)
    c_44 = 248294950/55354721   (~4.485524)
    c_46 = 182687075/74888142   (~2.439466)
    c_47 = 70958119/16384411   (~4.330831)
    c_49 = 298069045/90738122   (~3.284937)
    c_50 = 141265221/86926592   (~1.625109)
    c_52 = 69368965/69113857   (~1.003691)
    c_53 = 258272257/81882647   (~3.154176)
    c_55 = 67181995/23904787   (~2.810399)
    c_56 = 36915589/8330261   (~4.431504)
    c_58 = 189962705/98406658   (~1.930385)
    c_59 = 32864580/13612777   (~2.414245)
    c_61 = 91417250/68501671   (~1.334526)
    c_62 = 191994578/72320363   (~2.654779)
    c_64 = 194678609/61582297   (~3.161276)
    c_65 = 53764767/15876260   (~3.386488)
    c_67 = 162740425/64452437   (~2.524969)
    c_68 = 128650291/71365793   (~1.802688)
    c_70 = 117048870/75584581   (~1.548581)
    c_71 = 403527065/78874533   (~5.116063)   = c_max
    c_73 = 133004157/54723080   (~2.430495)
    c_74 = 429400025/88520494   (~4.850854)
    c_76 = 298998402/72193543   (~4.141622)
    c_77 = 147456484/94583751   (~1.559004)
    c_79 = 1/1 = 1   (~1.)   = c_min
    c_80 = 48874461/13053863   (~3.744061)

so the eighteen min-groups are cmin_{r27} = min over
{r27, r27 + 27, r27 + 54}:

    cmin_1  = min(c_1, c_28, c_55) = c_55
    cmin_2  = min(c_2, c_29, c_56) = c_29
    cmin_4  = min(c_4, c_31, c_58) = c_58
    cmin_5  = min(c_5, c_32, c_59) = c_32
    cmin_7  = min(c_7, c_34, c_61) = c_34
    cmin_8  = min(c_8, c_35, c_62) = c_35
    cmin_10 = min(c_10, c_37, c_64) = c_64
    cmin_11 = min(c_11, c_38, c_65) = c_65
    cmin_13 = min(c_13, c_40, c_67) = c_67
    cmin_14 = min(c_14, c_41, c_68) = c_68
    cmin_16 = min(c_16, c_43, c_70) = c_16
    cmin_17 = min(c_17, c_44, c_71) = c_17
    cmin_19 = min(c_19, c_46, c_73) = c_73
    cmin_20 = min(c_20, c_47, c_74) = c_47
    cmin_22 = min(c_22, c_49, c_76) = c_49
    cmin_23 = min(c_23, c_50, c_77) = c_77
    cmin_25 = min(c_25, c_52, c_79) = c_79  = 1
    cmin_26 = min(c_26, c_53, c_80) = c_53

Weights (PINNED -- exact rationals; each w(s) is a certified LOWER
bound on lambda^{-t(s)}, verified as a PURE INTEGER inequality:
for s >= 2 (untruncated, t = s - alpha), lambda^{-t(s)} =
3^{41/64} 2^{-41s/64}, so the check at root order Q = 64 is
w(s)^64 * 2^{41 s} <= 3^41; for s = 1 (truncated, t = delta =
1/32), lambda^{-1/32} = 2^{-41/2048}, so the check at Q = 2048 is
w(1)^2048 * 2^41 <= 1):

    w( 1) = 683216414182932924987/692763139139392503808
    w( 2) = 718847824475758395033/864322544959624314880
    w( 3) = 204403104207267769881/383154302363314946048
    w( 4) = 146175283997/427176650752
    w( 5) = 125232707035510878573/570556516406134833152
    w( 6) = 5661615643/40213199143
    w( 7) = 31311893143/346724802314
    w( 8) = 11733422980755403389/202557184279450746880
    w( 9) = 32018865786/861739913261
    w(10) = 18803055346/788943732281
    w(11) = 14652465662/958463677343
    w(12) = 6909000697/704575478662
    w(13) = 2775817091795207229/441316814591545573376
    w(14) = 4168420137/1033185862813
    w(15) = 1376191485/531781441778
    w(16) = 134444436/80992440469
    w(17) = 111308052722322687/104538334867698483200
    w(18) = 1406947983275835/2060033938876792832
    w(19) = 421745707/962707477842
    w(20) = 264897151/942688704005
    w(21) = 169028164/937772365627
    w(22) = 50643343393181847/438034247941357568000
    w(23) = 74027597/998220973632
    w(24) = 34581291/726978525059
    w(25) = 17043987/558597406225
    w(26) = 18706689/955810919201
    w(27) = 8288375/660224740502
    w(28) = 6508556/808266146813
    w(29) = 3691837/714758950428
    w(30) = 3190079/962866026705
    w(31) = 1647104/775055474535
    w(32) = 184686814781469/135486180265841131520
    w(33) = 34759323685845/39753719263206047744
    w(34) = 447547/797980795453
    w(35) = 220521874382271/612989175885388054528
    w(36) = 18038402451333/78171157688364302336
    w(37) = 131879/890987184724
    w(38) = 1463510104749/15414834946191130624
    w(39) = 7730105993071/126933408859769798656
    w(40) = 39239/1004513472820
    w(41) = 8205/327464150036
    w(42) = 11969000100981/744715491478727557120
    w(43) = 9681/939074565781
    w(44) = 3170/479387230167
    w(45) = 3487/822103481373
    w(46) = 233001975591/85640951673141592064
    w(47) = 578/331205134123
    w(48) = 877/783458787746
    w(49) = 64271117691/89511689984986316800
    w(50) = 379/822906428032
    w(51) = 172872433503/585173070402069463040
    w(52) = 153545080689/810292527993939034112
    w(53) = 22548578283/185512181462028255232
    w(54) = 9186457819/117828051080268742656

Lower bounds SUFFICE throughout: an under-estimated w(s) only
weakens inequality (b)'s right side, so certification is
one-sided-safe. (Tightness still matters in practice: a slack
weight eats the margins. Each pinned weight sits within 1e-9
relative of its irrational target; the second-route evidence
verifies this for the pinned weights themselves -- the primary
harness asserts tightness of its own derived weights.)

Certificate inequalities (b): for each m in F81 the sum
rhs_m = sum cmin_{r27} w(s) over the class's eighteen terms is an
exact rational, and c_m <= rhs_m holds with exact positive margin
rhs_m - c_m (floats shown for scale only):

    m=1: ~8.45e-03   m=2: ~1.09e-02   m=4: ~5.78e-03   m=5: ~5.58e-03
    m=7: ~3.72e-03   m=8: ~7.37e-03   m=10: ~8.70e-03   m=11: ~8.98e-03
    m=13: ~9.88e-03   m=14: ~5.80e-03   m=16: ~3.39e-03   m=17: ~1.06e-02
    m=19: ~6.60e-03   m=20: ~1.15e-02   m=22: ~9.37e-03   m=23: ~4.08e-03
    m=25: ~2.72e-03   m=26: ~1.21e-02   m=28: ~9.04e-03   m=29: ~9.45e-03
    m=31: ~5.37e-03   m=32: ~5.28e-03   m=34: ~3.01e-03   m=35: ~6.58e-03
    m=37: ~9.81e-03   m=38: ~9.48e-03   m=40: ~7.89e-03   m=41: ~5.42e-03
    m=43: ~3.58e-03   m=44: ~1.17e-02   m=46: ~6.36e-03   m=47: ~1.13e-02
    m=49: ~8.56e-03   m=50: ~4.23e-03   m=52: ~2.61e-03   m=53: ~8.22e-03
    m=55: ~7.32e-03   m=56: ~1.15e-02   m=58: ~5.03e-03   m=59: ~6.29e-03
    m=61: ~3.48e-03   m=62: ~6.92e-03   m=64: ~8.24e-03   m=65: ~8.82e-03
    m=67: ~6.58e-03   m=68: ~4.70e-03   m=70: ~4.03e-03   m=71: ~1.33e-02
    m=73: ~6.33e-03   m=74: ~1.26e-02   m=76: ~1.08e-02   m=77: ~4.06e-03
    m=79: ~2.61e-03   m=80: ~9.75e-03

-- all positive with real room; the certificate is not razor-thin
(the float frontier of this system at delta = 1/32 and J = 1 is
~0.642455; the certified 41/64 = 0.640625 sits ~1.8e-3 below it).

By Lemma H4:

    H^m(y) >= Delta c_m lambda^y,
    Delta = lambda^{-54} / c_max
          = 2^{-1107/32} * 78874533/403527065,

for all m in F81, all real y >= 0.                            (4.1)

## 5. Theorem

Let m in Z+ with 3 not dividing m, and let x >= m be real.

**Step A (a designated fertile NON-CYCLE child, u < (64/3) m at
shift <= 6).** Verbatim from
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
Step A -- the construction does not depend on this rung's modulus
81 (it uses L40's Lemma B(i), which also covers even m, L40's mod-9
window Lemma D for the two fertile children of the first triple,
and the at-most-one-cycle-child argument): among the odd children of the
first three branch nodes of R(m) (shifts <= k0 + 4 <= 6), at least
one -- call it u, at shift s <= 6 -- is fertile, odd, NON-CYCLE,
with

    u = (2^s m - 1)/3 <= (2^6 m - 1)/3 < (64/3) m,
    u in Pred(m),   u odd, 3 does not divide u,
    hence u mod 81 =: m_u in F81.

(The only property consumed beyond L52's Step A is the last line,
and it is immediate: u fertile odd means u !== 0 (mod 3), so its
mod-81 class is fertile.)

**Step B (trivial range m <= x < (64/3) m).** P_m(x) >= 1 (m
itself, m <= x), while

    c_4 (x/m)^{41/64} < c_4 (64/3)^{41/64} <= 1,

using c_4 <= (3/64)^{41/64}: by construction (Step F) c_4 is the
minimum of a certified lower bound on Delta (3/64)^{41/64} (with
Delta < 1) and a certified lower bound on (3/64)^{41/64} itself,
so c_4 <= (3/64)^{41/64} directly. So
P_m(x) >= 1 > c_4 (x/m)^{41/64}.

**Step C (main range x >= (64/3) m: seed at u).** Every n counted
by P*_u(x) satisfies n <= x and n in Pred(u) subset Pred(m), so

    P_m(x) >= P*_u(x) = G_u(y'),
    y' := log2(x/u) > log2( x / ((64/3) m) )
        = log2(x/m) - (6 - alpha) >= 0.

**Step D (apply the class bound (4.1)).** u is fertile odd
non-cycle with u mod 81 = m_u in F81, so

    G_u(y') >= H^{m_u}(y') >= Delta c_{m_u} lambda^{y'}
            >= Delta lambda^{y'}

(c_{m_u} >= 1: the class vector is min-normalized with minimum
c_79 = 1).

**Step E (undo the renormalizations).** lambda = 2^{41/64} and
y' > log2(x/m) - (6 - alpha) give

    lambda^{y'} > 2^{(41/64) log2(x/m)} * 2^{-(41/64)(6 - alpha)}
                = (x/m)^{41/64} * (3/64)^{41/64},

since 2^{-(41/64)(6 - alpha)} = 2^{-246/64} * 2^{(41/64) alpha}
= 2^{-246/64} 3^{41/64} = (3/64)^{41/64}. Chaining C-E:

    P_m(x) >= Delta (3/64)^{41/64} (x/m)^{41/64}.

**Step F (the certified final constant).** The exact value

    Delta (3/64)^{41/64}
        = lambda^{-54}/c_max * 2^{-6 * 41/64} 3^{41/64}
        = 2^{-(41/64)(54 + 6)} 3^{41/64} / c_max
        = 2^{-615/16} 3^{41/64} * 78874533/403527065

is irrational; the certified RATIONAL lower bound is

    c_4 = 236623599 / 222935164968095780060   (~1.0614e-12),

by the same integer-power scheme: the rational lb := c_4 c_max
satisfies lb^64 * 2^2460 <= 3^41 (the exact form of
lb <= 2^{-615/16} 3^{41/64}, A = -615/16, B = 41/64, Q = 64 -- an
inequality between explicit integers), and c_4 = min(lb / c_max,
lb') where lb' is the analogous certified lower bound on
(3/64)^{41/64} (the min is realized by lb / c_max here since
Delta < 1; Step B's requirement c_4 <= (3/64)^{41/64} has its own
integer form c_4^64 * 2^246 <= 3^41, which holds). So

    P_m(x) >= c_4 (x/m)^{41/64}   for x >= (64/3) m,

and Step B covers m <= x < (64/3) m. Steps B + C-F cover all real
x >= m. QED

## Remarks

**1. Where the inverse-step size information enters.** Three
places, all upper-sided and all re-proved inline: the exact
identity 3 u_i + 1 = z_i (so u_i < z_i / 3, the box-fit inside
Lemma F's injection); the truncation window
31/32 < alpha < 63/32 (the integer pair 3^32 > 2^31,
3^32 < 2^63 -- the left inequality is what makes s = 1 advanced,
the right is Lemma H4's retardation floor); and the seed constant
2^{-(41/64)(6 - alpha)} = (3/64)^{41/64} in Step E. No lower-sided
size bound and no realizability statement is consumed anywhere.

**2. The recursion control's coverage (stated limitation).** The
empirical control of Lemma F's inequality on these tables -- exact
box-closure counts by backward search, real quarter-integer
heights y -- crosses activation thresholds only for shifts
s <= 21 of smax = 54; deeper thresholds need closure counts in
boxes ~2^{22..54} w, infeasible (the count grows with the box;
theta_4 is a certified lower exponent for that growth, not its rate).
Unlike at k = 3, where y = 20 > smax = 18 exercised the full
six-term sum, the k = 4 full-sum case y > 54 has never been
empirically exercised. The deep-shift rows are covered instead by
(a) the window check on the real C-map -- for every fertile odd
w <= 1000, the twenty-seven branch nodes (shifts <= 54) hit O81 once
each, their children's mod-27 residues match the class table of
w mod 81 row by row, and the lift images are exact -- and (b) Lemma
F's shift-uniformity (its proof never cases on s). This is a
limitation of the CONTROL,
not of the proof; the claim index records it as an honesty item,
and the open door deep_shift_control holds the design problem.

**3. What a verifier should attack.** (1) Lemma D4(ii) -- the
27-cycle computation (27 doublings mod 81) and the
orbit-cardinality argument. (2) D4(iv) -- the lift-image bijection,
and whether min-over-THREE-lifts really exhausts the family (the
evidence's lift-image exactness check is the empirical control).
(3) The base-interval bookkeeping in Lemma H4 ([0, 54] -- the
deepest base in the ladder). (4) Hypothesis (a)'s integer checks at
Q = 64 and Q = 2048 and the one-sidedness claim ("lower bounds
suffice"). (5) The truncation-rule integer pair at delta = 1/32
(3^32 vs 2^31 / 2^63) and the retardation floor (c). (6) The
exact-form assembly in Step F (2-3 exponent arithmetic at
A = -615/16). (7) The recursion control's coverage gap (Remark 2):
a verifier wanting more should attack Lemma F's proof at large s
directly, or design a cheaper deep-shift control. (8) The
semantics of the empirical controls (box-closure vs sweep; the
fractional-y floor arithmetic floor(mult * 2^{a/4}) =
iroot4(mult^4 2^a)).
