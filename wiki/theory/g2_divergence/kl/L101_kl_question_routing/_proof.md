---
name: theory/g2_divergence/kl/L101_kl_question_routing/_proof
title: 'Proof of L101 (Q(KL): the exceptional-set answer and the routing reduction)'
desc: |
  Proof of L101: part (a) as a conjunction of L99's compliance and
  floors with L49's bad-set density; the iff-reduction of the
  literal basin form to R(K); Lemma F with the necessity
  counterexample at cycle points and the K = infinity alpha-rigidity
  contrast; the Ray-Pattern Lemma by the mod-9 doubling cycle and
  Lemma-A steering; the theta = 1 unreachability and K = 1 freedom
  corollaries; the R(infinity) hardness remark.
tags: []
sources: []
created: 2026-07-23T21:16:39Z
updated: 2026-10-07T20:03:08Z
---

# Proof of L101 (Q(KL): the exceptional-set answer and the routing reduction)

***

Conventions: class A (Ax1-Ax3) as on
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]; the backward
package BX(eps, K) with maps E (even preimage) and O (odd preimage),
3-adic labels lambda_k, Lemma A (odd-step label transport), Lemma B
(solvability mod 3), Lemma G (eps is pure gauge), and the difference
system (D1)-(D3) with C1-windows as on L96; the engine floor (ancestry
count >= c (x/s~)^(1/4) at non-periodic unit-label roots, K >= 2) as on
L97; the two-track witness S_W, its order isomorphisms, and its
transported labels as on L49 and
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]; the uniform counting
floors KL-Count as on
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]]. Throughout,
Anc(u) is the full backward orbit set of u and s is the size function of
the member; all counting is s-counting. The package facts used below,
stated for reference (all from L96): BX1 -- every point has exactly one
even preimage E(v), and labels double along E-steps
(lambda_K(E(v)) = 2 lambda_K(v), "BX2-even"); BX3 -- v has an odd
preimage iff lambda_1(v) = 2 eps ("enabled"); BX2-odd -- at an odd
preimage, 3 lambda_K(O(x)) = 2 lambda_K(x) - eps in Z/3^K; Lemma A -- the
level-(K-1) label of O(x) is determined:
lambda_(K-1)(O(x)) = (2 lambda_K(x) - eps)/3 as an exact division in
Z/3^(K-1).

## 0. The question Q(KL)

**Q(KL).** Does there exist a (2,3) parity system S = (X, T, s, pi)
satisfying Ax1-Ax3 AND BX(eps, infinity), with two disjoint periodic
orbits P1, P2 whose basins B1, B2 satisfy:

1. dbar(B2) > 0 -- positive upper density in the s-counting; and
2. P1 has an off-cycle unit-label entry point, so that B1 carries the
   x^(1/4) engine floor of L97?

The question has two natural readings, and they behave differently. The
EXCEPTIONAL-SET reading weakens (1) to "a positive-density set of points
whose orbits avoid P1": it asks whether backward-counting structure can
force the exceptional set to be null. The LITERAL reading takes (1) as
written: a proved positive-density second BASIN. Part 1 answers the
first; Part 2 reduces the second to a routing problem and bounds its
design space.

## 1. Part (a): the exceptional-set form fails to exclude

**Theorem (instance answer).** There is a member of class A satisfying
BX(eps, K) for every level K (including infinity) and every unit eps,
with uniform O(1) itinerary discrepancy, which has: two disjoint
attractors P1 = {1, 2} and P2 = {5, 10}, each with an off-cycle
unit-label entry point and hence an x^(1/4)-floored ancestry; and a
model-internal bad set (orbits never containing 1) of lower density
>= 1/5, proved by track invariance with no convergence input.

*Proof.* The member is S_W. Full compliance at all levels and both
floors are L99 (i) and (ii): the engine applies at the off-cycle
unit-label roots 4 (above {1, 2}) and 20 (above {5, 10}). The bad-set
density is L49 (a): the F-track is forward-invariant and carries lower
density >= 1/5 in the s-counting, and no F-track orbit contains 1. QED

**Consequence for the atlas.** KL-grade backward counting structure --
at ANY label depth, even joined with the uniform counting floors of
L100 (KL-Count(1/4, 1/4) at every unit root) -- FAILS TO EXCLUDE a
second attractor coexisting with the first attractor's polynomial floor
and with a positive-density exceptional set. The density requirement in this part
is expressed using BAD-SET density, obtained solely from
track invariance. Positive second-BASIN density is a separate consequence
of the convergence input recorded in
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]];
it is not an input to the theorem proved in this part.

## 2. Part (b): the literal form, reduced to R(K)

In S_W, B2 = basin({5,10}) = 5 x {n : the genuine T0-orbit of n
reaches 1}.
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
records the additional author-recorded density
consequence obtained from L715. The following definition and iff reduction
are independent of that input and retain their original proof: the
literal positive-basin question reduces exactly to R(K).

**Definition (the routing problem R(K)).** Fix a unit eps and a level
K >= 2. R(K): does there exist a class-A member S = (X, T, s, pi)
satisfying BX(eps, K), with disjoint cycles P1, P2 such that

- (R-a) P1 has an off-cycle non-periodic unit-label entry point, and
- (R-b) Anc(P2) := the union of Anc(p) over p in P2 -- which consists
  exactly of the points whose forward orbit enters P2, i.e. the basin
  of P2 with convergence built in -- has positive upper s-density:
  limsup_N #{z in Anc(P2) : s(z) <= N}/N > 0.

**Proposition (reduction, both directions).** Q(KL) at level K is
solvable iff R(K) is solvable.

*Proof.* (<=) An R(K) member is a Q(KL) witness: the forward orbit of z
enters the cycle P2 iff z reaches some p in P2, so B2 = Anc(P2) exactly
and (R-b) is Q(KL)(1); (R-a) is Q(KL)(2) via the engine (which needs
K >= 2 -- exactly R(K)'s level restriction). (=>) A Q(KL) witness
satisfies R(K) by the same identification; its off-cycle entry point is
automatically non-periodic, since a periodic point's forward orbit is
its own cycle, and if that cycle met P1 the two would coincide. QED

The frozen Q(KL) wording says BX(eps, infinity): read R(infinity) for
that literal form, and R(K) for the finite-level family. The finite-K
question is where the freedom lemma below bites.

**What a solution must manage (the three obligations).** In any BX
member the SHAPE of Anc(P2) is not a design choice: BX1 forces the even
preimage everywhere and BX3 forces the odd preimage exactly at
lambda_1 = 2 eps -- no thinning is possible. The only freedoms are
(i) the LABELS -- rigid up to the finite-K freedom of Lemma F below;
(ii) the SIZES -- forced within Ax2's C1-windows along every edge;
(iii) the AMBIENT complement -- it must carry the remaining Ax1 mass and
keep the joint word counts Ax3-legal. So R(K) is a routing problem:
choose labels within Lemma F's freedom and sizes within the windows so
that the forced-shape forest has positive density (R-b), the complement
still packs to total mass ~ N (Ax1 -- the L49 relabeled-copy mechanism
shows how a density-(1 - delta) complement can carry a genuine copy),
and the itinerary population stays within C2 N^(1/2) of coin-flip
(Ax3). L49 solves the complement and word obligations at delta = 1/5
with a genuine-copy forest. The definition does not require a nongenuine
design.
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
supplies the missing density of this existing copy
using L715; alternative designs remain possible but are not needed for
the existential answer.

## 3. Lemma F (finite-level freedom: one free trit per off-cycle odd step)

**Lemma F.** Let S satisfy BX(eps, K), K finite with K >= 2 (for K = 1
see Corollary 2, where BX3 at O(x) reads the free trit itself). Let x be
NON-PERIODIC (equivalently: O(x) off-cycle) with an odd preimage O(x).
Then the axioms determine lambda_(K-1)(O(x)) from lambda_K(x)
(Lemma A), and ALL THREE coherent lifts of this value to Z/3^K are
consistent with BX0-BX3 at x and O(x): the only package constraint
mentioning lambda_K(O(x)) at level K is

    3 lambda_K(O(x)) = 2 lambda_K(x) - eps   in Z/3^K,

whose solution set is exactly the three lifts (multiplication by 3 kills
the top 3-adic coefficient; solvability mod 3 is Lemma B). Every other
constraint FLOWS FROM O(x): BX2-even determines the labels of O(x)'s
E-ray from lambda(O(x)); BX3 at points below O(x) reads only their
lambda_1. Hence, inductively: in a level-K member the label of a point
reached from a fixed root by a backward path with j odd steps is
determined by the root's label exactly at level K - j (nothing above),
and the LIVENESS of an O-child (lambda_1 of O(z), which is what BX3 and
the branching read) is root-determined only for parents z within K - 2
odd steps of the root. Beyond K - 2 odd steps, liveness is a free design
choice -- subject only to the per-ray forcing of the Ray-Pattern Lemma.

*Proof.* BX0 fixes coherence of the label family at O(x), satisfied by
each lift by construction. BX1 is label-free. BX2-odd at O(x) is the
displayed equation. BX2-even at O(x) and at points below only consumes
lambda(O(x)) and values derived from it. BX3 only consumes lambda_1.
The one point needing the hypothesis: the E-ray of O(x) must not wrap
back into x, for otherwise BX2-even along that ray would return a
SECOND equation on lambda_K(O(x)). If E^j(O(x)) = x for some j >= 1,
then forward T^j(x) = O(x) and T(O(x)) = x, so x is periodic --
excluded. Under non-periodicity the backward subtree of O(x) is
tree-structured, every constraint flows outward from O(x), and the
displayed equation is the complete constraint set on lambda_K(O(x))
arising at the step (x, O(x)). (Scope, per the statement: in a FIXED
member, constraints at other steps of the tree can pin the lift --
a live O-child's own subtree forces the genuine one -- so the
three-lift freedom is design-space freedom, surviving relabeling in
a fixed member exactly on dead zero-label O-children.)
The induction: each odd step consumes one exact division by 3 (Lemma A
drops the level by one; the three lifts are free), and each even step
preserves the level (doubling is invertible mod 3^K); a point j odd
steps below the root therefore has its level-(K - j) label forced and
its top j trits free. Liveness of O(z) is lambda_1(O(z)), i.e. the
level-1 label one further odd step down: O(z) sits j + 1 odd steps
below the root, so its label is forced at level K - (j + 1), and
lambda_1(O(z)) is root-forced iff K - (j + 1) >= 1, i.e. iff z sits
within K - 2 odd steps of the root. QED

**Necessity of the hypothesis (cycle points).** In the corpus's own
compliant witness -- genuine T, labels n mod 3^K, eps = +1 -- take
x = 2: O(2) = 1 and E(1) = 2 = x, so the 2-cycle {1, 2} closes through
the odd edge and BX2-even at O(x) reads lambda_K(x) = 2 lambda_K(O(x)):
a second constraint. At K = 2, lambda_2(2) = 2 gives Lemma-A value 1
and lifts {1, 4, 7}; the even transport 2 = 2 lambda_2(1) mod 9 keeps
only lambda_2(1) = 1 -- two of three lifts eliminated, zero free trits
(the genuine label 1 mod 9 is of course the survivor). The same pinning
occurs at the T_minus fixed point (x = 1 = O(1), where the label map
must in addition be a single assignment) and, by conjugacy, at S_W's
planted cycles. Both instances are machine-checked in
`evidence/main.py`.

**Contrast, K = infinity (alpha-rigidity).** At K = infinity there are
no free trits: the displayed equation holds in Z_3, where multiplication
by 3 is injective, so lambda(O(x)) is uniquely determined by
lambda(x) -- one alpha = lambda(root) in Z_3 determines every label and
every liveness in the entire forest. The finite-K/infinite-K asymmetry
is real and quantified: 3^j label choices after j odd steps vs 1.

## 4. The Ray-Pattern Lemma (K >= 2 forces live-live-dead per ray)

**Lemma.** Let S satisfy BX(eps, 2) (any K >= 2). Along any E-ray
(v, E(v), E^2(v), ...) with lambda_1(v) != 0: the O-enabled ray points
are every other one (doubling alternates lambda_1 between eps and
2 eps); the successive enabled points' lambda_2 values are multiplied by
4 mod 9 each time, cycling through the three lifts of 2 eps in the
3-cycle (2 eps, 8 eps, 5 eps mod 9); and the corresponding O-children's
lambda_1 values cycle through (1, 2, 0) eps in that cyclic order.
Consequently: of every three consecutive O-children hanging on one
E-ray, exactly two are unit-label (live) and one is zero-label (dead --
its subtree is a bare E-ray, by the zero-label fact below); the only
design freedom per ray is the PHASE (which of the three lift values the
first enabled point carries).

*Proof.* WLOG eps = +1 (Lemma G gauge). BX2-even doubles lambda_2 along
the ray; 2 is a primitive root mod 9, and lambda_1 alternates 1, 2
since doubling swaps the two unit classes mod 3. Enabled points
(lambda_1 = 2) have lambda_2 in {2, 5, 8}; two doublings multiply
lambda_2 by 4, and 4 x 2 = 8, 4 x 8 = 32 = 5, 4 x 5 = 20 = 2 (mod 9):
the 3-cycle (2, 8, 5). Lemma A at k = 2 gives the O-child's lambda_1 =
(2a - 1)/3 mod 3 for parent lambda_2 = a: a = 2 -> 1, a = 8 -> 2,
a = 5 -> 0 (the steering table of the engine). Chaining: (2, 8, 5)
parents produce (1, 2, 0) children, cyclically. QED

**Zero-label fact (bare E-rays, re-proved inline).** If
lambda_1(v) = 0 then lambda_1(E^j(v)) = 2^j x 0 = 0 for every j
(BX2-even), never equal to 2 eps, so BX3 grants no odd preimage
anywhere on the ray: the ancestry of a zero-label point is its bare
E-ray. (One line from BX2-even + BX3; no external claim consumed.)

**Corollary 1 (the theta = 1 idealization is unreachable at K >= 2).**
Call a forest design ALL-LIVE if its rays are unit-label and carry a
live (unit-label) O-child at every enabled point -- the profile with an
O-child at every other ray point, all live. (The definition must ask for
the live child at every enabled SLOT, not merely "every O-child present
is live", which a zero-label ray satisfies vacuously by having none.)
The all-live design is the one whose counting ansatz gives the exponent
identity: along a ray with an O-child at every other point, all live,
the subtree roots off a ray from size s sit at sizes ~ (4/3) 4^j s, and
demanding a self-consistent profile c x^theta = sum over j >= 0 of
c (3 x / 4^(j+1))^theta forces 1 = 4^(-theta) + (3/4)^theta,
equivalently 4^theta - 3^theta = 1, whose unique positive root is
theta = 1 (the left side is strictly increasing in theta, since
ln 4 x 4^theta > ln 3 x 3^theta for theta > 0, and equals 1 at
theta = 1). By the lemma, NO BX(eps, 2) member contains an all-live
unit E-ray, let alone an all-live forest: at least one in three
O-children per unit ray is dead, and zero-label rays have no O-children
at all, so they never realize the profile either. Any real level->=2
forest is strictly sparser than the theta = 1 profile ray-by-ray. What
exponent the FORCED (live-live-dead) pattern actually supports is
deliberately not claimed: the scalar renewal above is invalid for the
true pattern, because O-children can sit BELOW their parents in size;
upper/lower counting needs the phase-matrix treatment recorded as an
open door.

**Corollary 2 (K = 1 is strictly freer).** In a level-1 package
(BX(eps, 1) only) no lambda_2 exists: an O-child's own lambda_1 is
constrained by no transport law (Lemma A is empty at k = 1; BX2-odd at
O(x) reads 3 lambda_1(O(x)) = 2 lambda_1(x) - eps in Z/3, i.e.
0 = 2 lambda_1(x) - eps -- a condition on the PARENT's enabledness
only; BX2-even only propagates the child's label along its own ray), so
labeling every O-child with 2 eps produces no BX0-BX3 contradiction:
the all-live design is LABEL-LAW consistent at K = 1, while K >= 2
refutes it on every single ray. Whether a full class-A member --
Ax1-Ax3 included -- realizes the all-live level-1 forest is the level-1
analog of R(K) (same statement at BX(eps, 1) with (R-a)'s floor clause
dropped, since the engine needs level 2) and is not claimed here. So
the boundary between "theta = 1 designs label-legal" and
"label-forbidden" sits exactly between K = 1 and K = 2 -- matching the
engine, whose derivation likewise needs level 2. Level-1 and level->=2
backward counting are genuinely different axiom grades.

## 5. The K = infinity hardness marker (statement-level remark)

At K = infinity the forest shape over P2 is alpha-forced (Lemma F
contrast), and sizes are constrained within per-edge windows (Ax2) --
windows whose compounding along paths through small sizes is NOT
uniformly bounded, so the counting function of Anc(P2) is governed by
the growth of the alpha-forced shape only heuristically: no
bounded-factor equivalence is claimed. R(infinity) is therefore, at this
remark's heuristic level, the question: does some unit alpha in Z_3 make
the alpha-forced backward forest grow at exponent exactly 1 with
positive proportionality? This is the "does the certified exponent reach
1" question for label-forced trees -- the same quantity the classical
backward-counting exponent program for the arithmetic member (certified
exponents strictly below 1 at deep finite levels; see the
Krasikov-Lagarias bounds in the library -- cited, never used) bounds
from below without deciding. No claim in either direction is made here;
the marker is: a NEGATIVE answer to R(infinity) would upper-bound every
alpha-forced forest below density -- strictly beyond what the cited
program provides; a POSITIVE answer must exhibit exponent-1 growth -- at
least as strong as what it has not achieved. Lemma F's
finite-K free trits still describe a distinct design space, but that
freedom is no longer needed to settle literal existence.

The separate author-recorded consequence
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]],
under its L715 counting premise, supplies the positive branch of this
marker through the existing S_W witness. No uniform-in-alpha statement
or Perron certificate follows. The classical fixed-level certificate
program remains distinct from that existence statement. This contextual
update is not a new premise in the proofs in Parts 1-4.

## 6. Verdict table for Q(KL)

| form | status | where |
| --- | --- | --- |
| Exceptional-set form (second attractor + floored first attractor + positive-density bad set, all compliant) | FAILS TO EXCLUDE -- proved by instance | Part 1; L99; L49 |
| Literal basin form, finite level K >= 2 | WITNESS -- author-recorded L716 under its L715 premise; the reduction and structural lemmas here keep their own standing, author-recorded at tier 0 in the live ledger (L101 read tier 1 until it was lowered on 2026-09-18) | L716; Parts 2-4 |
| Literal basin form, K = infinity (the frozen wording) | WITNESS -- the same L716 consequence at the inverse-limit level | L716; Part 5 for the structural limitation |
| K = 1 anomaly | The literal level-1 analog without a prescribed shape is witnessed by S_W, using L99(i) and L716 at its author-recorded standing under L715; full class-A realization of the all-live shape remains open and says nothing about K >= 2 | L99(i); L716; Corollary 2 |

The exact routing definition and its reduction remain in Part 2. L716's
additional consequence retains its own tier-0 standing; this table does not
extend the warrant of the proof recorded here.
