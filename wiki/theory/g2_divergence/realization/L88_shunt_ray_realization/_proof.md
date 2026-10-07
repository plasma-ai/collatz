---
name: theory/g2_divergence/realization/L88_shunt_ray_realization/_proof
title: Proof of L88 (shunt-ray realization)
desc: |
  Proof of L88: model semantics and the element-model packaging
  (Definition R1), certificates bind every model (Remark R2), the
  level-1 lift degeneration, the shunt-ray construction with all
  five axiom clauses, the Theta((log x)^2) count, the level-1
  barrier theorem, the (viii) scope theorem, and the general
  realization schema (Definition R4) with schema soundness.
tags: []
sources: []
created: 2026-07-23T21:03:59Z
updated: 2026-10-07T21:08:59Z
---

# Proof of L88 (shunt-ray realization)

***

Throughout, the congruence-counting class, its axioms (i)-(vii), the
split-adversary game, certificates (k, eps, e, o, c, r), the certified
optima gamma*_k, and the soundness theorem are those of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] (the axiom
frame this page realizes). We work at level k = 1 unless stated: classes
Z/3, unit classes {1, 2}, available class 2 eps mod 3 (2 for eps = +1, 1
for eps = -1), dead class 0.

**Model semantics.** A level-k model (for sign eps) is an assignment of
counting data f_a : [1, oo) -> Z_(>=0) (a in Z/3^k), together with
odd-split flows, satisfying every axiom instance of (i)-(vii) that
derivations in the class consume. A statement is *level-k derivable* when
it is sound over the class: true in every level-k model. The contrapositive
is the engine of this page: a statement FALSE in one model is not level-k
derivable. (The true backward tree is a model -- L15's soundness theorem is
exactly the statement that certificates hold in it -- so derivability-sound
statements are true of the true tree; the converse fails, and measuring
that failure is the realization program.)

## 1. Element models

The models used throughout the realization program are counting data of
ELEMENT structures, so we fix the packaging once. One scoping caution: the
definition below is a SUFFICIENT packaging -- element models are models --
not a characterization of the model semantics; and true trees satisfy its
injectivity clause exactly in the fixed-composition form of L15's
word-distinctness lemma, not the stronger forest form (a true tree rooted
at a cycle element has cycles in its edge graph: in tree_(+1)(1), the even
child of 1 is 2 and the odd child of 2 is 1).

**Definition R1 (element model, level k, sign eps).** An element model is
a tuple M = (X, size, cl, E, O) where X is a countable set,
size : X -> Q_(>=1), cl : X -> Z/3^k, and:

- (E) E : X -> X is injective ("even child"), with cl(E n) = 2 cl(n) and
  size(E n) = 2 size(n).
- (O) O is a partial map defined EXACTLY on
  {n : cl(n) == 2 eps (mod 3)} (the available elements), injective where
  defined, with image disjoint from the image of E and from the designated
  root set; cl(O n) is one of the 3 lifts of cl(n) (that is,
  3 cl(O n) == 2 cl(n) - eps mod 3^k), and size(O n) = (2 size(n) - eps)/3.
- (F) Fixed-composition injectivity: for every composition (e, o), the map
  (source element, word of composition (e, o)) -> final element is
  injective over sources in X and words applicable to them. [This -- and
  only this -- is what L15's word-distinctness lemma provides for true
  trees and what the soundness induction consumes as the no-double-counting
  step. A structure whose edge graph is a FOREST satisfies (F) a fortiori:
  endpoints determine their unique ancestor path.]
- (A) Anchor: there is an effective x_1 such that for every unit class a
  in Z/3^k there is n in X with cl(n) = a and size(n) <= x_1.
- (C) Cap: #{n in X : size(n) <= x} <= x for every real x >= 1.

The counting data of M is f_a(x) = #{n in X : cl(n) = a, size(n) <= x}.
Axiom (iv) (monotone nonnegative integer counting) is automatic;
(i)/(ii)/(iii) are (E)/(O), with the adversarial split realized by the
CHOICE of cl(O n) among the lifts; (v) is the two size laws (exact scale
2, and scale 2/3 with shift |eps|/3 <= 1/3); (vi) is (C); (vii) is (A).
Sizes are permitted to be rationals: the axiom class constrains counts
(integers) and size SCALES, never integrality of sizes themselves.

**Remark R2 (certificates bind every model).** If (k, eps, e, o, c, r) is
a certificate, then every level-k element model M for sign eps satisfies
#{n : size(n) <= x} >= C x^(log r / log beta) for effective C, x_0
depending on M's anchor. *Proof.* L15's soundness theorem runs in three
steps; Steps 2-3 (the per-element word-count induction and the summation)
consume exactly (E), (O), (F), the size laws, and monotone counting, so
they hold verbatim with "tree element" replaced by "element of X"; Step 1
(the anchor) is replaced by axiom (A). QED

Consequently, defining gamma-model_k as the infimum over level-k element
models of the model's upper growth exponent
limsup_x log(#{n : size(n) <= x}) / log x, Remark R2 gives
gamma-model_k >= gamma*_k. The REALIZATION PROGRAM is the reverse
inequality question: this page settles level 1 (equality, value 0); the
level-2 and level-3 barriers
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]],
L113) bound it above at higher levels.

## 2. Level-1 lift degeneration

**Lemma 1.** At k = 1 the odd-edge lift condition 3b == 2a - eps (mod 3)
holds for EVERY b in Z/3 and every available a. *Proof.* 3b == 0 (mod 3)
always; a available means a == 2 eps (mod 3), so
2a - eps == 4 eps - eps = 3 eps == 0 (mod 3). QED

In particular b = 0, the dead class, is always a legal lift at level 1.
This is the structural degeneration behind L15's level-1 emptiness
(gamma*_1 = 0), and the model below realizes it.

## 3. The shunt-ray model

**Definition R3 (the shunt-ray model M_eps).** Fix eps in {+1, -1}.
Elements are the formal nodes

    X = { S_i : i >= 0 }  union  { D_(i,j) : i in A, j >= 0 },

where A = { i >= 0 : cl(S_i) == 2 eps (mod 3) } as computed below.
Structure:

- Spine: cl(S_0) = 1, size(S_0) = 8; E(S_i) = S_(i+1), so
  cl(S_i) = 2^i mod 3 (alternating 1, 2, 1, 2, ...) and
  size(S_i) = 2^(i+3). Thus A is the set of odd i for eps = +1 and the
  set of even i for eps = -1.
- Shunts: for i in A, O(S_i) = D_(i,0) with cl(D_(i,0)) = 0 and
  size(D_(i,0)) = (2^(i+4) - eps)/3.
- Dead rays: E(D_(i,j)) = D_(i,j+1), cl(D_(i,j)) = 0,
  size(D_(i,j)) = 2^j (2^(i+4) - eps)/3.
- O is undefined off the available spine elements -- and no other element
  is available: cl(D_(i,j)) = 0 is not a unit class, and 2 * 0 = 0 keeps
  dead elements dead (matching the true backward structure, where
  multiples of 3 have no odd preimage).

**Lemma 2 (M_eps is a level-1 element model).** M_eps satisfies (E), (O),
(F), (A), (C) of Definition R1, for both signs.

*Proof.* (E): E is injective -- distinct nodes have distinct names, and
S_i -> S_(i+1), D_(i,j) -> D_(i,j+1) are disjoint injections;
cl(E n) = 2 cl(n) holds on the spine (2^(i+1) = 2 * 2^i) and on dead rays
(2 * 0 = 0); sizes double exactly by construction.

(O): the available elements of X are exactly the S_i with i in A
(dead-ray nodes have class 0, never available since 2 eps mod 3 is a
unit), and O(S_i) = D_(i,0) is defined for exactly those. It is injective,
with image {D_(i,0) : i in A} disjoint from
image(E) = {S_i : i >= 1} union {D_(i,j) : j >= 1} and from the root S_0.
The class constraint: cl(D_(i,0)) = 0 is a legal lift at level 1 by
Lemma 1. The size law size(O S_i) = (2 size(S_i) - eps)/3 =
(2^(i+4) - eps)/3 holds by definition.

(F): the edge graph is a tree rooted at S_0 -- every S_(i+1) has unique
parent S_i, every D_(i,0) unique parent S_i, every D_(i,j+1) unique parent
D_(i,j), and S_0 has none -- so every element determines its unique
ancestor path, giving injectivity of (source, word) -> endpoint over ALL
words jointly, a fortiori in the fixed-composition form (F) requires.

(A): cl(S_0) = 1, cl(S_1) = 2, sizes 8 and 16, so x_1 = 16 anchors both
unit classes, both signs (the spine is sign-independent).

(C): let n(x) = #{elements of size <= x}. The smallest size in X is
min(8, min shunt size); the first shunt is i = 1 for eps = +1 (size
31/3 > 10) and i = 0 for eps = -1 (size 17/3 > 5), so n(x) = 0 for x < 5
and it suffices to treat x >= 5. Counting with L = log2 x: spine elements
of size <= x number at most L - 2 for x >= 8. Each dead ray descends from
a shunt of size (2 m - eps)/3 with m = 2^(i+3) >= 8, and
(2m - eps)/3 >= m/2 (equivalent to 4m - 2 eps >= 3m, i.e. m >= 2 eps),
so the shunt at index i has size >= 2^(i+2) and its ray contributes at
most max(0, log2(x / 2^(i+2)) + 1) <= L - i - 1 elements of size <= x
(none when 2^(i+2) > x). Summing over shunt indices i, a subset of
{0, ..., L}:

    n(x) <= (L - 2) + sum over 0 <= i <= L of max(0, L - i - 1)
         <= L + (L + 1)^2 / 2  <=  (L + 1)^2        for x >= 8.

For x >= 128 this is <= x: with t = L + 1 >= 8 the claim reads
t^2 <= 2^(t-1), i.e. g(t) = t - 1 - 2 log2 t >= 0; g(8) = 7 - 6 = 1 > 0
and g'(t) = 1 - 2/(t ln 2) > 0 for t >= 3, so g >= 0 on [8, oo). For
1 <= x < 128 the cap is verified EXACTLY -- all element sizes ("events")
enumerated, exact rational comparisons -- by `evidence/main.py`, both
signs; the checker in fact verifies the cap at every event size up to
2^40 and computes the exact maximum of n(x)/x over all events: 6/31
(attained at x = 31/3) for eps = +1 and 9/34 (at x = 34/3) for eps = -1,
both far below 1. QED

## 4. The level-1 realization theorem

**Theorem 1 (level-1 realization; the k = 1 barrier, full strength).**
For both signs eps:

1. M_eps is a level-1 element model (Lemma 2), hence a level-1 model.
2. Its total count satisfies n(x) <= (log2 x + 1)^2 for all x >= 8, and
   n(x) >= (1/8)(log2 x - 1)^2 for all x >= 2^11; so
   n(x) = Theta((log x)^2), sub-polynomial but unbounded.
3. Consequently, for every delta > 0, every rho > 0, and every constant
   C, none of the following is level-1 derivable (either sign), where
   "derivable" means sound over the (i)-(vii) axiom class exactly (see
   section 5 for why the scope matters): (a) growth,
   "sum_a f_a(x) >= C x^delta for all large x" with C > 0; (b) density,
   "sum_a f_a(x) >= rho x for all large x"; (c) co-completeness,
   "sum_a f_a(x) >= x - C x^delta for all large x" -- at level 1 this
   holds for EVERY 0 < delta <= 1 and every C < 1, not only for delta
   below the certified exponent as in the pullback barrier of
   [[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]].
4. gamma-model_1 = gamma*_1 = 0: the realization program is complete at
   level 1, with the infimum attained.

*Proof.* (1) is Lemma 2.

(2) The upper bound is in Lemma 2's proof of (C). Lower bound (it carries
no load in (3)-(4); it pins Theta): take eps = +1, shunt indices the odd
i (for eps = -1 the even i; only an index shift changes). The shunt at
index i has size (2^(i+4) - eps)/3 <= 2^(i+3) (for eps = +1 immediately;
for eps = -1 since 2^(i+4) + 1 <= 3 * 2^(i+3)), so its ray contributes at
least log2 x - i - 3 elements of size <= x whenever i <= log2 x - 4. The
contributing indices are every other integer in [0, log2 x - 4], so with
m = floor((log2 x - 6)/2) terms the contributions dominate the sequence
1, 3, 5, ... of odd numbers, whose first m terms sum to m^2. Hence at
every event size x: n(x) >= m^2 >= ((log2 x - 6)/2 - 1)^2, which is
>= (1/8)(log2 x)^2 whenever (1 - 8/t)^2 >= 1/2 with t = log2 x, i.e.
t >= 28. For event sizes with 10 <= t < 28 the checker verifies the
integer sufficient form 8 n(x) >= (floor(log2 x) + 1)^2 exactly (it
verifies it at every event with x >= 2^10). To pass from events to all
real x >= 2^11: for log2 x >= 28 the bound above applies directly at x
(its count uses no property of events); for 11 <= log2 x < 28 the spine
doubles, so the largest event x_e <= x satisfies
2^10 <= x/2 <= x_e < 2^28, n(x) = n(x_e), and
8 n(x_e) >= (floor(log2 x_e) + 1)^2 >= (log2 x - 1)^2.

(3) Each statement asserts a lower bound on total count that fails in
M_eps for large x by (2): C x^delta > (log2 x + 1)^2 eventually, rho x
likewise, and for (c), x - C x^delta > (log2 x + 1)^2 eventually
whenever delta < 1 (then x - C x^delta >= x/2 for large x), or delta = 1
and C < 1 (then x - C x^delta = (1 - C) x). A statement false in one
level-1 model is not level-1 derivable.

(4) gamma-model_1 <= 0 by (2): M_eps's upper growth exponent is 0.
gamma-model_1 >= gamma*_1 by Remark R2, and gamma*_1 = 0 is L15's level-1
emptiness theorem; counts are eventually >= 1 by the anchor, so the
exponent is also >= 0. QED

**Remark (two mechanisms, one level).** L15 proved the certificate family
is empty at level 1 (about the game). Theorem 1 is stronger in scope: it
bars every derivation sound over the level-1 axioms. Conversely it is
exactly what the negation-pullback falsifier of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] cannot
deliver at any level: the pullback witness is relabeled true 3n-1 data
with empirically large count (near-x/3 in census), so it defeats only
co-completeness claims; the synthetic M_eps has provably tiny count, so
at level 1 it defeats growth and density claims too.

## 5. Scope: the class is (i)-(vii) by definition; enrichment is the program's own subject

The barrier of Theorem 1 is exactly as strong as the axiom list is
complete. There is a standard, TRANSPORTABLE congruence-counting fact
outside (i)-(vii):

    (viii) local per-class cap: for every class a and all x,
    f_a(x) - f_a(x - 3^k) <= 1

(at most one integer per residue class in any half-open window of length
3^k). (viii) is true of every true-integer model and of every negation
pullback; it is class-blind and transports under N. And it KILLS the
shunt-ray witness:

**Lemma 3 ((viii) fails in M_eps).** The exact size laws force
D_(i+2,0) = 4 D_(i,0) + eps in size while D_(i,2) = 4 D_(i,0) in size,
at every pair of shunt indices two apart (shunt indices share parity, so
i in A implies i + 2 in A). Both nodes have class 0 and sizes at distance
|eps| = 1 < 3, so f_0 gains 2 in a window of length 3: (viii) fails.
Concretely: for eps = +1 the events 124/3 (= D_(1,2)) and
127/3 (= D_(3,0)); for eps = -1 the events 68/3 (= D_(0,2)) and
65/3 (= D_(2,0)). *Proof of the identity.*
size(D_(i+2,0)) = (2^(i+6) - eps)/3 = (4 * 2^(i+4) - 4 eps + 3 eps)/3 =
4 (2^(i+4) - eps)/3 + eps = 4 size(D_(i,0)) + eps, and
size(D_(i,2)) = 4 size(D_(i,0)) by two doublings. The collision recurs at
every such pair regardless of the root size. QED

By Theorem 1 itself, (viii) is not derivable from (i)-(vii) -- it fails
in M_eps -- so the omission is real, not a redundancy. Standing
consequences:

- FREEZE. (i)-(vii) is the CORE CLASS by definition -- it is exactly what
  L15's game, certificates, and soundness proof consume. Theorem 1 stands
  as stated FOR THAT CLASS; no informal gloss may drop the qualifier.
- ASYMMETRY. The pullback barriers
  ([[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]],
  [[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]) remain
  valid under enrichment by ANY class-blind axiom true of integer
  counting data -- their witnesses ARE relabeled integer data, so they
  satisfy every such axiom automatically, (viii) included. The SYNTHETIC
  barrier is enrichment-sensitive. Synthetic witnesses trade robustness
  for strength (they kill growth and density claims, which pullbacks of
  large true trees cannot), and each synthetic barrier must name the
  axiom list it closes.
- GAP R-d (open): does a level-1 model of (i)-(vii)+(viii) with sub-polynomial
  total count exist? Nontrivial in both directions: the forced-collision
  identity of Lemma 3 rules out the shunt-ray family as built (and any family
  with consecutive same-parity shunts), while no (viii)-aware derivation
  certifying positive level-1 growth is known either. Either answer is progress
  -- see
  [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|the
  R-d enrichment door]]. The parity-of-E-runs candidate enrichment axis is
  eliminated by entailment: it follows from (E)/(O)'s class laws at every level
  and sign (L132, the R-d entailment elimination, filed separately), narrowing
  the hunt to the value/anchor channel.
- For the k >= 2 program: any stationary-schedule witness faces the same
  enrichment objection; R-d's resolution at level 1 calibrates how the
  k >= 2 realization must be hardened. (The level-2 witness M* of
  [[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]] has
  not been checked against (viii); the enriched level-2 question is open,
  same status as level 1.)

**Remark (negation equivariance).** The construction is sign-symmetric,
and the relabeling N(a) = -a of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] maps the
class data of M_(+1) to legal class data of a -1 model with identical
counting functions up to the swap of unit-class labels (sizes differ by
the shift sign, +-1/3 per odd edge, within (v)'s allowance). The checker
verifies the N-relabel of M_(+1)'s transition data satisfies the -1 lift
constraints node by node. This is L16's isomorphism acting on synthetic
models exactly as on pullback models -- the equivariance is of the CLASS,
not of any particular integer data.

## 6. The general realization schema (statement; the ledger's frame)

**Definition R4 (schedule and realization tree).** Fix k, eps. A SCHEDULE
sigma assigns to every available node of a growing tree a choice of lift
class among the 3 lifts of its class. The realization tree T(sigma) is
built from a doubling anchor spine (one unit-class root, even edges; by
the primitive-root anchor fact of L15 the spine meets every unit class
within phi(3^k) steps, giving (A)) by attaching, at every available node
n, the odd child O(n) with cl(O n) = sigma(n), then closing under even
children everywhere; sizes follow Definition R1's laws exactly.

**Lemma 4 (schema soundness, modulo the cap).** For every k, eps,
schedule sigma, and anchor size, T(sigma) satisfies (E), (O), (F), (A).
*Proof.* As in Lemma 2: injectivity and the forest property hold for any
schedule since each node names its unique parent; the class and size laws
hold by construction; the spine gives (A). QED

The cap (C) is NOT automatic for k >= 2: schedules that must route odd
children into unit classes generate exponential-in-depth growth, and (C)
then requires the growth exponent to be < 1 plus a normalization of the
anchor size. At k = 1 the shunt schedule sidesteps this because its
growth is polylogarithmic; at k = 2 and k = 3 the root-size normalization
of [[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
(root size at least the certificate's cap constant, every R1 law exact)
resolves it -- gap R-a of the ledger on the claim page. The remaining
open halves of the ledger (R-b value equality; R-d enrichment) live
behind this claim's doors.
