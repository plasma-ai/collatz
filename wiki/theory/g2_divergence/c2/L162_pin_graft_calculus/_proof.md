---
name: theory/g2_divergence/c2/L162_pin_graft_calculus/_proof
desc: |
  Proof of L162: the forest-graft lemma (axiom-by-axiom), the
  cap-composition law, graft stability of the enrichment grammar
  with the <=-constant boundary, the G2 integrality dichotomy, the
  pin-graft theorem, and the k = 2 corollary that the value-pin
  costs nothing above the cap constant.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T19:57:04Z
---

# theory/g2_divergence/c2/L162_pin_graft_calculus/_proof

***

Throughout, work with the level-k congruence-counting class
(i)-(vii) of [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]
(which fixes the axioms this page composes over) and the value-pinned
anchor (vii''_{k,A}) of
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]] (which
fixes the pin whose cost this page computes). The witness objects are
element models in the sense of Definition R1 (the realization frame,
L88); the definition is restated in full in section 1 so this page
stands alone. The corollary of section 5 consumes the level-2 steered
witness M* and its exact Perron certificate from L89, cited as a
dependency and not re-derived here.

## 1. Setting: element models, forests, cap data

**Definition R1 (element model, level k, sign eps; restated).** An
element model is a tuple M = (X, size, cl, E, O) where X is a
countable set with a designated root set, size : X -> Q_{>=1},
cl : X -> Z/3^k, and:

- (E) E : X -> X is injective (even child), with cl(E n) = 2 cl(n)
  and size(E n) = 2 size(n).
- (O) O is a partial map defined exactly on the available elements
  {n : cl(n) == 2 eps (mod 3)}, injective where defined, with image
  disjoint from the image of E and from the root set; cl(O n) is one
  of the 3 lifts of cl(n) (3 cl(O n) == 2 cl(n) - eps mod 3^k), and
  size(O n) = (2 size(n) - eps)/3.
- (F) Fixed-composition injectivity: for every composition shape
  (e, o), the map (source element, word of that shape) -> final
  element is injective over sources in X and words applicable to
  them. A structure whose edge graph is a forest satisfies (F) a
  fortiori: endpoints determine their unique ancestor path.
- (A) Anchor: there is an effective x_1 such that every unit class
  a in Z/3^k has an element n with cl(n) = a and size(n) <= x_1.
- (C) Cap: #{n in X : size(n) <= x} <= x for every real x >= 1.

The counting data of M is f_a(x) = #{n in X : cl(n) = a,
size(n) <= x}, and N_M(x) = sum_a f_a(x). Under this packaging the
class axioms read: (i)/(ii)/(iii) are (E)/(O) with the adversarial
split realized by the choice of cl(O n) among the lifts; (iv) is
automatic (counting functions are monotone, nonnegative,
integer-valued); (v) is the two exact size laws (scale 2, and scale
2/3 with shift |eps|/3); (vi) is (C); (vii) is (A). The **counting
exponent** of M is limsup_x log N_M(x) / log x.

**Labeled forests.** A labeled forest is a finite disjoint union
M_1 u ... u M_m of element models: carrier the disjoint union of the
X_i, root set the union of the root sets, size/cl/E/O componentwise.
Its counting functions are the sums of the components'. Forests are
counted as multisets: an element contributes to the count of its own
component regardless of size collisions with other components. This
multiset reading is the one the class's own witnesses already use --
the union-of-true-trees witness of
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]
(Theorem 6 there) is a forest, accepted axiom-by-axiom exactly as
below; nothing in (i)-(vii) mentions connectedness.

**Cap data.** Cap data for M is a pair (K, c) with c the root size
and K an exact rational such that N_M(x) <= K x / c for all x >= 1.
For the sigma*-unfolding family of L89, the cap machinery there
gives exactly this shape with K = C0 / (1 - lam)^2, where
lam = 191/250 is the certified Perron ratio and C0 = sum(v)/v_root
for the certificate vector v used. Cap constants are **per-vector**:
each positive rational v with T v <= lam v entrywise yields its own
C0 and its own K, and any of them certifies the cap for root sizes
c >= K. The load-bearing instance in section 5 is L89's own vector,
whose exact rational comparison K < 907 is machine-checked by L89's
tier-0 evidence; L89's proof puts that constant at about 896.4. The
machine evidence of this claim additionally power-iterates a fresh
vector, but for the transpose of this T (its certificate reads
(T v)_a = (1/2) v_{2a} + (3/2) v_{sigma(a)}), so sum(v)/v_root is not a
cap constant for it and it corroborates no K here.

## 2. Lemma 1 (forest graft)

**Lemma 1.** Let M_1, M_2 be R1 element models of (i)-(v)+(vii) at
level k, same sign eps, with cap data (K_1, c_1), (K_2, c_2). Then
the forest M_1 u M_2:

- satisfies (i)-(v) and (vii) unconditionally;
- satisfies the cap (vi) whenever K_1/c_1 + K_2/c_2 <= 1
  (**cap composition**);
- has counting exponent max(gamma_1, gamma_2), where gamma_i is the
  counting exponent of M_i.

*Proof.* Write X = X_1 u X_2 (disjoint carriers).

(E): injective on each X_i with image in X_i; disjointness of the
carriers makes the union map injective. The class and size laws are
per-element and hold unchanged. (O): defined exactly on the union of
the components' available sets, which is the available set of the
forest; injectivity and the image-disjointness clauses hold per
component and across components (distinct carriers), and no O-image
meets the union root set. (F): a composition applied to a source
stays inside the source's component, so two (source, word) pairs
with the same final element lie in one component, where (F) holds.
This gives (i), (ii), (iii), (v); (iv) holds because the forest's
counting functions f_a = f_a^1 + f_a^2 are sums of monotone
nonnegative integer-valued functions. (vii)/(A): either component's
anchor point serves, with the same x_1 -- counts only grow under
union. (vi)/(C): for all x >= 1,
N(x) = N_1(x) + N_2(x) <= (K_1/c_1 + K_2/c_2) x <= x under the
composition hypothesis. Exponent: N_1 + N_2 <= 2 max(N_1, N_2) and
N_1 + N_2 >= N_i give
limsup log(N_1 + N_2)/log x = max(gamma_1, gamma_2). QED

**Remark (the composition condition is purchasable).** In a family
where cap data is root-size-uniform -- one K serves every root size
c, only improving as c grows; the sigma*-unfolding family is such
(L89: deflation is obstructed, inflation is not) -- the condition
K/c_1 + K/c_2 <= 1 is met by taking c_1 = c_2 = 2K (or any two root
sizes with c_i >= 2K). Cap composition is therefore never the
obstruction for two members of a common-K family, at the price of
doubled root size.

**Remark (transfer of identities).** Counting functions add, so
every count identity that is a nonnegative-rational homogeneous
combination of f-values transfers additively from the components to
the forest. This is the algebra behind Lemma 2.

## 3. Lemma 2 (graft stability inside the enrichment grammar)

The enrichment grammar G_k (per sign) is fixed on L151 (the
missing-ingredient characterization, this theme): an admissible
enrichment X is a finite conjunction of atoms, each
true in the true tree T_eps, of the shapes (G1) benchmark-free
difference atoms -- inequalities L <= R or L >= R with L, R
nonnegative-rational-coefficient combinations of values
f_b(sigma(x)) plus nonnegative rational constants, class-blind, x
entering only through the scale maps -- (G2) local window caps on
per-class occupancy of integer windows, and (G3) the value-pin
(vii''_{k,A}) at a named class. Call an atom **graft-stable** if
whenever both components satisfy it, the forest does.

**Lemma 2.**

- (G1, homogeneous -- no constant term) L <= R or L >= R: STABLE.
  The combinations are linear in the counting data, so
  L(f^1 + f^2) = L(f^1) + L(f^2), and inequalities add.
- (G1, constant on the >= side) L >= R + q with q >= 0: STABLE.
  L(f^1 + f^2) >= (R(f^1) + q) + (R(f^2) + q) >= R(f^1 + f^2) + q.
- (G1, constant on the <= side) L <= R + q with q > 0: NOT stable in
  general -- the same algebra yields only
  L(f^1 + f^2) <= R(f^1 + f^2) + 2q. This is the exact boundary of
  the graft method inside G1. The inflation is realized: for an atom
  f_1(A) <= q whose per-component count is exactly q, the forest
  count is 2q > q (machine evidence, check G1c). Whether some TRUE
  <=-constant atom actually separates -- holds in T_eps and in each
  component but fails in a forest that would otherwise witness the
  pin-graft conclusion -- is OPEN; the displayed algebra is where
  any such separation must live.
- (G3, the pin) f_{class of 1}(A) >= 1 is a >=-constant atom:
  STABLE, and satisfied by the forest as soon as EITHER component
  contains a class-1 element of size <= A.

*Proof.* Each bullet is the one-line computation displayed, applied
to f = f^1 + f^2; linearity of the combinations in the counting data
is immediate from their definition. QED

## 4. Lemma 3 (G2 window caps are integrality detectors)

Fix k = 2 where an exhibit is named (the lemma's first bullet is
level-general). A window cap of occupancy m and length W asserts:
every half-open size window of length W contains at most m elements
of any one class.

**Lemma 3.**

- **Integer components carry occupancy-ceil(W/3^k) caps for free.**
  Two distinct integers in one class mod 3^k differ by at least 3^k,
  so any SET of integer sizes puts at most ceil(W/3^k) elements of a
  class in a half-open window of length W.
- **Multiset counts do not inherit window caps.** Forest counts are
  sums: M u M double-counts every size, so an occupancy-m cap fails
  in M u M at every class-a size that M occupies m times (already at
  m = 1 for any occupied size). The automatic bound survives
  grafting only under ELEMENT-DISJOINTNESS -- per-class size
  supports pairwise window-disjoint across components -- which is
  therefore a graft HYPOTHESIS for G2 atoms, exactly as L57's union
  witness needed pairwise-disjoint trees.
- **No true sub-automatic occupancy-1 cap exists at k = 2, either
  sign.** A sub-automatic occupancy-1 cap demands m = 1 at some
  window length W > 9. G2 atoms are class-blind and must hold in the
  true tree, so one same-class ancestor pair at spacing 9 refutes
  every such cap: (64, 73) are both ancestors of 1 under 3n+1, both
  class 1 mod 9, spacing exactly 9; (2, 11) are both ancestors of 1
  under 3n-1, both class 2 mod 9, spacing exactly 9 (machine
  evidence, checks G2c/G2d). Any half-open window of length W > 9
  placed at the pair's lower point contains both.
- **Occupancy m >= 2 is open in general, refutable per instance.**
  The verified 3n+1 triple (64, 73, 82) -- all class 1 mod 9, total
  spread 18 -- kills every m = 2 cap with W in (18, 27] (machine
  evidence, check G2e). The nonexistence of true sub-automatic caps
  over ALL (W, m) with m >= 2 is a density-grade statement and OPEN.
- **Rational R1 models fail window caps per-component.** The k = 2
  sigma*-unfolding box contains same-class elements of distinct
  rational sizes at spacing < 9 (machine evidence, check G2a), and
  the k = 1 witness of the realization frame already carries class-0
  elements at distance 1 (sizes 124/3 and 127/3). Nothing protects
  any rational-sized unfolding.

*Proof.* First bullet: if x < y are integers with x == y mod 3^k
then y - x >= 3^k; a half-open window of length W therefore meets at
most ceil(W/3^k) points of one class. Second bullet: counts add, so
the doubled model has count 2 >= m + 1 at every occupied size for
m = 1, and in general count 2m at any size occupied m times. Third
and fourth bullets: the named integer pairs and triple are verified
by direct orbit computation (each element reaches 1 under the named
map), and their residues and spacings are one-line arithmetic; a
true-tree counterexample refutes admissibility of the atom (grammar
atoms must be true in T_eps). Fifth bullet: exhibited sizes. QED

In words: over this class, G2's per-component content is
INTEGRALITY, and its graft content is CROSS-COMPONENT
WINDOW-DISJOINTNESS. Occupancy caps separate rational R1 witnesses
from integer realization, and separately obstruct collision-heavy
forests. The single-component half of that separation is exactly the
R-d integrality question of the realization frame (does an
(i)-(vii)+(viii) model with exponent < 1 exist -- open both ways);
this page changes R-d's status not at all, and adds the graft half
as a named hypothesis. See
[[theory/g2_divergence/c2/L132_rd_entailment_elimination/_index|L132]] --
the entailment elimination that kills the parity candidate -- for
why R-d integrality is the surviving enrichment question on the
word side.

## 5. Theorem (pin-graft) and the k = 2 corollary

**Theorem.** Fix a level k, sign eps, threshold A, and a graft-stable
enrichment X (atoms per Lemma 2: homogeneous and >=-constant G1
atoms, and G3 atoms; each true in T_eps). Suppose:

- (a) M_1 is an R1 element model of (i)-(vii)+X with cap data
  (K_1, c_1) and counting exponent gamma_1 < 1;
- (b) M_2 is an R1 element model of (i)-(vii)+X containing a class-1
  element of size <= A, with cap data (K_2, c_2);
- (c) K_1/c_1 + K_2/c_2 <= 1.

Then M_1 u M_2 is an R1 element model of
(i)-(vii) + X + (vii''_{k,A}) with counting exponent
max(gamma_1, gamma_2).

*Proof.* Lemma 1 gives (i)-(vii) for the forest under (c), and the
exponent. Lemma 2 gives every atom of X in the forest
(graft-stability), and the pin (vii''_{k,A}) via (b)'s element. QED

**Corollary (k = 2, eps = -1).** For every A >= 907 the class
(i)-(vii) + (vii''_{2,A}) admits a witness model with counting
exponent <= log2(191/125) < 6118/10000 -- namely the steered witness
M* of L89 ITSELF, unmodified: its root is a class-1 element of size
907 <= A, and its cap clause holds for all x >= 1 with
K < 907 (about 896.4 for L89's committed vector). No graft is
needed: M_2's pin role in the Theorem is played by M_1's own root.
The floor extends to every rational A >= 894: cap data in the
sigma*-unfolding family is root-size-uniform, and a sharper
certificate of the same Perron bound has cap constant
K' = 3091250/3481 = 888.03..., so re-seeding M* at root size
A >= 894 > K' keeps (C) and every other clause and puts the pinned
element at size A.

*Proof.* L89 (dependency): M* is an R1 element model of (i)-(vii) at
level 2, eps = -1, root class 1, root size 907, with
N(x) <= K x/907 <= x for all x >= 1 at K = C0/(1 - 191/250)^2 and
the exact comparison 907 >= K, and with counting exponent
<= log2(191/125) (certified by the entrywise Perron inequality
T v <= (191/250) v). Its root witnesses (vii''_{2,A}) for every
A >= 907. For A in [894, 907): the cap form of L89 section 2 holds
for any positive v with T v <= lam v, with C0 = sum(v)/v_root. Take,
indexed by class mod 9,

    v = (3058, 100, 518, 1, 536, 151, 1, 230, 351).

Under L89's T ((T v)_c = (1/2) v_{5c mod 9} plus (3/2) v_a for each
available a with sigma*(a) = c), T v = (2333, 151/2, 395, 1/2, 409,
115, 1/2, 351/2, 268), and (191/250) v = (2336.312, 76.4, 395.752,
0.764, 409.504, 115.364, 0.764, 175.72, 268.164), so
T v <= (191/250) v entrywise. With sum(v) = 4946 and v_1 = 100,
K' = (4946/100)/(59/250)^2 = 3091250/3481 = 888.03... < 894.
Re-seed the same unfolding at root size A; the cap form at s0 = A
with this certificate gives N(x) <= K' x/A <= x for all x >= 1, since
A >= 894 > K', and the root is a class-1 element of size A <= A. QED

**The band below the constant.** For A in [1, 894) the pin is
satisfiable in-class -- the true data of tree_{-1}(1) is a level-2
model of the -1 axioms (L15 Step 1) whose element 1 lies in class 1,
realizing it down to A = 1 (L57's floor A = 3^2 - 1 = 8 is a +1
statement: its union witnesses are negation pullbacks,
and class-seeing anchoring does not transport, per L16) -- but that
witness carries NO exponent certificate (true backward trees have
unknown counting exponent), so certified-exponent coverage stops at
the cap constant. Closing the band -- a certified-exponent model with
a class-1 element of size in [1, ~894) -- is the named open item behind
[[research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band/_index|the close-the-subfloor-band door]]; a proof that it
CANNOT close would be a genuine mixed-axiom obstruction (the pin
would cost exponent below the cap constant), which is
missing-ingredient territory. Either outcome sharpens the
missing-ingredient characterization (L151, this theme).

**The eps = +1 side, scoped.** The negation transport of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
carries M* to a +1 witness satisfying the NEGATED-class pin (class
8 mod 9 -- a named-class G3 atom, not (vii''_{2,A}) itself, per
L16's transfer boundary: class-seeing anchoring at the class of 1
does not transport) at the same floor. A +1 class-1 pin follows at
every A >= 8 * 907 = 7256 by transporting the class-8 E-ray element
of size 8c that M* carries. No +1-NATIVE unfolding with a certified
cap is claimed.

In words: THE VALUE-PIN ADDS NOTHING to level-2 data above the
single-model cap constant -- an instantiation of L89's witness that
this page makes explicit. The Theorem's genuine value is
prospective: the relative-to-X form, and the graft of a SMALL pinned
component onto a certified witness, which is exactly the shape any
band closure below ~894 must take.
