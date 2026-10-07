---
name: theory/g2_divergence/b1/L173_canonical_pessimal_fence/_proof
desc: |
  Thin assembly proof of the four legs: the grouping-agnostic
  placement-minimum mechanism applied to the canonical fence, the
  certified floor endpoints (exact rational brackets), the two exact
  channel identities, and the sub-inventory gap identity fencing the
  (293/1024, 147/512) crossing as unrealized.
tags: []
sources: []
created: 2026-07-23T21:55:00Z
updated: 2026-10-07T20:18:17Z
---

# theory/g2_divergence/b1/L173_canonical_pessimal_fence/_proof

[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_index|..]]

***

Write alpha = log2 3. The fence is the statement's: canonical
faces-only inventory, shift menu {2, 4, 6, ...}, sterility triples
{2,4,6}, {8,10,12}, ..., placement P unrestricted. Each leg is
short because the load-bearing arguments are already filed on
sibling pages of this corpus; this page assembles them at the
canonical fence and its evidence re-certifies every displayed
inequality independently.

**Leg (1), placement minimum.** For a < b < c and z in (0, 1) the
three surviving pair-sums after killing one of z^a, z^b, z^c are
z^a + z^b, z^a + z^c, z^b + z^c, and kill-smallest (drop z^a) gives
the termwise minimum since z^b + z^c <= z^a + z^c and
z^b + z^c <= z^a + z^b. This per-triple argument is
grouping-agnostic -- it is Lemma S1 on
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_proof|L161's proof
page]], re-derived there in full. Applied to the canonical triples
{6j-4, 6j-2, 6j} (j >= 1) and summed (positive terms, absolute
convergence on 0 < z < 1), kill-smallest survivors are
{6j-2, 6j}, so the floor is
f(z) = sum over j >= 1 of (z^{6j-2} + z^{6j})
= (z^4 + z^6)/(1 - z^6) by the geometric sum with ratio z^6, and
f(z) <= f_P(z) termwise for every
placement P. Multiplying by 3^theta > 0 transfers the ordering to
masses. This re-derives the restored floor reading of
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]].

**Leg (2), floor bracket.** M(theta) = 3^theta f(2^(-theta)) is a
sum of terms 2^(theta(alpha - e)) over exponents
e in {4, 6, 10, 12, 16, ...}, each e >= 4 > alpha, so M is
continuous and strictly decreasing on theta > 0 (locally uniform
convergence by geometric domination) and crosses 1 at most once.
The endpoint certificates

    M(407/1024) > 1.00233473 > 1,
    M(51/128) < 0.99924336 < 1

are decided by exact rational arithmetic: 80-digit decimal brackets
lo < r^(p/q) < hi for r in {1/2, 3}, proved by exact q-th powering,
then endpoint substitution (M is increasing in the z and 3^theta
placeholders separately). So the floor crossing lies in
(407/1024, 51/128) -- L150's bracket, independently re-certified
here.

**Leg (3), channel arithmetic.** With theta_3 = 149/256 (the k = 3
ladder exponent of
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]], consumed as an
exact rational comparison point):

    149/256 - 51/128 = 149/256 - 102/256 = 47/256,
    149/256 - 407/1024 = 596/1024 - 407/1024 = 189/1024.

With leg (2), the genuine-k3 exponent's margin over the faces-only
pessimal floor lies in (47/256, 189/1024) -- the corrected
semantics of the one surviving channel of L161's atlas; channels
1-2 of that atlas measured distances to the unrealized crossing and
are not carried.

**Leg (4), fenced sub-inventory crossing.** For
g(z) = (z^6 + z^8)/(1 - z^6), the same monotonicity argument
(exponents e >= 6 > alpha) and the same exact-bracket technique
certify

    3^theta g(2^(-theta)) > 1.0014 > 1  at theta = 293/1024,
    3^theta g(2^(-theta)) < 0.9962 < 1  at theta = 147/512,

so g's mass crossing lies in (293/1024, 147/512). This is a fact
about g only: for every canonical placement P and z in (0, 1),
f_P(z) - g(z) >= f(z) - g(z) = z^4 (1 - z^4)/(1 - z^6) > 0 (leg (1)
plus the exact identity), so no canonical placement has survivor
series g -- the crossing belongs to an unrealized sub-inventory,
and z^6 + z^8 is not a fence placement. The refutation context --
why g was ever priced, and why the claim built on it fell -- is
filed on [[theory/g2_divergence/b1/L161_true_pessimal_exponent/_index|L161]].

The 2-of-3 sterility rule defining the placement inventory
throughout is
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s.
