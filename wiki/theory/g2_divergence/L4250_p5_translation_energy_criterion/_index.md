---
name: theory/g2_divergence/L4250_p5_translation_energy_criterion
title: A translation-energy criterion for the P5 scale sum
desc: |
  L4250: subtracting the exact diagonal from the energy of the sum of
  full-window translation counts gives a sufficient subquadratic collision
  criterion for a sublinear P5 scale count. No collision estimate is proved.
tags: []
sources: []
id: L4250
statement: |
  For b>=3 put I_b=[2^b,2^(b+1)) intersect Z and
  D={z>=4:v_2(z) in {2,3}}. Let F_b be the elements of I_b intersect D
  whose P5 future reaches time b+1 with an endpoint in D, and P_b the
  elements of I_b intersect D admitting a positive P5 past with odd
  count at least K_b=min{k:3^k>2^(b+1)}. Each integer is counted once.
  Put r_b(t)=#{(a,p) in F_b x P_b:a-p=t}, N_b=r_b(0),
  and, for integers B>=3, R_B(t)=sum_(b=3)^B r_b(t),
  M_B=sum_(b=3)^B |F_b||P_b|,
  and C_B=sum_(t in Z) R_B(t)^2-M_B. Then C_B is the nonnegative
  number of ordered pairs of distinct triples (b,a,p) with the same
  integer difference a-p. With S_B=sum_(b=3)^B N_b, one has
  S_B(S_B-1)<=C_B and S_B<=(1+sqrt(1+4C_B))/2.
  Thus C_B=o(B^2) implies S_B=o(B) and excludes an infinite positive
  P5 orbit by L1016. More quantitatively C_B<=A B^(2-delta), with
  A>=0 and 0<delta<=2, implies S_B<=1+sqrt(A)B^(1-delta/2).
  The same finite inequality holds for any finite set of bands.
  No asymptotic bound on C_B is asserted.
status: proved
tier: 0
depends_on: [L1016]
created: 2026-10-26T07:07:59Z
updated: 2026-10-26T07:07:59Z
---

# A translation-energy criterion for the P5 scale sum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_proof|_proof]]: Exact diagonal subtraction bounds the scale sum through ordered collisions at a common integer translation.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The elementary
counting implication is complete. Its sufficient collision estimate is
open; the claim proves neither P5 exclusion nor L528.

**Dependency role.**
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's eventual-hit implication]]
is used only to turn the sublinear scale count into P5 exclusion. Its
standing remains author-recorded. The finite counting inequality is
valid for arbitrary finite integer sets in the specified bands.

The [proof](_proof.md) preserves the band label and all cross-scale
terms. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/_index|affine-energy test]]
derives the sets from the exact CRT windows, evaluates the diagonal
obstruction, and states the remaining arithmetic estimate. These sets
contain ordinary band anchors; the construction does not count histories
with multiplicity or follow a norm attached to an original start.

## Roadmap

The implication is proved at author standing. The open step is
`C_B=o(B^2)` for the actual complete P5 sets. It is a sufficient
condition, with no strictness or equivalence claim. Even its proof would
leave the passage from arbitrary H2 excursions to P5 unresolved.

**How to verify.** Read the short proof. The linked research page's
[exact evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/_index.md)
checks the finite models and a nonzero cross-scale collision control.
