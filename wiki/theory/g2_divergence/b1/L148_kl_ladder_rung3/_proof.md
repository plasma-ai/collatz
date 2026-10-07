---
name: theory/g2_divergence/b1/L148_kl_ladder_rung3/_proof
desc: |
  Proof of L148 (ladder rung 3, theta_3 = 149/256): the mod-27
  window (Lemma D3, proved here -- a branch node's mod-27 residue
  determines its child's residue mod 9 exactly), the ray-block
  recursion (Lemma F, consumed verbatim from L52), the truncated
  18-class system with min over mod-27 lifts (Lemma G3), linear
  growth by monotone y-induction (Lemma H3), the exact-rational
  Perron certificate at lambda = 2^(149/256), and the six-step
  assembly. Every load-bearing inequality is an integer
  comparison.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:22:45Z
---

# theory/g2_divergence/b1/L148_kl_ladder_rung3/_proof

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|..]]

***

Work with the charter map C on Z+: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+,

    Pred(m) = { n in Z+ : C^k(n) = m for some k >= 0 },
    P_m(x)  = #( Pred(m) cap [1, x] ).

An odd integer w is *fertile* if 3 does not divide w; a *branch node*
is an integer z == 4 (mod 6). Write alpha := log2 3 (irrational; used
only as an exponent of 2, never approximated). All cutoffs x and
renormalized heights y are REAL numbers.

**Counting objects.** As in
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
(Section 0 there; definitions restated so this page stands alone):
the box-closure count and its renormalization are

    P*_w(X) := #{ n in Z+ : there exist n = a_0, a_1, ..., a_r = w
                  with a_{j+1} = C(a_j) and a_j <= X for all j },
    G_w(y)  := P*_w(2^y w)    for real y >= 0,

with P*_w(X) := 0 for X < w. Then P_m(x) >= P*_m(x) for all real x
(the box condition only restricts membership), G_w is nondecreasing
in y, and G_w(y) >= 1 for all y >= 0 (the trivial path n = w). A
C-cycle is a periodic C-orbit in Z+ ({1, 2, 4} is the known one;
nothing is assumed about others); "non-cycle" means on no C-cycle.

**Consumed substrate.** Three lemmas are imported, none of them
theorems of their pages (the rungs share substrate, not
conclusions):

- *Lemma A (inverse step)* and *Lemma B(i) (rays)* of
  [[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|L40's proof]]:
  the C-preimages of z are {2z} plus the odd preimage (z - 1)/3
  exactly when z == 4 (mod 6); and for q with 3 nmid q the branch
  nodes on the ray R(q) = {2^k q} sit at exponents k0, k0 + 2,
  k0 + 4, ... with k0 = k0(q) <= 2 read off q mod 6 (for ODD q:
  k0 = 2 if q == 1 (mod 3), k0 = 1 if q == 2 (mod 3)).
- *Lemma F (ray-block recursion, box semantics)* of
  [[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]],
  consumed VERBATIM -- its statement and proof mention no class
  system, so it is depth-agnostic. Restated: *let w be fertile odd
  and NON-CYCLE, let y >= 0 be real, and let I be any finite set of
  branch-node indices of R(w) with s_i <= y for every i in I; write
  z_i = 2^{s_i} w and u_i = (z_i - 1)/3. Then*

      G_w(y) >= sum over i in I with 3 nmid u_i of
                G_{u_i}(y - s_i + alpha),

  *every argument satisfies y - s_i + alpha >= alpha > 0, and every
  such u_i is fertile odd and non-cycle.* (The proof injects each
  child's box-closure set into G_w(y)'s via the forced descent
  u_i -> z_i -> halvings -> w, with X_i = 2^{y-s_i}(z_i - 1)
  = 2^{y-s_i+alpha} u_i exactly; disjointness across children is
  where non-cycle is consumed; s_i <= y is where box semantics is
  consumed.)

The mod-9 window lemma of L40 (Lemma D there) is NOT imported: this
page's Lemma D3 proves the mod-27 refinement from scratch, and the
k = 2 statement is a corollary of it.

## 1. Lemma D3 (the mod-27 window)

*Let z be a branch node (z == 4 mod 6) and u = (z - 1)/3 its odd
child.*

*(i) z == 1 (mod 3), so z mod 27 lies in
O := {1, 4, 7, 10, 13, 16, 19, 22, 25} (the nine residues == 1 mod
3), and u mod 9 = ((z mod 27) - 1)/3 EXACTLY: the map
O -> {0, 1, ..., 8}, z27 -> (z27 - 1)/3, is a bijection.*

*(ii) ord_27(4) = 9, with 4^1, ..., 4^9 == 4, 16, 10, 13, 25, 19,
22, 7, 1 (mod 27); the multiplicative action of 4 permutes O in one
9-cycle.*

*(iii) For fertile odd w, any nine consecutive branch nodes
z_i = 2^{s_i} w of R(w) realize each residue of O (mod 27) once
each; their children u_i realize each residue 0, 1, ..., 8 (mod 9)
once each; exactly six children are fertile (3 nmid u_i), namely
those with z_i mod 9 in {4, 7}, equivalently z_i mod 27 in
{4, 7, 13, 16, 22, 25}, and they realize each residue of
F9 := {1, 2, 4, 5, 7, 8} (mod 9) once each.*

*(iv) u's residue mod 27 is determined by z mod 81, not by z mod 27:
the three mod-81 lifts z27, z27 + 27, z27 + 54 of z mod 27 give
u == r9, r9 + 9, r9 + 18 (mod 27) respectively, where
r9 = (z27 - 1)/3 -- exactly the three mod-27 lifts of u's mod-9
residue, one each.*

Proof. (i) z == 4 (mod 6) gives z == 1 (mod 3), and 3 nmid z, so
z mod 27 is an invertible residue == 1 (mod 3): that set is O. Write
z = 27t + z27: then u = (z - 1)/3 = 9t + (z27 - 1)/3, so
u mod 9 = (z27 - 1)/3. The map z27 -> (z27 - 1)/3 sends
1, 4, 7, 10, 13, 16, 19, 22, 25 to 0, 1, 2, 3, 4, 5, 6, 7, 8 in
order -- a bijection O -> {0, ..., 8}.

(ii) Direct computation mod 27: 4, 16, 64 == 10, 40 == 13,
52 == 25, 100 == 19, 76 == 22, 88 == 7, 28 == 1. So ord_27(4) = 9.
The residues == 1 (mod 3) in (Z/27)* form the kernel of the
surjection (Z/27)* -> (Z/3)*, a subgroup of order 18/2 = 9
containing 4; since <4> has order 9, <4> IS that subgroup, i.e.
<4> = O as sets, and multiplication by 4 acts on O as a single
9-cycle (the powers above are pairwise distinct).

(iii) By Lemma B(i) consecutive branch nodes satisfy
z_{i+1} = 4 z_i, so nine consecutive branch nodes form a coset
segment z_i, 4 z_i, ..., 4^8 z_i; by (ii) they realize the coset
z_i <4> = O once each (z_i in O by (i)). Applying the bijection of
(i), the children realize u mod 9 = 0, ..., 8 once each. u is
fertile iff 3 nmid u iff u mod 9 in F9 (six residues); under the
bijection these pull back to z27 in {4, 7, 13, 16, 22, 25}, and
reducing mod 9: z mod 9 in {4, 7} (4, 13, 22 == 4 and 7, 16,
25 == 7 mod 9).

(iv) Write z = 81t + z81 with z81 mod 27 = z27, so z81 in
{z27, z27 + 27, z27 + 54}. Then u = (z - 1)/3 = 27t + (z81 - 1)/3
and u mod 27 = (z81 - 1)/3 = r9, r9 + 9, r9 + 18 for the three
lifts respectively. These are exactly the mod-27 residues reducing
to r9 mod 9, one per lift. QED

Remark. (i) is the exactness gain over the k = 2 system: there, the
child of a class-tracked root was known only mod 3 (z mod 9 gives
u mod 3); here z mod 27 gives u mod 9 on the nose. (iv) is the
closure obstruction one level up -- the child's mod-27 CLASS needs
z mod 81 -- and min-over-lifts below charges it at the worst of the
three lifts. Tracking it exactly is the k = 4 rung (L149).

## 2. Lemma G3 (the truncated 18-class system)

Fix J = 1 window block: indices i = 0, ..., 8, nine branch nodes,
six fertile terms per class (Lemma D3(iii)). Let F27 be the 18
invertible residues mod 27 (m with 3 nmid m) and define, for m in
F27,

    H^m(y) := inf{ G_w(y) : w fertile odd non-cycle,
                   w == m (mod 27) }    for real y >= 0,

with inf over the empty set := +infinity. Each H^m is nondecreasing
with values in [1, +infinity].

**Term tables.** For w == m (mod 27), the branch shifts are
s_i = k0 + 2i with k0 = 2 if m == 1 (mod 3), k0 = 1 if m == 2
(mod 3) (Lemma B(i)), and z_i mod 27 = 2^{s_i} m mod 27 depends
only on m (the powers of 2 mod 27 for s = 1..18 are 2, 4, 8, 16, 5,
10, 20, 13, 26, 25, 23, 19, 11, 22, 17, 7, 14, 1; ord_27(2) = 18).
By Lemma D3(i) each fertile term carries the EXACT child residue
r9 = ((z_i mod 27) - 1)/3 mod 9. Dropping the sterile terms
(r9 == 0 mod 3) leaves six pairs (s, r9) per class:

    m=1  (k0=2): (2,1), (4,5), (8,4), (10,8), (14,7), (16,2)
    m=2  (k0=1): (1,1), (3,5), (7,4), (9,8), (13,7), (15,2)
    m=4  (k0=2): (2,5), (6,4), (8,8), (12,7), (14,2), (18,1)
    m=5  (k0=1): (3,4), (5,8), (9,7), (11,2), (15,1), (17,5)
    m=7  (k0=2): (4,1), (6,5), (10,4), (12,8), (16,7), (18,2)
    m=8  (k0=1): (1,5), (5,4), (7,8), (11,7), (13,2), (17,1)
    m=10 (k0=2): (2,4), (4,8), (8,7), (10,2), (14,1), (16,5)
    m=11 (k0=1): (1,7), (3,2), (7,1), (9,5), (13,4), (15,8)
    m=13 (k0=2): (2,8), (6,7), (8,2), (12,1), (14,5), (18,4)
    m=14 (k0=1): (3,1), (5,5), (9,4), (11,8), (15,7), (17,2)
    m=16 (k0=2): (4,4), (6,8), (10,7), (12,2), (16,1), (18,5)
    m=17 (k0=1): (1,2), (5,1), (7,5), (11,4), (13,8), (17,7)
    m=19 (k0=2): (2,7), (4,2), (8,1), (10,5), (14,4), (16,8)
    m=20 (k0=1): (1,4), (3,8), (7,7), (9,2), (13,1), (15,5)
    m=22 (k0=2): (2,2), (6,1), (8,5), (12,4), (14,8), (18,7)
    m=23 (k0=1): (3,7), (5,2), (9,1), (11,5), (15,4), (17,8)
    m=25 (k0=2): (4,7), (6,2), (10,1), (12,5), (16,4), (18,8)
    m=26 (k0=1): (1,8), (5,7), (7,2), (11,1), (13,5), (17,4)

(Each row realizes each fertile r9 once -- Lemma D3(iii). The
evidence re-derives all 18 rows programmatically. The maximal shift
over all classes is smax := 18, attained fertile, e.g. (18, 1) in
class m = 4.)

*Lemma G3. For every m in F27 and every real y > smax = 18:*

    H^m(y) >= sum over the six terms (s, r9) of class m of
              M^{r9}(y - t(s)),

*where M^{r9}(t) := min{ H^{m'}(t) : m' in {r9, r9 + 9, r9 + 18} }
(min over the three mod-27 lifts of the child's exact mod-9
residue), and the retardations are t(s) := s - alpha for s >= 2 and
t(1) := delta := 1/32 (truncated advanced term). Every argument
satisfies 0 < y - t(s) <= y - delta.*

Proof. Fix w fertile odd non-cycle with w == m (mod 27), and apply
Lemma F with I = {0, ..., 8} (valid: every s_i <= smax = 18 < y).
For each fertile term, u_i is fertile odd non-cycle (Lemma F) with
u_i mod 9 = r9 exactly (Lemma D3(i)), so u_i mod 27 is one of the
three lifts r9, r9 + 9, r9 + 18, all in F27 (they reduce to
r9 !== 0 mod 3), and

    G_{u_i}(y - s_i + alpha) >= H^{u_i mod 27}(y - s_i + alpha)
                             >= M^{r9}(y - s_i + alpha),

the first inequality because u_i is a member of the defining family
of H^{u_i mod 27}, the second by the min.

Truncation. For s >= 2 the argument y - s + alpha is retarded by
s - alpha >= 2 - alpha > 1/32 = delta; keep t(s) = s - alpha. For
s = 1 the argument y - 1 + alpha is ADVANCED (alpha - 1 > 0); since
each M^{r9} is nondecreasing and y - 1 + alpha > y - delta, lower
it: M^{r9}(y - 1 + alpha) >= M^{r9}(y - delta). The exact
classification "s = 1 is the only advanced-or-nearly-advanced
shift" at delta = 1/32 is the integer pair

    s = 1:  alpha - 1 > -delta  <=>  3^32 > 2^{32 - 1} = 2^31
            (1853020188851841 > 2147483648: TRUE -> truncate),
    s = 2:  alpha - 2 < -delta  <=>  3^32 < 2^{64 - 1} = 2^63
            (TRUE -> keep),

and for s >= 2 the right side 2^{32s - 1} only grows. (General
branch rule at delta = num/den: truncate s iff
3^den >= 2^{den*s - num}.)

The right side of Lemma F's inequality, bounded per-term as above,
depends on w only through m; the infimum over such w on the left
gives the claim (empty classes give +infinity, trivial). Argument
bounds: y - t(s) >= y - (smax - alpha) > alpha > 0 and
y - t(s) <= y - delta since every t(s) >= delta. QED

Remark (what moved relative to L52's Lemma G). Three things and
only three: the class modulus (9 -> 27, six classes -> eighteen),
the child information (mod-3 class gamma -> exact mod-9 residue r9,
by D3(i)), and the lift level of the min (three mod-9 lifts of
gamma -> three mod-27 lifts of r9, by D3(iv)). The window is a
single block of nine (J = 1) rather than two blocks of three; delta
tightened 1/16 -> 1/32. The recursion (Lemma F) and the induction
(Lemma H3) are unchanged in form.

## 3. Lemma H3 (linear growth from a feasible certificate)

*Suppose a real lambda > 1 (here lambda = 2^{149/256}, irrational --
all comparisons against it are certified via integer powers), a
rational delta > 0, positive rationals {c_m}_{m in F27} with
c_max := max_m c_m, and positive rationals w(s) satisfy:*

*(a) (weight soundness) w(s) <= lambda^{-t(s)} for every shift s in
the term tables;*

*(b) (certificate inequalities) for every m in F27:
c_m <= sum over the six terms (s, r9) of class m of
cmin_{r9} w(s), where cmin_{r9} := min(c_{r9}, c_{r9+9},
c_{r9+18});*

*(c) (retardation floor) t(s) >= delta for every s in the tables
(true here: t(1) = delta, t(s) = s - alpha >= 2 - alpha > delta for
s >= 2).*

*Then, with Delta := lambda^{-smax} / c_max:*

    H^m(y) >= Delta c_m lambda^y    for every m in F27 and every
                                    real y >= 0.

Proof (monotone y-induction, identical in form to L52's Lemma H;
self-contained). Let S(Y) be "H^m(y) >= Delta c_m lambda^y for all
m in F27, all real y in [0, Y]".

Base: S(smax). For y in [0, smax]: H^m(y) >= 1, while
Delta c_m lambda^y = (c_m / c_max) lambda^{y - smax} <= 1 (both
factors <= 1: c_m <= c_max, y <= smax, lambda > 1).

Step: S(Y) implies S(Y + delta) for any Y >= smax. Take m in F27
and y in (Y, Y + delta]. Then y > smax = 18, so Lemma G3 applies:

    H^m(y) >= sum_{(s, r9)} M^{r9}(y - t(s)).

Every argument y - t(s) lies in [0, Y]: upper, y - t(s) <= y - delta
<= Y by (c); lower, y - t(s) >= y - (smax - alpha) > alpha > 0. So
S(Y) bounds each lift class:

    M^{r9}(y - t(s)) =  min over the three lifts m' of
                        H^{m'}(y - t(s))
                     >= Delta cmin_{r9} lambda^{y - t(s)}
                     >= Delta cmin_{r9} w(s) lambda^y,

the last step by (a). Summing the six terms and applying (b) gives
H^m(y) >= Delta c_m lambda^y. Every real y >= 0 lies in
[0, smax + N delta] for some integer N >= 0; induct on N. QED

Remark (the base covers the maximal SHIFT). As at every rung: the
induction step consumes all six certificate terms, which needs the
deepest branch node -- shift 18 -- inside the box (Lemma F's
s_i <= y via Lemma G3's y > smax). A base shorter than [0, smax]
(e.g. [0, smax - alpha], the maximal retardation) breaks the step;
the k = 2 rung repaired exactly this defect before it was recorded
(see the honesty prose of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]), and
this page inherits the corrected discipline: base [0, 18], and the
recursion at height y uses only shifts s_i <= y.

## 4. The certificate (exact data)

Every inequality below is verified in exact integer/rational
arithmetic by `evidence/main.py`, which re-derives the term tables
from the map and constructs its OWN certified weights:

    theta_3 = 149/256,   lambda = 2^{149/256},   delta = 1/32,
    J = 1,   smax = 18.

Class vector (min-normalized; exact rationals):

    c_1  = 186772303/69688523    (~2.680101)
    c_2  = 318639941/94039636    (~3.388358)
    c_4  = 84341457/47720017     (~1.767423)
    c_5  = 51309577/30352547     (~1.690454)
    c_7  = 115216036/96333967    (~1.196006)
    c_8  = 78808249/35353471     (~2.229152)
    c_10 = 252925309/99949386    (~2.530534)
    c_11 = 288216156/93692533    (~3.076191)
    c_13 = 220816134/94862875    (~2.327740)
    c_14 = 129571727/72371554    (~1.790368)
    c_16 = 92488383/81901670     (~1.129261)
    c_17 = 336019966/87743291    (~3.829580)   = c_max
    c_19 = 211447388/94359275    (~2.240876)
    c_20 = 270275159/81995395    (~3.296224)
    c_22 = 169312403/54090973    (~3.130142)
    c_23 = 104226034/69625343    (~1.496955)
    c_25 = 1                                    = c_min
    c_26 = 240076450/83821133    (~2.864152)

so the six lift-group minima are cmin_1 = c_19, cmin_2 = c_11,
cmin_4 = c_4, cmin_5 = c_23, cmin_7 = c_25 = 1, cmin_8 = c_8.

**Weights and hypothesis (a) as integer inequalities.** For each
shift s a rational w(s) <= lambda^{-t(s)} is certified purely in
integers. For s >= 2 (untruncated, t = s - alpha):
lambda^{-t(s)} = 3^{149/256} 2^{-149s/256}, Q = 256, and the check
is w(s)^256 2^{149s} <= 3^149. For s = 1 (truncated,
t = delta = 1/32): lambda^{-delta} = 2^{-149/8192}, Q = 8192, and
the check is w(1)^8192 2^149 <= 1. Lower bounds SUFFICE throughout
(an under-estimated w(s) only weakens (b)'s right side), so
certification is one-sided-safe and no canonical weight table is
pinned -- with one quantitative caveat at this rung: the s = 1
weight must be TIGHT. The crude closed-form bound
2^{-x} >= 1 - x at x = 149/8192 loses ~5.7e-3, MORE than every
k0 = 1 margin below; a near-maximal denominator-2^48 integer-root
weight (loss ~1e-14) restores them. Feasibility of the certificate
is a property of sufficiently tight sound weights, not of any
weight whatsoever.

**Certificate inequalities (b).** For each m in F27,
rhs_m = sum cmin_{r9} w(s) over the class's six terms satisfies
c_m <= rhs_m with margins rhs_m - c_m (floats for scale only; exact
values in the evidence):

    m=1:  ~3.80e-3   m=2:  ~4.81e-3   m=4:  ~2.51e-3
    m=5:  ~2.40e-3   m=7:  ~1.70e-3   m=8:  ~3.16e-3
    m=10: ~3.59e-3   m=11: ~4.36e-3   m=13: ~3.30e-3
    m=14: ~2.54e-3   m=16: ~1.60e-3   m=17: ~5.43e-3
    m=19: ~3.18e-3   m=20: ~4.67e-3   m=22: ~4.44e-3
    m=23: ~2.12e-3   m=25: ~1.42e-3   m=26: ~4.06e-3

-- all positive (minimum at m = 25, maximum at m = 17). The
certificate is not razor-thin, but it is tighter than the k = 2
rung's (min margin 1.4e-3 vs 1.1e-2 there), consistent with the
frontier's proximity: 149/256 = 0.58203125 sits ~8e-4 below the
J = 1 truncated-window frontier ~0.582833 (the evidence certifies
that 933/1600 = 0.583125 is already infeasible for this vector, and
150/256 fails in every class).

By Lemma H3:

    H^m(y) >= Delta c_m lambda^y,
    Delta = lambda^{-18} / c_max = 2^{-1341/128} * 87743291/336019966,

for all m in F27 and all real y >= 0.                          (4.1)

## 5. Theorem

*For every m in Z+ with 3 not dividing m and every real x >= m:*

    P_m(x) >= c_3 (x/m)^{149/256},
    c_3 = 1441224530791897/46687012164942079588    (~3.0870e-5).

**Step A (a designated fertile NON-CYCLE child, u < (64/3) m at
shift <= 6).** Identical to L52's Step A, which depends only on
Lemmas A, B(i), the mod-9 window (here a corollary of Lemma D3(i)-(ii):
z mod 9 runs through 1, 4, 7 under multiplication by 4) and the
at-most-one-cycle-child argument, none of it class-system specific;
restated in brief. Among the three smallest
branch nodes z_i = 2^{k0+2i} m (i = 0, 1, 2, exponents <= 6) of
R(m), exactly two odd children are fertile, and at most one odd
child of the whole ray lies on a C-cycle (if a child u is on a
cycle, the forced descent u -> z -> ... -> m puts m on the same
cycle; two distinct cycle-children would make the cycle through m
revisit m before closing -- contradiction; the residual case m = 1
is checked directly: the children of R(1) are 1, 5, 21, 85, ...,
and only 1 is on {1, 2, 4}). Hence at least one child of the first
triple -- call it u, at shift s <= 6 -- is fertile, odd, NON-CYCLE,
with

    u = (2^s m - 1)/3 <= (2^6 m - 1)/3 < (64/3) m,
    u in Pred(m),    u mod 27 in F27

(the last since 3 nmid u). Worked trivial-cycle instances: m = 1 ->
u = 5 at s = 4; m = 2 -> u = 5 at s = 3; m = 4 -> u = 5 at s = 2.

**Step B (trivial range m <= x < (64/3) m).** P_m(x) >= 1 (m
itself), while c_3 (x/m)^{149/256} < c_3 (64/3)^{149/256} <= 1,
using c_3 <= (3/64)^{149/256} -- the pure integer inequality
c_3^256 2^894 <= 3^149 ((3/64)^{149/256} = 2^{-894/256} 3^{149/256};
it also follows from Step F's tighter certification since
Delta < 1). So P_m(x) >= 1 > c_3 (x/m)^{149/256}.

**Step C (main range x >= (64/3) m: seed at u).** Every n counted
by P*_u(x) satisfies n <= x and n in Pred(u), a subset of Pred(m),
so

    P_m(x) >= P*_u(x) = G_u(y'),
    y' := log2(x/u) > log2(x/m) - (6 - alpha) >= 0.

**Step D (apply the class bound (4.1)).** u is fertile odd
non-cycle with u mod 27 =: m_u in F27, so

    G_u(y') >= H^{m_u}(y') >= Delta c_{m_u} lambda^{y'}
            >= Delta lambda^{y'}

(c_{m_u} >= 1: the vector is min-normalized, minimum c_25 = 1).

**Step E (undo the renormalizations).** lambda = 2^{149/256} and
y' > log2(x/m) - (6 - alpha) give

    lambda^{y'} > (x/m)^{149/256} * 2^{-(149/256)(6 - alpha)}
                = (x/m)^{149/256} * (3/64)^{149/256},

since 2^{-(149/256)(6 - alpha)} = 2^{-894/256} 3^{149/256}
= (3/64)^{149/256}. Chaining C-E:

    P_m(x) >= Delta (3/64)^{149/256} (x/m)^{149/256}.

**Step F (the certified final constant).** The exact value

    Delta (3/64)^{149/256} = lambda^{-18} / c_max * 2^{-894/256}
                             3^{149/256}
                           = 2^{-(149/256)(18 + 6)} 3^{149/256}
                             / c_max
                           = (87743291/336019966) 2^{-447/32}
                             3^{149/256}

is irrational; the RATIONAL lower bound c_3 above is certified by
the integer-power scheme (c_3 c_max)^Q <= 2^{QA} 3^{QB} with
A = -447/32, B = 149/256, Q = 256 -- i.e. the pure integer
inequality (c_3 c_max)^256 2^3576 <= 3^149 (tight to a relative
slack of ~5e-15). So

    P_m(x) >= c_3 (x/m)^{149/256}    for x >= (64/3) m,

and Step B covers m <= x < (64/3) m (c_3 < (3/64)^{149/256} since
Delta < 1: lambda > 1 and c_max > 1). Steps B and C-F cover all
real x >= m. QED

## Remarks

1. **Map discipline.** Everything above is native to the charter
   map C: box-closure counts on C-paths, C-rays, C-cycles. No
   shortcut-map or Syracuse statement is consumed. No size law is
   consumed either: the two algebraic facts sometimes packaged as
   the inverse step's "upper face" -- 3 u_i < z_i (so
   X_i = 2^{y-s_i}(z_i - 1) < 2^y w in Lemma F) and the truncation
   window pair 3^32 > 2^31, 3^32 < 2^63 -- are proved inline where
   used. No lower face of L105's size law appears in this argument,
   including the historical real-W Cap-2 face (refuted; filed under
   L105 in repaired integer-W form).
2. **Relation to the ladder.** Same quantifiers as L40 (9/40) and
   L52 (27/64); exponent lifted to 149/256 = 0.58203125, constant
   reduced to ~3.09e-5. The k = 4 rung (L149, theta_4 = 41/64)
   iterates the same structure with classes mod 81 and
   min-over-lifts at mod 243; its proof does not consume this
   theorem, and rung-to-rung comparisons are informational only.
3. **Where the certified exponent sits.** The headroom decomposes
   (floats, exploratory): certified 0.58203125; +8.0e-4
   rationalization to the J = 1, delta = 1/32 truncated frontier
   ~0.582833; +4.1e-4 window tail (J saturation: at k = 3 deeper
   window blocks are nearly exhausted, unlike at k = 2); +1.2e-3
   delta lag; +2.68e-2 advanced-term truncation, to the untruncated
   k = 3 supremum ~0.611262. The printed gamma_3 entry is
   0.6112620 in [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Krasikov-Lagarias Table 2]]
   (held arXiv:math/0205002v1, printed/file page 16). This is a
   consistency comparison with claims-checked numerical data, not
   a proof dependency or a certified supremum identity; the analogous
   k = 2 comparison also leaves the identity question separate.
   Source feasibility and optimality are not verified by this
   reading. The min-over-lifts penalty is ~zero at spectrum level;
   the entire effectivity price is the truncation.
   See the doors for the identity conjecture and the k >= 5 fence.
4. **Sign honesty.** The 3n - 1 analog (branch nodes z == 2 mod 6,
   children (z + 1)/3, r9 = ((z mod 27) + 1)/3 mod 9, k0 swapped
   across m mod 3) has term tables that are EXACTLY the negation
   relabeling m -> 27 - m, r9 -> 9 - r9 (mod 9) of this page's, so
   the relabeled class vector satisfies the mirror certificate with
   identical margins -- the evidence checks this bit-identically.
   No convergence information enters or leaves.
5. **Real-y semantics.** Lemma H3's induction runs over REAL y;
   machine controls sample. Integer-y grids are provably too coarse
   here: crossing a shift threshold (y passing s = 17, 18) changes
   the usable term set, and only fractional y exercises the
   just-below/just-above pairs. The evidence therefore runs its
   recursion control on a quarter-integer grid (boxes floored
   exactly via fourth roots: floor(M 2^{a/4}) = floor((M^4 2^a)^{1/4})),
   including heights that straddle the deep thresholds -- real-y
   coverage in the PROOF is by monotonicity, as at k = 2, but the
   CONTROL must not silently restrict to integers.
