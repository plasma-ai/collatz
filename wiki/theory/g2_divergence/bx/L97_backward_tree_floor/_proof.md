---
name: theory/g2_divergence/bx/L97_backward_tree_floor/_proof
desc: |
  Proof of L97 (backward tree floor): the mod-9 steering tables,
  the one-branching-move lemma (steering radius 3), disjointness of
  subtrees at non-periodic points, the derived binary tree with its
  four invariants, the 2^d count giving the x^(1/4) floor, the four
  root applications, and the eps-uniformity no-go.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/bx/L97_backward_tree_floor/_proof

[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|..]]

***

## 0. Interface

S = (X, T, s, pi) is a (2,3) parity system with branch constant C1
(class A as in
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]) satisfying
BX(eps, 2): the backward package of
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] at levels 1 and
2 only. From L96 we use: the maps E (unique even-type preimage, BX1)
and O (unique odd-type preimage on the enabled class
lambda_1 = 2 eps mod 3, BX3); label transport (BX2) with BX0 linking
the two levels; Lemma A (level drop:
lambda_1(O(x)) = (2 lambda_2(x) - eps)/3 in Z/3); and Lemma S (size
windows: with s~ := s + 2 C1, s~(E(x)) <= 2 s~(x) and
s~(O(x)) <= 2 s~(x)). Write lambda := lambda_2 (labels mod 9);
lambda_1 is its mod-3 reduction (BX0). Anc(u), non-periodic, and
unit-label are as in the statement.

## 1. The mod-9 steering tables

Everything mod 9. The units are {1, 2, 4, 5, 7, 8}; 2 is a primitive
root mod 9 (the order of 2 mod 9 is 6 = phi(9)), so doubling is the
single 6-cycle

    1 -> 2 -> 4 -> 8 -> 7 -> 5 -> 1

on the units; and doubling preserves divisibility by 3, so labels
never enter or leave the unit set along an E-ray.

For each sign, the O-enabled unit classes (lambda_1 = 2 eps mod 3) and
the odd child's level-1 label (2a - eps)/3 mod 3 (Lemma A) are:

- **eps = +1:** enabled units {2, 5, 8}; child labels: a = 2 -> 1
  (live), a = 5 -> 3 = 0 (dead), a = 8 -> 5 = 2 (live). Live-parent
  set L(+1) = {2, 8}.
- **eps = -1:** enabled units {1, 4, 7}; child labels: a = 1 -> 1
  (live), a = 4 -> 3 = 0 (dead), a = 7 -> 5 = 2 (live). Live-parent
  set L(-1) = {1, 7}.

**Steering radius.** Along the doubling 6-cycle, the maximal distance
from a unit class to the live set is 3, both signs: for eps = +1 it is
attained at a = 7 (7 -> 5 -> 1 -> 2), for eps = -1 at a = 2
(2 -> 4 -> 8 -> 7); every other unit reaches L in at most 2 steps.
(`evidence/main.py` verifies every table entry, both signs.)

## 2. Proof of (i)

Fix S, eps, and a non-periodic unit-label u0; write L := L(eps).

**Step 0 (backward closure preserves non-periodicity).** If T(y) = z
with z in Anc(u0), then y in Anc(u0). If such a y were periodic with
period p, then z = T(y) lies on y's cycle, so the forward orbit of z
revisits z forever; since T^m(z) = u0 for some m, u0 lies on that
cycle, making u0 periodic -- contradiction. So every point on a
backward path from u0 is a non-periodic point of Anc(u0).

**Step 1 (one branching move).** Let v in Anc(u0) be non-periodic
with lambda_1(v) != 0, i.e. lambda(v) a unit mod 9. The E-ray
v, E(v), E^2(v), ... has labels lambda(E^j(v)) = 2^j lambda(v)
(BX2 even, iterated), all units. Since doubling cycles the six units
and L contains two of them, there is a minimal j = j(v) >= 0 with
2^j lambda(v) in L, and by the steering radius **j <= 3**. Put
w := E^j(v). Then:

- w is in Anc(u0) and non-periodic (Step 0, applied j times);
- lambda(w) in L, so lambda_1(w) = 2 eps (mod 3) (L is inside the
  enabled class) and O(w) exists (BX3);
  lambda_1(O(w)) = (2 lambda(w) - eps)/3 != 0 in Z/3 (definition of
  L: live children), and lambda_1(E(w)) = 2 lambda_1(w) != 0
  (doubling preserves units) -- both children are unit-label;
- s~(E(w)) <= 2 s~(w) and s~(O(w)) <= 2 s~(w) (Lemma S), and
  s~(w) <= 2^j s~(v), so both children c satisfy
  s~(c) <= 2^(j+1) s~(v) <= **16 s~(v)**;
- E(w) != O(w) (pi = 0 vs pi = 1); both are non-periodic and in
  Anc(u0) (Step 0).

**Step 2 (disjoint subtrees at non-periodic points).** Let w be
non-periodic and y != y' two preimages of w. Then Anc(y) and Anc(y')
are disjoint: z in both means T^m(z) = y and T^m'(z) = y'; m = m' is
impossible (y != y'), so say m < m'; then
T^(m+1)(z) = w = T^(m'+1)(z), exhibiting w as periodic with period
m' - m -- contradiction. Apply this to y = E(w), y' = O(w).

**Step 3 (the derived binary tree).** Set D_0 := {u0} and
D_(d+1) := {E(w(v)), O(w(v)) : v in D_d}, with w(v) the steered point
of Step 1. By induction on d, using Steps 1-2:

- every element of D_d is in Anc(u0), non-periodic, and unit-label;
- s~(z) <= 16^d s~(u0) for every z in D_d;
- the ancestries {Anc(z) : z in D_d} are pairwise disjoint: the two
  children of one v have disjoint ancestries by Step 2 (applied at
  the non-periodic w(v)), and children of distinct v, v' in D_d have
  Anc(child) contained in Anc(v), Anc(v') respectively (a child c of
  v satisfies T^(j(v)+1)(c) = v), which are disjoint by the induction
  hypothesis;
- hence #D_d = 2^d: all 2^d elements are distinct, since each lies
  in its own ancestry and the ancestries are pairwise disjoint.

**Step 4 (the count).** Given real x >= s~(u0), set
d := floor((1/4) log2(x / s~(u0))) >= 0. Every z in D_d has
s(z) <= s~(z) <= 16^d s~(u0) = 2^(4d) s~(u0) <= x, and D_d is a
subset of Anc(u0) of size 2^d. So

    #{z in Anc(u0) : s(z) <= x} >= 2^d
      >= 2^((1/4) log2(x / s~(u0)) - 1) = (1/2) (x / s~(u0))^(1/4).

QED (i).

**(ii) is read off the proof.** Ax2 enters only through Lemma S;
labels are used only mod 9 and mod 3 (BX0 links them; BX2 transports
them; BX3 is invoked on the enabled class; BX1 supplies E); Ax1 and
Ax3 appear nowhere, and no level k >= 3 is mentioned. The exponent
1/4 = log 2 / log 16 is exactly the price of the worst-case steering:
one guaranteed binary split per at most 3 + 1 doublings of s~.

## 3. Proof of (iii)

**Genuine T** (eps = +1, s = id, C1 = 1 from genuine T's class-A
membership constants (1, 1, 3), so s~ = id + 2): u0 = 8 reaches the
cycle {1, 2} (8 -> 4 -> 2) and is not on it, so 8 is non-periodic (a
periodic point remains on its own cycle forever, and 8's forward
orbit is eventually {2, 1, 2, 1, ...} which never returns to 8);
lambda_1(8) = 8 mod 3 = 2 != 0; s~(8) = 10. Part (i) gives
#{n <= x : n reaches 8} >= (1/2)(x/10)^(1/4), and every n reaching 8
reaches 1 through 8 -> 4 -> 2 -> 1 (an inclusion of sets; no
structure needed). The classical optimized exponent for this map
(0.84) is a cited benchmark, not an input.

**T_minus** (eps = -1, C1 = 1 from
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]'s
constants (1, 1, 3); its three cycles are {1}, {5, 7, 10}, and the
11-cycle through 17). The three roots 2, 14, 50 are off-cycle (none
is among the 15 cycle elements), have unit labels (2, 14, 50 are all
= 2 mod 3), and map into their attractors in one step:
T_minus(2) = 1, T_minus(14) = 7, T_minus(50) = 25. Each root is
therefore non-periodic: its forward orbit enters a cycle not
containing the root, so T^p(root) lies on that cycle for every large
p, and can never equal the root for any p >= 1 (once on the cycle, a
point stays on the cycle; if T^p(root) = root for some p, the root
would be on its own forward cycle). Part (i) applies with
s~(2) = 4, s~(14) = 16, s~(50) = 52, giving the three displayed
floors; and Anc(root) lies inside the attractor's basin because
every ancestor's forward orbit passes through the root and then
enters the attractor. QED (iii).

## 4. Proof of (iv)

Eps-uniformity is visible in the proof: the constants of (i) -- the
steering radius 3, the per-split cost 16, the prefactor 1/2, the
exponent 1/4 -- are the same for both signs, because the two steering
tables of section 1 are mirror images with identical worst distance.
Nothing else in Steps 0-4 mentions eps except through the tables.

The no-go: suppose a statement Q is provable from
Ax1-Ax3 + BX(eps, K), for some fixed K and unit eps. T_minus is
class A (L33's Lemma M) and satisfies BX(-1, K) for every K (L96,
Theorem M+(b)), hence BX(eps, K) for EVERY unit eps (L96, Lemma G:
eps is pure gauge). So Q holds in T_minus. But T_minus has three
pairwise-disjoint attractors, and by (iii) each attractor's basin
carries an x^(1/4) floor -- all three are genuinely, measurably
inhabited at the same polynomial grade. So Q cannot entail "the
system has a unique attractor", nor "no nontrivial cycles" (T_minus
has two cycles besides {1}). QED (iv).

The reading: the backward package buys real backward-tree floors --
mathematics unavailable at the Ax1-Ax3 grade -- and still cannot
distinguish the genuine map from a three-attractor impostor. Whatever
proves uniqueness must consume an input that is not eps-gauge-invariant
backward counting.

## 5. What gamma = 1/4 is and is not

The engine is the soundness direction of the backward-counting method at its
coarsest level: one worst-case steering path, level-2 labels, no averaging.
gamma = 1/4 with fully explicit constants is the honest exponent THIS derivation
gives; nothing sharper is asserted. Known headroom inside the same axiom subset
-- replacing the worst-case path by the level-2 phase average over the doubling
6-cycle, with a Perron-root certificate in exact rational arithmetic, and
refining to deeper levels -- is the open door
[[research/g2_divergence/bx/backward_tree_floor_l97/doors/level2_phase_average/_index|level2_phase_average]];
its first realized rungs are the level-2 and level-3 phase engines (L95 and
L103), recorded on that door.
